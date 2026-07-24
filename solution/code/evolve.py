"""Evolutionary search for a Conjecture-1 counterexample.

Population of instances; fitness = adversary value t* (max over fractional
flows of the min over routings of the max arc-violation).  Conjecture 1 fails
iff some instance reaches t* > 0.  Mutations: add/remove arcs (incl. parallel
arcs), rewire terminals, change demands (non-divisibility-chain patterns),
subdivide arcs.  Seeds: the tight (t* = 0) gadgets from the literature.

Usage: python3 evolve.py <seed> <generations> <out.jsonl>
"""
import json
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from usflow import Adversary, Instance, rationalize_and_verify
import gen

MAX_PATHS = 48
MAX_ROUTINGS = 60_000

DEMANDS = [(4, 3, 2), (5, 3, 2), (3, 3, 2), (5, 4, 3), (7, 5, 3),
           (2, 3, 3), (5, 5, 3), (7, 4, 3), (5, 3, 3), (2, 3, 4, 5),
           (3, 4, 5), (2, 3, 5, 7), (5, 4, 3, 3), (7, 5, 3, 2)]


def fitness(inst, budget=45.0):
    """Return (t*, status) via the MILP adversary (fixed demands)."""
    try:
        inst.paths(max_paths_per_commodity=MAX_PATHS)
    except RuntimeError:
        return None
    if inst.n_routings() > MAX_ROUTINGS:
        return None
    adv = Adversary(inst)
    res = adv.run(max_iters=50, time_limit=15.0, wall_budget=budget)
    if res["status"] == "candidate":
        return (res, "candidate")
    if res["status"] != "holds":
        return None
    return (res.get("t", -99.0), "holds")


def mutate(rng, inst):
    nodes = list(inst.nodes)
    arcs = list(inst.arcs)
    terms = list(inst.terminals)
    demands = [d for d in inst.demands]
    op = rng.random()
    order = {v: i for i, v in enumerate(inst.topo_order())}
    if op < 0.30:                                   # add arc (maybe parallel)
        u, v = rng.sample(nodes, 2)
        if order[u] > order[v]:
            u, v = v, u
        arcs.append((u, v))
    elif op < 0.50 and len(arcs) > 4:               # remove arc
        arcs.pop(rng.randrange(len(arcs)))
    elif op < 0.65:                                 # rewire a terminal
        i = rng.randrange(len(terms))
        terms[i] = rng.choice([v for v in nodes if v != inst.source])
    elif op < 0.80:                                 # change demands
        k = len(terms)
        cands = [d for d in DEMANDS if len(d) == k]
        if cands:
            demands = list(rng.choice(cands))
    else:                                           # subdivide an arc
        idx = rng.randrange(len(arcs))
        u, v = arcs[idx]
        w = f"n{rng.randrange(10**6)}"
        nodes.append(w)
        arcs[idx] = (u, w)
        arcs.append((w, v))
    nodes2, arcs2 = gen.prune_to_relevant(nodes, arcs, inst.source, terms)
    if inst.source not in nodes2 or any(t not in nodes2 for t in terms):
        return None
    try:
        return Instance(nodes2, arcs2, inst.source, terms, demands,
                        name=f"evo{rng.randrange(10**9)}")
    except (AssertionError, RuntimeError):
        return None


def seeds():
    out = [
        gen.ms_fig4(3, [2, 3, 3]), gen.ms_fig4(3, [4, 3, 2]),
        gen.ms_fig4(4, [5, 4, 3, 2]),
        gen.k33_instance((4, 3, 2)), gen.k33_instance((5, 3, 2)),
        gen.double_chain(3, (4, 3, 2)), gen.double_chain(2, (5, 4, 3), rows=3),
        gen.complete_dag_instance(6, [3, 4, 5], (4, 3, 2)),
        gen.ms_fig3(3), gen.dgg_fig5(3),
    ]
    return out


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    gens = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    outfn = sys.argv[3] if len(sys.argv) > 3 else "../results/evolve.jsonl"
    rng = random.Random(seed)
    pop = []
    for inst in seeds():
        f = fitness(inst)
        if f and f[1] == "holds":
            pop.append((f[0], inst))
    pop.sort(key=lambda p: -p[0])
    out = open(outfn, "a")
    best_seen = pop[0][0] if pop else -99
    for g in range(gens):
        # pick parent biased toward high fitness
        parent = pop[min(rng.randrange(1 + rng.randrange(len(pop))),
                         len(pop) - 1)][1]
        child = mutate(rng, parent)
        if child is None:
            continue
        f = fitness(child)
        if f is None:
            continue
        if f[1] == "candidate":
            res = f[0]
            inst2, x, viol = rationalize_and_verify(child, res["f"], None)
            rec = {"gen": g, "event": "candidate",
                   "exact_viol": str(viol), "inst": child.to_json(x)}
            out.write(json.dumps(rec) + "\n")
            out.flush()
            if viol > 0:
                fn = outfn.replace(".jsonl", f"-COUNTEREXAMPLE-{g}.json")
                with open(fn, "w") as fh:
                    fh.write(inst2.to_json(x))
                print(f"*** COUNTEREXAMPLE: {fn} ***", flush=True)
            continue
        t = f[0]
        pop.append((t, child))
        pop.sort(key=lambda p: -p[0])
        pop = pop[:24]
        if t > best_seen + 1e-9:
            best_seen = t
            out.write(json.dumps({"gen": g, "event": "best", "t": t,
                                  "n_arcs": len(child.arcs),
                                  "k": child.k,
                                  "demands": [str(d) for d in child.demands]
                                  }) + "\n")
            out.flush()
        if g % 20 == 0:
            print(f"gen {g}: best {pop[0][0]:.6f}, pop {len(pop)}",
                  flush=True)
    out.write(json.dumps({"event": "done", "best": pop[0][0]}) + "\n")
    print("DONE best:", pop[0][0])


if __name__ == "__main__":
    main()
