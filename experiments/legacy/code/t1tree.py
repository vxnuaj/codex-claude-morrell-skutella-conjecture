"""T1: can the MS4 peel-and-round decomposition tree reach a final-good
leaf?  (Falsify-first gate for the L-HULL induction proof plan.)

The MS Theorem-4 proof decomposes x' by alternating:
  round to e3-integral flow z in the componentwise grid box of x'
  -> peel a flow-carrying s-t3 path P3 (subtract e3)
  -> round remainder to e2-integral g in its grid box
  -> peel a flow-carrying s-t2 path P2 (subtract e2)
  -> round remainder to e1-integral in its grid box  == e1 * path P1.
Every leaf (P1,P2,P3) of this tree is a member of an MS4-style convex
combination.  The L-HULL induction plan requires that SOME leaf is
final-good (|y^d - x| <= d1 arcwise).  This script samples random
descents of the tree (random vertex of each rounding polytope via a
random-objective integer program; random flow-carrying peel paths) and
reports whether a final-good leaf is found.

A flow where NO leaf is final-good after heavy sampling is flagged as a
candidate refutation of the induction plan (then escalated).

Also runs T0: existence of STRICTLY-C4 doubly-good routings
(|y^e - x'| < e1 strictly), a necessary condition for tree-reachability.

Usage: python3 t1tree.py <seed> <n_instances> <out.jsonl> [--hard]
       --hard: run on the canonical hard case c4d-s1-33's five flows.
"""
import itertools
import json
import random
import sys
from fractions import Fraction

import numpy as np
from scipy import sparse

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance, _solve_milp_highspy
from e1 import make_chain, sort_commodities, DEMANDS
import gen

F = Fraction


def grid_round(inst, flow, grid, demands_left, rng, time_limit=15.0):
    """Random vertex of {g : g conservation-feasible for demands_left,
    g_a in {floor,ceil} of flow_a on grid}.  Returns g (list) or None.
    Integer program with random objective; variables n_a = g_a/grid."""
    A = len(inst.arcs)
    V = list(inst.nodes)
    lo = [int(np.floor(flow[a] / grid + 1e-9)) for a in range(A)]
    hi = [int(np.ceil(flow[a] / grid - 1e-9)) for a in range(A)]
    rows, lbs, ubs = [], [], []
    excess = {v: 0.0 for v in V}
    excess[inst.source] -= sum(demands_left.values())
    for t, dd in demands_left.items():
        excess[t] += dd
    for v in V:
        cols, coefs = [], []
        for a, (u, w) in enumerate(inst.arcs):
            if w == v:
                cols.append(a)
                coefs.append(grid)
            if u == v:
                cols.append(a)
                coefs.append(-grid)
        rows.append((cols, coefs))
        lbs.append(excess[v])
        ubs.append(excess[v])
    c = np.array([rng.uniform(-1, 1) for _ in range(A)])
    data, ri, ci = [], [], []
    for r, (cols, coefs) in enumerate(rows):
        for col, co in zip(cols, coefs):
            ri.append(r)
            ci.append(col)
            data.append(co)
    Amat = sparse.csr_matrix((data, (ri, ci)), shape=(len(rows), A))
    st, xv, _ = _solve_milp_highspy(c, Amat, lbs, ubs,
                                    np.array(lo, dtype=float),
                                    np.array(hi, dtype=float),
                                    np.ones(A), time_limit)
    if st not in ("optimal", "target") or xv is None:
        return None
    return [grid * round(v) for v in xv]


def peel_path(inst, flow, t, grid, rng):
    """Random s->t path with flow >= grid on every arc (randomized DFS)."""
    succ = {v: [] for v in inst.nodes}
    for a, (u, w) in enumerate(inst.arcs):
        if flow[a] >= grid - 1e-9:
            succ[u].append((a, w))
    # reachability to t through loaded arcs
    inn = {v: [] for v in inst.nodes}
    for a, (u, w) in enumerate(inst.arcs):
        if flow[a] >= grid - 1e-9:
            inn[w].append(u)
    reach = set([t])
    stack = [t]
    while stack:
        v = stack.pop()
        for u in inn[v]:
            if u not in reach:
                reach.add(u)
                stack.append(u)
    if inst.source not in reach:
        return None
    path = []
    v = inst.source
    guard = 0
    while v != t and guard < 1000:
        guard += 1
        opts = [(a, w) for (a, w) in succ[v] if w in reach]
        if not opts:
            return None
        a, v2 = rng.choice(opts)
        path.append(a)
        v = v2
    return tuple(path) if v == t else None


def tree_descend(inst, chain, x, xp, rng):
    """One random descent; returns (P1,P2,P3) or None."""
    e1v, e2v, e3v = [float(v) for v in chain]
    A = len(inst.arcs)
    t1, t2, t3 = inst.terminals
    z = grid_round(inst, xp, e3v,
                   {t1: e1v, t2: e2v, t3: e3v}
                   if len({t1, t2, t3}) == 3 else None, rng) \
        if len({t1, t2, t3}) == 3 else None
    if z is None:
        # repeated-terminal fallback: aggregate demands per node
        dem = {}
        for t, dd in zip(inst.terminals, [e1v, e2v, e3v]):
            dem[t] = dem.get(t, 0.0) + dd
        z = grid_round(inst, xp, e3v, dem, rng)
        if z is None:
            return None
    P3 = peel_path(inst, z, t3, e3v, rng)
    if P3 is None:
        return None
    z3 = list(z)
    for a in P3:
        z3[a] -= e3v
    dem2 = {}
    for t, dd in ((t1, e1v), (t2, e2v)):
        dem2[t] = dem2.get(t, 0.0) + dd
    g = grid_round(inst, z3, e2v, dem2, rng)
    if g is None:
        return None
    P2 = peel_path(inst, g, t2, e2v, rng)
    if P2 is None:
        return None
    h = list(g)
    for a in P2:
        h[a] -= e2v
    p1flow = grid_round(inst, h, e1v, {t1: e1v}, rng)
    if p1flow is None:
        return None
    P1 = peel_path(inst, p1flow, t1, e1v, rng)
    if P1 is None:
        return None
    return (P1, P2, P3)


def final_good(inst, routing, x):
    A = len(inst.arcs)
    d = [float(v) for v in inst.demands]
    y = [0.0] * A
    for i, p in enumerate(routing):
        for a in p:
            y[a] += d[i]
    return all(abs(y[a] - x[a]) <= d[0] + 1e-9 for a in range(A))


def t0_strict(inst, chain, x, xp):
    """Exists routing with |y^e - x'| < e1 strictly AND final-good?"""
    paths = inst.paths()
    A = len(inst.arcs)
    d = [float(v) for v in inst.demands]
    e = [float(v) for v in chain]
    for r in itertools.product(*paths):
        ye = [0.0] * A
        yd = [0.0] * A
        for i, p in enumerate(r):
            for a in p:
                ye[a] += e[i]
                yd[a] += d[i]
        if all(abs(ye[a] - xp[a]) < e[0] - 1e-9 for a in range(A)) and \
           all(abs(yd[a] - x[a]) <= d[0] + 1e-9 for a in range(A)):
            return True
    return False


def run_flow(inst, chain, x, xp, rng, n_desc=300):
    t0 = t0_strict(inst, chain, x, xp)
    found = None
    n_ok = 0
    for _ in range(n_desc):
        leaf = tree_descend(inst, chain, x, xp, rng)
        if leaf is None:
            continue
        n_ok += 1
        if final_good(inst, leaf, x):
            found = leaf
            break
    return {"t0_strict_dgood_exists": t0,
            "tree_leaves_sampled": n_ok,
            "tree_reaches_final_good": found is not None}


def main():
    if "--hard" in sys.argv:
        outfn = sys.argv[3] if len(sys.argv) > 3 else "../results/t1-hard.jsonl"
        from a1adv import replay_c4d_instances
        from c4direct import lp_max_damage
        rng = random.Random(0)
        recs = [json.loads(l) for l in open("../results/c4direct.jsonl")
                if '"c4d-s1-33"' in l and '"exact"' in l]
        recs = [r for r in recs if r.get("exact")]
        insts = replay_c4d_instances({"c4d-s1-33"})
        inst = sort_commodities(insts["c4d-s1-33"])
        chain = make_chain(list(inst.demands), "floor")
        e = [float(v) for v in chain]
        d = [float(v) for v in inst.demands]
        paths = inst.paths()
        out = open(outfn, "a")
        seen = set()
        n = 0
        for rec in recs:
            key = tuple(rec["exact"]["x"])
            if key in seen:
                continue
            seen.add(key)
            r2 = lp_max_damage(inst, chain,
                               tuple(tuple(p) for p in rec["routing"]),
                               rec["arc"], rec["side"])
            if r2 is None or r2[0] <= 1e-6:
                continue
            _, fv, f_index = r2
            A = len(inst.arcs)
            x = np.zeros(A)
            xp = np.zeros(A)
            for (i, pid), idx in f_index.items():
                v = max(fv[idx], 0.0)
                for a in paths[i][pid]:
                    x[a] += v
                    xp[a] += v * e[i] / d[i]
            res = run_flow(inst, chain, list(x), list(xp), rng, n_desc=500)
            res["flow_id"] = n
            n += 1
            out.write(json.dumps(res) + "\n")
            print(f"hard flow {n}: T0={res['t0_strict_dgood_exists']} "
                  f"leaves={res['tree_leaves_sampled']} "
                  f"tree-reaches-good={res['tree_reaches_final_good']}",
                  flush=True)
            if n >= 8:
                break
        return
    seed, n_inst, outfn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = t0fail = treefail = 0
    while made < n_inst:
        dp = rng.choice(DEMANDS)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0:
            continue
        inst = gen.random_dag_instance(rng, rng.randint(5, 8),
                                       rng.uniform(0.35, 0.75), 3,
                                       demands=dp,
                                       name=f"t1-s{seed}-{made}")
        if inst is None:
            continue
        try:
            paths = inst.paths(max_paths_per_commodity=20)
        except RuntimeError:
            continue
        if inst.n_routings() > 3000 or len(set(inst.terminals)) < 3:
            continue
        inst = sort_commodities(inst)
        chain = make_chain(list(inst.demands), "floor")
        made += 1
        e = [float(v) for v in chain]
        d = [float(v) for v in inst.demands]
        A = len(inst.arcs)
        for trial in range(2):
            x = np.zeros(A)
            xp = np.zeros(A)
            for i, pl in enumerate(inst.paths()):
                w = np.array([rng.random() ** 2 for _ in pl])
                w = w / w.sum() * d[i]
                for pid, p in enumerate(pl):
                    for a in p:
                        x[a] += w[pid]
                        xp[a] += w[pid] * e[i] / d[i]
            res = run_flow(inst, chain, list(x), list(xp), rng, n_desc=120)
            if not res["t0_strict_dgood_exists"]:
                t0fail += 1
                res["inst"] = inst.name
                res["T0_FAIL"] = True
                out.write(json.dumps(res) + "\n")
                out.flush()
            elif not res["tree_reaches_final_good"] and \
                    res["tree_leaves_sampled"] > 20:
                treefail += 1
                res["inst"] = inst.name
                res["TREE_FAIL"] = True
                out.write(json.dumps(res) + "\n")
                out.flush()
        if made % 50 == 0:
            print(f"[{made}] T0 fails={t0fail} tree fails={treefail}",
                  flush=True)
    out.write(json.dumps({"event": "done", "instances": made,
                          "t0_fails": t0fail,
                          "tree_fails": treefail}) + "\n")
    print(f"T1 DONE {made} instances: T0 failures={t0fail}, "
          f"tree failures={treefail}")


if __name__ == "__main__":
    main()
