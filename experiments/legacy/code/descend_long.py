"""H1 falsification on LONG-path instances (the critical regime).

The equilibrium inequality bounds ||y-x||_2^2 by ~ sum_i d_i^2 * pathlength,
so if H1 (local minima of Phi respect the +-d_max bounds) fails anywhere,
long-path instances are the natural place.  Short-path corpora cannot see
this failure mode.  Descent here uses only shortest-path best responses --
no path enumeration -- so instances with 10^20 paths are fine.

Usage: python3 descend_long.py <seed> <n_instances> <out.jsonl>
"""
import json
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance
from descend import descend, sp_best_response
import gen


def long_layered(rng, name):
    """Long layered DAG: L layers of width 2-3, occasional skip arcs,
    terminals spread over the last quarter of layers."""
    L = rng.randint(15, 45)
    widths = [rng.choice([2, 2, 3]) for _ in range(L)]
    nodes = ["s"]
    layers = []
    for li, w in enumerate(widths):
        layer = [f"v{li}_{j}" for j in range(w)]
        layers.append(layer)
        nodes += layer
    arcs = [("s", v) for v in layers[0]]
    for l1, l2 in zip(layers, layers[1:]):
        for u in l1:
            outs = rng.sample(l2, rng.randint(1, len(l2)))
            for v in outs:
                arcs.append((u, v))
        # ensure every node in l2 has an in-arc
        for v in l2:
            if not any(a[1] == v for a in arcs if a[0] in l1):
                arcs.append((rng.choice(l1), v))
    # skip arcs
    for _ in range(rng.randint(0, L // 3)):
        i = rng.randrange(L - 2)
        j = rng.randint(i + 2, min(i + 6, L - 1))
        arcs.append((rng.choice(layers[i]), rng.choice(layers[j])))
    k = rng.choice([2, 3, 3, 4, 5])
    terms = []
    for _ in range(k):
        li = rng.randint(max(0, L - max(2, L // 4)), L - 1)
        terms.append(rng.choice(layers[li]))
    demands = [rng.randint(1, 9) for _ in range(k)]
    nodes2, arcs2 = gen.prune_to_relevant(nodes, arcs, "s", terms)
    try:
        return Instance(nodes2, arcs2, "s", terms, demands, name=name)
    except (AssertionError, RuntimeError):
        return None


def reachable_to(inst, t):
    inn = {v: [] for v in inst.nodes}
    for (u, v) in inst.arcs:
        inn[v].append(u)
    R = set()
    stack = [t]
    while stack:
        v = stack.pop()
        if v in R:
            continue
        R.add(v)
        stack.extend(inn[v])
    return R


def sample_path(inst, rng, i, succ, reach):
    """Random s->t_i walk staying inside reach[t_i]."""
    t = inst.terminals[i]
    path = []
    v = inst.source
    while v != t:
        opts = [(aid, w) for (aid, w) in succ[v]
                if w in reach[i] or w == t]
        aid, v = rng.choice(opts)
        path.append(aid)
    return tuple(path)


def main():
    seed, n_inst, outfn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = fails = 0
    max_len = 0
    while made < n_inst:
        inst = long_layered(rng, f"long-s{seed}-{made}")
        if inst is None:
            continue
        made += 1
        order = inst.topo_order()
        succ = {v: [] for v in inst.nodes}
        for aid, (u, v) in enumerate(inst.arcs):
            succ[u].append((aid, v))
        reach = [reachable_to(inst, t) for t in inst.terminals]
        A = len(inst.arcs)
        dmax = float(inst.dmax)
        for trial in range(5):
            # x: random mixture of sampled walks
            x = [0.0] * A
            for i in range(inst.k):
                ws = [rng.random() ** 2 for _ in range(6)]
                tot = sum(ws)
                for w in ws:
                    p = sample_path(inst, rng, i, succ, reach)
                    max_len = max(max_len, len(p))
                    for a in p:
                        x[a] += float(inst.demands[i]) * w / tot
            start = tuple(sample_path(inst, rng, i, succ, reach)
                          for i in range(inst.k))
            routing, loads = descend(inst, x, start, order, succ,
                                     max_rounds=2000)
            viol = max(max(loads[a] - x[a] - dmax, x[a] - loads[a] - dmax)
                       for a in range(A))
            if viol > 1e-6:
                fails += 1
                out.write(json.dumps({
                    "inst": inst.name, "n": len(inst.nodes),
                    "arcs": A, "k": inst.k,
                    "demands": [str(d) for d in inst.demands],
                    "viol": viol, "trial": trial,
                    "inst_json": inst.to_json(
                        [round(v, 9) for v in x])}) + "\n")
                out.flush()
                print(f"*** H1 FAIL on {inst.name} viol={viol:.4f}",
                      flush=True)
        if made % 100 == 0:
            print(f"[{made}] fails={fails} max_path_len={max_len}",
                  flush=True)
    out.write(json.dumps({"event": "done", "instances": made,
                          "trials": made * 5, "h1_fails": fails,
                          "max_path_len": max_len}) + "\n")
    print(f"DONE {made} long instances / {made*5} trials: "
          f"H1 fails {fails}; max path length {max_len}")


if __name__ == "__main__":
    main()
