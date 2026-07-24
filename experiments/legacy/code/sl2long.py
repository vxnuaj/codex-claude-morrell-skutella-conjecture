"""SL-2R'' + repair-loop (alpha'-a) testing on LONG LAYERED graphs.

The small-graph corpora are path-enumeration-friendly by construction;
long layered graphs are the historical blind spot (NOTES-H1).  This
module tests the two S** pillars there without any path enumeration:

  1. SL-2R'' witness existence (MILP; P3 is a variable),
     with exact Fraction re-verification of every witness;
  2. the repair induction behind (alpha'-a): starting from the window
     system for the witness's P3, repeatedly extract a violated Hoffman
     cut via max-flow/min-cut (exact integer capacities), check the cut
     has >= deficit repairable out-arcs (nhi = 0, unraised), raise one,
     until feasible.  Any stuck state = refutation candidate for the
     repair lemma.

Flows are generated exactly (Fraction) by topological random splitting
inside each commodity's reach-to-terminal subgraph.

Usage: python3 sl2long.py corpus <seed> <n_instances> <out.jsonl>
       python3 sl2long.py tally <files...>
"""
import json
import random
import sys
from fractions import Fraction

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance
from e1 import make_chain, sort_commodities, DEMANDS
from sstar import window_data, node_supply, sstar_nbounds
from sl2 import build_sl2_milp, exact_verify_witness
from descend_long import reachable_to
import gen

F = Fraction


def long3(rng, name):
    """Long layered k=3 instance in the open regime, distinct terminals."""
    L = rng.randint(12, 30)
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
        for v in l2:
            if not any(a[1] == v for a in arcs if a[0] in l1):
                arcs.append((rng.choice(l1), v))
    for _ in range(rng.randint(0, L // 3)):
        i = rng.randrange(L - 2)
        j = rng.randint(i + 2, min(i + 6, L - 1))
        arcs.append((rng.choice(layers[i]), rng.choice(layers[j])))
    while True:
        dp = rng.choice(DEMANDS)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] != 0:
            break
    cand = [v for layer in layers[max(0, L - max(2, L // 4)):]
            for v in layer]
    if len(set(cand)) < 3:
        return None
    terms = rng.sample(sorted(set(cand)), 3)
    nodes2, arcs2 = gen.prune_to_relevant(nodes, arcs, "s", terms)
    try:
        inst = Instance(nodes2, arcs2, "s", terms, ds, name=name)
    except (AssertionError, RuntimeError):
        return None
    return inst


def exact_flow_topo(inst, rng):
    """Exact random fractional flow, no path enumeration: per commodity,
    split incoming mass at each node among reach-respecting out-arcs."""
    topo = inst.topo_order()
    order = {v: i for i, v in enumerate(topo)}
    A = len(inst.arcs)
    outarcs = {v: [] for v in inst.nodes}
    for a, (u, w) in enumerate(inst.arcs):
        outarcs[u].append((a, w))
    x = [F(0)] * A
    xi = [[F(0)] * A for _ in range(3)]
    for i in range(3):
        t = inst.terminals[i]
        reach = reachable_to(inst, t)
        node_mass = {inst.source: F(inst.demands[i])}
        for v in sorted(node_mass.keys() | set(inst.nodes),
                        key=lambda u: order[u]):
            m = node_mass.get(v, F(0))
            if m == 0 or v == t:
                continue
            opts = [(a, w) for (a, w) in outarcs[v] if w in reach]
            assert opts, f"stranded mass at {v} for commodity {i}"
            while True:
                u = [F(rng.random() ** 2).limit_denominator(10 ** 4)
                     for _ in opts]
                s = sum(u)
                if s > 0:
                    break
            for (a, w), uv in zip(opts, u):
                dm = m * uv / s
                if dm == 0:
                    continue
                x[a] += dm
                xi[i][a] += dm
                node_mass[w] = node_mass.get(w, F(0)) + dm
        assert node_mass.get(t, F(0)) == inst.demands[i]
    return x, xi[0], xi[1]


# ------------------------------------------------------------------
# repair loop with max-flow min-cut (exact integer capacities)
# ------------------------------------------------------------------

def box_feasible_mincut(inst, nlo, nhi, b):
    """Feasibility of {nlo <= n <= nhi, div(n) = b} via max-flow.
    Returns (True, None) or (False, violated_node_set) with the
    violation EXACTLY verified by the caller."""
    nodes = list(inst.nodes)
    idx = {v: i for i, v in enumerate(nodes)}
    N = len(nodes)
    SRC, SNK = N, N + 1
    cap = {}
    bp = {v: b.get(v, 0) for v in nodes}
    for a, (u, w) in enumerate(inst.arcs):
        cap[(idx[u], idx[w])] = cap.get((idx[u], idx[w]), 0) + \
            (nhi[a] - nlo[a])
        bp[u] -= nlo[a]
        bp[w] += nlo[a]
    need = 0
    for v in nodes:
        if bp[v] > 0:
            cap[(SRC, idx[v])] = cap.get((SRC, idx[v]), 0) + bp[v]
            need += bp[v]
        elif bp[v] < 0:
            cap[(idx[v], SNK)] = cap.get((idx[v], SNK), 0) - bp[v]
    if need == 0:
        return True, None
    data, ri, ci = [], [], []
    for (i, j), c in cap.items():
        ri.append(i); ci.append(j); data.append(int(c))
    G = csr_matrix((data, (ri, ci)), shape=(N + 2, N + 2))
    res = maximum_flow(G, SRC, SNK)
    if res.flow_value == need:
        return True, None
    # min cut: nodes reachable from SRC in the residual graph
    # (forward: cap - flow > 0; backward: flow > 0 admits reverse traversal)
    adj = {}
    Gc = G.tocoo()
    Fc = res.flow.tocsr()
    for i, j, c in zip(Gc.row, Gc.col, Gc.data):
        f = Fc[i, j]
        if c - f > 0:
            adj.setdefault(i, set()).add(j)
        if f > 0:
            adj.setdefault(j, set()).add(i)
    Rset = {SRC}
    stack = [SRC]
    while stack:
        v = stack.pop()
        for j in adj.get(v, ()):
            if j not in Rset:
                Rset.add(j)
                stack.append(j)
    S = {nodes[i] for i in Rset if i < N}
    return False, S


def verify_cut(inst, nlo, nhi, b, S):
    """Exact deficit of cut S; must be > 0 for a violated cut."""
    bS = sum(b.get(v, 0) for v in S)
    capS = 0
    for a, (u, w) in enumerate(inst.arcs):
        if u in S and w not in S:
            capS += nhi[a]
        elif w in S and u not in S:
            capS -= nlo[a]
    return bS - capS


def repair_loop(inst, chain, x, x1, x2, P3, max_raises=25):
    """Run the (alpha'-a) induction for one P3.  Returns dict."""
    xp, wU, wL, _, _ = window_data(inst, chain, x, x1, x2)
    b = node_supply(inst, chain)
    A = len(inst.arcs)
    nlo, nhi = sstar_nbounds(inst, chain, xp, wU, wL, P3)
    empties = [a for a in range(A) if nlo[a] > nhi[a]]
    nhi = list(nhi)
    for a in empties:
        nhi[a] = 0        # window empty: n forced 0, o-flag (thin P3 arc)
    orig_thin = [a for a in range(A) if nhi[a] == 0]
    raised = []
    percut_ok = True
    min_slack = None
    for it in range(max_raises + 1):
        feas, S = box_feasible_mincut(inst, nlo, nhi, b)
        if feas:
            return {"ok": True, "raises": len(raised),
                    "empties": len(empties), "percut_ok": percut_ok,
                    "min_slack": min_slack}
        deficit = verify_cut(inst, nlo, nhi, b, S)
        if deficit <= 0:
            return {"ok": False, "why": "mincut-not-violated"}
        rep = [a for a, (u, w) in enumerate(inst.arcs)
               if u in S and w not in S and a in orig_thin
               and a not in raised]
        slack = len(rep) - deficit
        if min_slack is None or slack < min_slack:
            min_slack = slack
        if not rep:
            return {"ok": False, "why": "no-repairable-arc",
                    "deficit": deficit, "cut_size": len(S)}
        if slack < 0:
            percut_ok = False
        a = rep[0]
        nhi[a] = 1
        raised.append(a)
    return {"ok": False, "why": "raise-budget-exhausted",
            "raises": len(raised)}


def corpus_main(seed, n_inst, outfn, plain_extreme=False):
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = n = n_ok = n_ref = 0
    rl_fail = 0
    o_counts = []
    raise_counts = []
    milp_kw = {"capped_o": not plain_extreme,
               "forbid_p3o": not plain_extreme}
    while made < n_inst:
        inst = long3(rng, f"sl2L-s{seed}-{made}")
        if inst is None:
            continue
        if plain_extreme:
            from alphastress import EXTREME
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
            rec = {"inst": inst.name, "trial": trial, "arcs": len(inst.arcs),
                   "demands": [str(v) for v in inst.demands]}
            infeas, wit, st = build_sl2_milp(inst, chain, x, x1, x2,
                                             **milp_kw)
            rec["milp_status"] = st
            n += 1
            if wit is None:
                rec["sl2"] = "REFUTATION-CANDIDATE" if infeas \
                    else "solver-limit"
                n_ref += infeas
                out.write(json.dumps({**rec,
                                      "inst_json": inst.to_json(),
                                      "x": [str(v) for v in x],
                                      "x1": [str(v) for v in x1],
                                      "x2": [str(v) for v in x2]}) + "\n")
                out.flush()
                continue
            ok, why, stats = exact_verify_witness(inst, chain, x, x1, x2,
                                                  wit)
            if not ok:
                rec["sl2"] = "witness-exact-fail"
                rec["why"] = why
                out.write(json.dumps(rec) + "\n")
                out.flush()
                continue
            n_ok += 1
            o_counts.append(stats["n_o"])
            if plain_extreme:
                continue      # repair loop tests the refuted alpha'-a; skip
            # repair loop at the witness's P3
            P3 = tuple(a for a in range(len(inst.arcs)) if wit["p3"][a])
            rl = repair_loop(inst, chain, x, x1, x2, P3)
            rec["repair"] = rl
            if not rl.get("ok"):
                rl_fail += 1
                rec["sl2"] = "ok-but-repairloop-FAIL"
                out.write(json.dumps({**rec,
                                      "inst_json": inst.to_json(),
                                      "x": [str(v) for v in x],
                                      "x1": [str(v) for v in x1],
                                      "x2": [str(v) for v in x2]}) + "\n")
                out.flush()
            else:
                raise_counts.append(rl["raises"])
                if not rl["percut_ok"]:
                    rec["sl2"] = "ok-but-percut-slack-neg"
                    out.write(json.dumps(rec) + "\n")
                    out.flush()
        if made % 10 == 0:
            nz = sum(1 for c in o_counts if c > 0)
            print(f"[{made}] flows={n} sl2R''-ok={n_ok} ref-cand={n_ref} "
                  f"repairloop-fails={rl_fail} flows-with-O={nz} "
                  f"max|O|={max(o_counts) if o_counts else 0} "
                  f"max-raises={max(raise_counts) if raise_counts else 0}",
                  flush=True)
    nz = sum(1 for c in o_counts if c > 0)
    out.write(json.dumps({"event": "done", "instances": made, "flows": n,
                          "ok": n_ok, "ref": n_ref,
                          "repairloop_fails": rl_fail}) + "\n")
    print(f"LONG DONE: {made} inst / {n} flows; SL-2R'' ok={n_ok}, "
          f"refutation-candidates={n_ref}, repair-loop fails={rl_fail}; "
          f"flows with O nonempty: {nz}; "
          f"max |O|={max(o_counts) if o_counts else 0}; "
          f"max raises={max(raise_counts) if raise_counts else 0}")


def main():
    if sys.argv[1] == "corpus":
        corpus_main(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif sys.argv[1] == "corpusP":
        corpus_main(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4],
                    plain_extreme=True)
    else:
        raise SystemExit("unknown mode")


if __name__ == "__main__":
    main()
