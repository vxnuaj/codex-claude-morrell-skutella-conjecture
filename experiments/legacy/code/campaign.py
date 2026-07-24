"""Counterexample-search campaign driver.

For each candidate instance the MILP adversary searches over ALL fractional
flows (optionally all demand vectors) for one that defeats every unsplittable
routing.  Outcomes per instance:
  holds       -- numeric certificate that Conjecture 1 holds on the instance
                 for every fractional flow (max_x min_r violation <= ~0)
  candidate   -- adversary produced x with positive float violation; it is
                 then rationalized and re-verified EXACTLY; a surviving
                 candidate is written to ../results/ as a counterexample
  skipped     -- too many paths/routings for exhaustive certification
  inconclusive-- solver limits reached

Usage:
  python3 campaign.py --mode zoo            [--vard]
  python3 campaign.py --mode random --count 500 --seed 1 [--vard]
"""
import argparse
import json
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from usflow import Adversary, Instance, rationalize_and_verify
import gen

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "..", "results")

MAX_PATHS = 64
MAX_ROUTINGS = 120_000


def instance_ok(inst):
    try:
        paths = inst.paths(max_paths_per_commodity=MAX_PATHS)
    except RuntimeError:
        return False
    return inst.n_routings() <= MAX_ROUTINGS


def handle_candidate(inst, res, log, tag):
    """Exact verification of a float candidate; returns True iff genuine."""
    try:
        inst2, x, viol = rationalize_and_verify(
            inst, res["f"], res["d"] if res.get("vard") else None)
    except Exception as e:  # pragma: no cover
        log["exact_check"] = f"error: {e}"
        return False
    log["exact_min_max_violation"] = str(viol)
    if viol > 0:
        fn = os.path.join(RESULTS, f"COUNTEREXAMPLE-{tag}.json")
        with open(fn, "w") as fh:
            fh.write(inst2.to_json(x))
        log["counterexample_file"] = fn
        print(f"\n*** COUNTEREXAMPLE FOUND: {fn} ***\n", flush=True)
        return True
    return False


def run_one(inst, vard=False, time_limit=60.0, max_iters=80, wall_budget=240.0):
    """Run adversary on one instance; returns list of log dicts."""
    logs = []
    t0 = time.time()
    base = {"name": inst.name, "n_nodes": len(inst.nodes),
            "n_arcs": len(inst.arcs), "k": inst.k,
            "demands": [str(d) for d in inst.demands],
            "n_routings": inst.n_routings()}
    # fixed-demand run
    adv = Adversary(inst)
    res = adv.run(max_iters=max_iters, time_limit=time_limit, wall_budget=wall_budget)
    log = dict(base)
    log.update(status=res["status"], t=float(res.get("t", float("nan"))),
               iters=res.get("iters"), secs=round(time.time() - t0, 2),
               reason=str(res.get("reason", ""))[:120])
    if res["status"] == "candidate":
        res["vard"] = False
        handle_candidate(inst, res, log, f"{inst.name}-fixed")
    logs.append(log)
    if vard:
        for pos in range(inst.k):
            t1 = time.time()
            adv = Adversary(inst, variable_demands=True, fixed_max_i=pos)
            res = adv.run(max_iters=max_iters, time_limit=time_limit, wall_budget=wall_budget)
            log = dict(base)
            log.update(mode=f"vard-max@{pos}", status=res["status"],
                       t=float(res.get("t", float("nan"))),
                       iters=res.get("iters"),
                       secs=round(time.time() - t1, 2))
            if res["status"] == "candidate":
                res["vard"] = True
                handle_candidate(inst, res, log,
                                 f"{inst.name}-vard{pos}")
            logs.append(log)
    return logs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["zoo", "litzoo", "random", "pathbuilt", "k2", "k3focus"], required=True)
    ap.add_argument("--count", type=int, default=200)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--nodes-min", type=int, default=6)
    ap.add_argument("--nodes-max", type=int, default=11)
    ap.add_argument("--vard", action="store_true")
    ap.add_argument("--out", default=None)
    ap.add_argument("--time-limit", type=float, default=60.0)
    args = ap.parse_args()

    os.makedirs(RESULTS, exist_ok=True)
    out = args.out or os.path.join(
        RESULTS, f"log-{args.mode}-seed{args.seed}.jsonl")
    counts = {}
    n_done = 0
    with open(out, "a") as fh:
        def emit(logs):
            nonlocal n_done
            for lg in logs:
                fh.write(json.dumps(lg) + "\n")
                counts[lg["status"]] = counts.get(lg["status"], 0) + 1
            fh.flush()
            n_done += 1
            if n_done % 10 == 0:
                print(f"[{n_done}] {counts}", flush=True)

        if args.mode in ("zoo", "litzoo"):
            insts = (gen.structured_zoo() if args.mode == "zoo"
                     else gen.literature_zoo())
            for inst in insts:
                if not instance_ok(inst):
                    emit([{"name": inst.name, "status": "skipped"}])
                    continue
                emit(run_one(inst, vard=args.vard,
                             time_limit=args.time_limit))
        else:
            rng = random.Random(args.seed)
            tried = 0
            while n_done < args.count and tried < args.count * 20:
                tried += 1
                if args.mode == "random":
                    n = rng.randint(args.nodes_min, args.nodes_max)
                    p = rng.uniform(0.25, 0.7)
                    k = rng.choice([2, 3, 3, 3, 4, 4, 5])
                    inst = gen.random_dag_instance(
                        rng, n, p, k, name=f"rand-s{args.seed}-{tried}")
                elif args.mode == "pathbuilt":
                    k = rng.choice([3, 3, 3, 4, 4, 5])
                    inst = gen.path_built_instance(
                        rng, rng.randint(5, 10), k,
                        paths_per_commodity=rng.choice([2, 2, 2, 3]),
                        name=f"pb-s{args.seed}-{tried}")
                elif args.mode == "k3focus":
                    # frontier left open by Theorem B: k=3, d3 does not
                    # divide d2 (smallest two demands not a chain)
                    n = rng.randint(args.nodes_min, args.nodes_max)
                    p = rng.uniform(0.25, 0.7)
                    dp = rng.choice([(4, 3, 2), (5, 3, 2), (3, 3, 2),
                                     (6, 4, 3), (5, 4, 3), (7, 5, 3),
                                     (5, 5, 3), (7, 4, 3), (9, 7, 5),
                                     (5, 3, 3), (7, 5, 2), (8, 5, 3)])
                    inst = gen.random_dag_instance(
                        rng, n, p, 3, demands=dp,
                        name=f"k3f-s{args.seed}-{tried}")
                else:  # k2: two commodities, variable demands
                    n = rng.randint(args.nodes_min, args.nodes_max)
                    p = rng.uniform(0.3, 0.8)
                    inst = gen.random_dag_instance(
                        rng, n, p, 2, demands=(2, 3),
                        name=f"k2-s{args.seed}-{tried}")
                if inst is None or gen.is_divisibility_chain(inst.demands) \
                        and args.mode != "k2":
                    continue
                if not instance_ok(inst):
                    continue
                emit(run_one(inst, vard=args.vard or args.mode == "k2",
                             time_limit=args.time_limit))
    print("DONE", counts, flush=True)


if __name__ == "__main__":
    main()
