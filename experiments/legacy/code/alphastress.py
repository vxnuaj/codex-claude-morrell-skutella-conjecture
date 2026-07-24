"""(alpha'-a) stress campaign: extreme demands, small + long graphs.

Tests ONLY the counting lemma (fast, no SL-2 MILP):
  small graphs: exhaustive Hoffman enumeration over all cuts, all P3
                (alpha.analyze_flow);
  long graphs:  repair_loop min-cut induction for several sampled P3.

Demand triples are EXTREME (large q = e1/e2, large m = e2/e3, skewed):
stress axes absent from the standard DEMANDS list.

Usage: python3 alphastress.py small <seed> <n_inst> <out.jsonl>
       python3 alphastress.py long  <seed> <n_inst> <out.jsonl>
"""
import json
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from e1 import make_chain, sort_commodities
from sstar import exact_flow
from alpha import analyze_flow
from sl2long import long3, exact_flow_topo, repair_loop
from descend_long import reachable_to
import gen

F = Fraction

# stress axis: rho2/e3 -> 1 (d2 = k*d3 - 1), mixed q = e1/e2 and
# m = e2/e3; plus a few large-q / skewed controls
EXTREME = [
    (11, 11, 6), (12, 11, 6), (23, 11, 6), (45, 11, 6),      # m=1, rho2=5/6
    (15, 15, 8), (31, 15, 8), (16, 15, 8),                   # m=1, rho2=7/8
    (14, 11, 4), (33, 11, 4), (11, 11, 4), (12, 11, 4),      # m=2, rho2=3/4
    (19, 19, 5), (21, 19, 5), (39, 19, 5),                   # m=3, rho2=4/5
    (27, 23, 6), (24, 23, 6), (47, 23, 6),                   # m=3, rho2=5/6
    (50, 7, 3), (101, 52, 7), (13, 12, 5), (29, 15, 13),     # controls
]


def small_main(seed, n_inst, outfn):
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = n = pc = gl = 0
    worst = None
    while made < n_inst:
        dp = rng.choice(EXTREME)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0:
            continue
        inst = gen.random_dag_instance(rng, rng.randint(5, 9),
                                       rng.uniform(0.3, 0.75), 3,
                                       demands=dp,
                                       name=f"as-s{seed}-{made}")
        if inst is None:
            continue
        try:
            inst.paths(max_paths_per_commodity=25)
        except RuntimeError:
            continue
        if inst.n_routings() > 6000 or len(set(inst.terminals)) < 3:
            continue
        inst = sort_commodities(inst)
        chain = make_chain(list(inst.demands), "floor")
        made += 1
        for trial in range(3):
            pw, x, x1, x2 = exact_flow(inst, rng)
            res = analyze_flow(inst, chain, x, x1, x2)
            n += 1
            pc += len(res["per_cut_fail"])
            gl += len(res["global_fail"])
            if res["worst_slack"] is not None and \
                    (worst is None or res["worst_slack"] < worst):
                worst = res["worst_slack"]
            if res["per_cut_fail"] or res["global_fail"]:
                out.write(json.dumps(
                    {"inst": inst.name, "trial": trial,
                     "demands": [str(v) for v in inst.demands],
                     "per_cut_fail": res["per_cut_fail"],
                     "global_fail": res["global_fail"],
                     "pw": [[str(w) for w in wl] for wl in pw],
                     "inst_json": inst.to_json()}) + "\n")
                out.flush()
        if made % 20 == 0:
            print(f"[{made}] flows={n} percut-fails={pc} global-fails={gl} "
                  f"worst-slack={worst}", flush=True)
    out.write(json.dumps({"event": "done", "instances": made, "flows": n,
                          "pc": pc, "gl": gl, "worst": worst}) + "\n")
    print(f"STRESS-SMALL DONE {made} inst / {n} flows: percut fails={pc}, "
          f"global fails={gl}, worst slack={worst}")


def sample_p3(inst, rng):
    """Random s->t3 path (walk within reach of t3)."""
    t = inst.terminals[2]
    reach = reachable_to(inst, t)
    succ = {v: [] for v in inst.nodes}
    for a, (u, w) in enumerate(inst.arcs):
        if w in reach:
            succ[u].append((a, w))
    path = []
    v = inst.source
    guard = 0
    while v != t and guard < 2000:
        guard += 1
        if not succ[v]:
            return None
        a, v = rng.choice(succ[v])
        path.append(a)
    return tuple(path) if v == t else None


def long_main(seed, n_inst, outfn):
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = n = fails = 0
    max_raises = 0
    percut_neg = 0
    while made < n_inst:
        inst = long3(rng, f"asL-s{seed}-{made}")
        if inst is None:
            continue
        # swap in extreme demands
        dp = rng.choice(EXTREME)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0:
            continue
        inst.demands = ds
        inst = sort_commodities(inst)
        chain = make_chain(list(inst.demands), "floor")
        made += 1
        for trial in range(2):
            try:
                x, x1, x2 = exact_flow_topo(inst, rng)
            except AssertionError:
                continue
            for ptry in range(4):
                P3 = sample_p3(inst, rng)
                if P3 is None:
                    continue
                rl = repair_loop(inst, chain, x, x1, x2, P3, max_raises=60)
                n += 1
                if not rl.get("ok"):
                    fails += 1
                    out.write(json.dumps(
                        {"inst": inst.name, "trial": trial, "why": rl,
                         "demands": [str(v) for v in inst.demands],
                         "inst_json": inst.to_json(),
                         "x": [str(v) for v in x],
                         "x1": [str(v) for v in x1],
                         "x2": [str(v) for v in x2],
                         "P3": list(P3)}) + "\n")
                    out.flush()
                else:
                    max_raises = max(max_raises, rl["raises"])
                    if not rl["percut_ok"]:
                        percut_neg += 1
                        out.write(json.dumps(
                            {"inst": inst.name, "percut_neg": True,
                             "min_slack": rl["min_slack"]}) + "\n")
                        out.flush()
        if made % 10 == 0:
            print(f"[{made}] runs={n} fails={fails} percut-neg={percut_neg} "
                  f"max-raises={max_raises}", flush=True)
    out.write(json.dumps({"event": "done", "instances": made, "runs": n,
                          "fails": fails, "percut_neg": percut_neg}) + "\n")
    print(f"STRESS-LONG DONE {made} inst / {n} P3-runs: fails={fails}, "
          f"percut-neg={percut_neg}, max raises={max_raises}")


def main():
    mode, seed, n_inst, outfn = sys.argv[1], int(sys.argv[2]), \
        int(sys.argv[3]), sys.argv[4]
    if mode == "small":
        small_main(seed, n_inst, outfn)
    else:
        long_main(seed, n_inst, outfn)


if __name__ == "__main__":
    main()
