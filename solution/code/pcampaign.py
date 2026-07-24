"""Parallel campaign driver: farms adversary runs across CPU cores.

Design (rigor unchanged from campaign.py):
  * The PARENT process only generates instances (cheap), deduplicates them
    by a Weisfeiler-Lehman hash (labels: source / terminal demands; parallel
    arcs collapsed into an edge-multiplicity attribute), and writes logs.
  * WORKERS receive instances as JSON, run the MILP adversary (new solver
    defaults: LP screen + sign-based stopping), and exact-verify any
    candidate in rational arithmetic before writing a counterexample file.
  * Dedup can only SKIP work (never affects the validity of reported runs).

Usage:
  python3 pcampaign.py --mode zoo|litzoo|random|pathbuilt|k2|k3focus \
      [--count N] [--seed S] [--vard] [--workers W] [--out file.jsonl]
"""
import argparse
import json
import os
import random
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "..", "results")
MAX_PATHS = 64
MAX_ROUTINGS = 120_000


def wl_hash(inst):
    import networkx as nx
    g = nx.DiGraph()
    tdem = {}
    for t, d in zip(inst.terminals, inst.demands):
        tdem[t] = tdem.get(t, 0) + d
    for v in inst.nodes:
        lbl = "s" if v == inst.source else (f"t{tdem[v]}" if v in tdem else "v")
        g.add_node(v, label=lbl)
    mult = {}
    for (u, v) in inst.arcs:
        mult[(u, v)] = mult.get((u, v), 0) + 1
    for (u, v), m in mult.items():
        g.add_edge(u, v, m=str(m))
    return (nx.weisfeiler_lehman_graph_hash(
                g, node_attr="label", edge_attr="m", iterations=3),
            len(inst.nodes), len(inst.arcs),
            tuple(sorted(str(d) for d in inst.demands)))


def worker(payload):
    """Runs in a subprocess.  payload: (inst_json, vard, time_limit,
    wall_budget, max_iters)."""
    inst_json, vard, time_limit, wall_budget, max_iters = payload
    from usflow import Adversary, Instance, rationalize_and_verify
    inst, _ = Instance.from_json(inst_json)
    logs = []
    base = {"name": inst.name, "n_nodes": len(inst.nodes),
            "n_arcs": len(inst.arcs), "k": inst.k,
            "demands": [str(d) for d in inst.demands],
            "n_routings": inst.n_routings()}

    def one(adv, mode):
        t0 = time.time()
        res = adv.run(max_iters=max_iters, time_limit=time_limit,
                      wall_budget=wall_budget)
        log = dict(base)
        log.update(mode=mode, status=res["status"],
                   t=float(res.get("t", float("nan"))),
                   iters=res.get("iters"),
                   reason=str(res.get("reason", ""))[:120],
                   secs=round(time.time() - t0, 2))
        if res["status"] == "candidate":
            inst2, x, viol = rationalize_and_verify(
                inst, res["f"], res["d"] if mode.startswith("vard") else None)
            log["exact_min_max_violation"] = str(viol)
            if viol > 0:
                fn = os.path.join(RESULTS,
                                  f"COUNTEREXAMPLE-{inst.name}-{mode}.json")
                with open(fn, "w") as fh:
                    fh.write(inst2.to_json(x))
                log["counterexample_file"] = fn
        return log

    logs.append(one(Adversary(inst), "fixed"))
    if vard:
        for pos in range(inst.k):
            logs.append(one(Adversary(inst, variable_demands=True,
                                      fixed_max_i=pos), f"vard-max@{pos}"))
    return logs


def gen_instances(args):
    """Yield candidate instances for the chosen mode (parent-side)."""
    import gen
    if args.mode in ("zoo", "litzoo"):
        for inst in (gen.structured_zoo() if args.mode == "zoo"
                     else gen.literature_zoo()):
            yield inst
        return
    rng = random.Random(args.seed)
    produced = tried = 0
    while produced < args.count and tried < args.count * 30:
        tried += 1
        if args.mode == "random":
            inst = gen.random_dag_instance(
                rng, rng.randint(args.nodes_min, args.nodes_max),
                rng.uniform(0.25, 0.7), rng.choice([2, 3, 3, 3, 4, 4, 5]),
                name=f"prand-s{args.seed}-{tried}")
        elif args.mode == "pathbuilt":
            inst = gen.path_built_instance(
                rng, rng.randint(5, 10), rng.choice([3, 3, 3, 4, 4, 5]),
                paths_per_commodity=rng.choice([2, 2, 2, 3]),
                name=f"ppb-s{args.seed}-{tried}")
        elif args.mode == "k3focus":
            dp = rng.choice([(4, 3, 2), (5, 3, 2), (3, 3, 2), (6, 4, 3),
                             (5, 4, 3), (7, 5, 3), (5, 5, 3), (7, 4, 3),
                             (9, 7, 5), (5, 3, 3), (7, 5, 2), (8, 5, 3)])
            inst = gen.random_dag_instance(
                rng, rng.randint(args.nodes_min, args.nodes_max),
                rng.uniform(0.25, 0.7), 3, demands=dp,
                name=f"pk3f-s{args.seed}-{tried}")
        else:  # k2
            inst = gen.random_dag_instance(
                rng, rng.randint(args.nodes_min, args.nodes_max),
                rng.uniform(0.3, 0.8), 2, demands=(2, 3),
                name=f"pk2-s{args.seed}-{tried}")
        if inst is None:
            continue
        if args.mode in ("random", "pathbuilt"):
            import gen as _g
            if _g.is_divisibility_chain(inst.demands):
                continue
        produced += 1
        yield inst


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", required=True,
                    choices=["zoo", "litzoo", "random", "pathbuilt",
                             "k2", "k3focus"])
    ap.add_argument("--count", type=int, default=300)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--nodes-min", type=int, default=6)
    ap.add_argument("--nodes-max", type=int, default=12)
    ap.add_argument("--vard", action="store_true")
    ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--time-limit", type=float, default=20.0)
    ap.add_argument("--wall-budget", type=float, default=240.0)
    ap.add_argument("--max-iters", type=int, default=80)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    os.makedirs(RESULTS, exist_ok=True)
    out = args.out or os.path.join(RESULTS,
                                   f"plog-{args.mode}-s{args.seed}.jsonl")
    seen = set()
    payloads = []
    n_dup = n_skip = 0
    for inst in gen_instances(args):
        try:
            inst.paths(max_paths_per_commodity=MAX_PATHS)
        except RuntimeError:
            n_skip += 1
            continue
        if inst.n_routings() > MAX_ROUTINGS:
            n_skip += 1
            continue
        h = wl_hash(inst)
        if h in seen:
            n_dup += 1
            continue
        seen.add(h)
        payloads.append((inst.to_json(), args.vard, args.time_limit,
                         args.wall_budget, args.max_iters))
    print(f"queue: {len(payloads)} instances "
          f"({n_dup} deduped, {n_skip} too large)", flush=True)

    counts = {}
    t0 = time.time()
    with open(out, "a") as fh, \
            ProcessPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(worker, p) for p in payloads]
        done = 0
        for fut in as_completed(futs):
            try:
                logs = fut.result()
            except Exception as e:
                fh.write(json.dumps({"status": "worker_error",
                                     "err": str(e)[:200]}) + "\n")
                counts["worker_error"] = counts.get("worker_error", 0) + 1
                continue
            for lg in logs:
                fh.write(json.dumps(lg) + "\n")
                counts[lg["status"]] = counts.get(lg["status"], 0) + 1
                if "counterexample_file" in lg:
                    print(f"*** COUNTEREXAMPLE: {lg['counterexample_file']}",
                          flush=True)
            fh.flush()
            done += 1
            if done % 20 == 0:
                print(f"[{done}/{len(payloads)}] {counts} "
                      f"({time.time()-t0:.0f}s)", flush=True)
    print("DONE", counts, f"{time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
