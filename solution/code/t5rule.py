"""T5: the deterministic candidate algorithm for k=3 (floor chain).

Pipeline (all choices explicit, no randomness except tie-breaks):
  1. danger data from x:  w(a) = max(0, rho2(1-p2) - rho1*p1)   [upper]
                          l(a) = max(0, rho2*p2 - rho1*(1-p1))  [lower]
  2. STEERED stage-A rounding: e3-grid box flow z minimizing
     sum_a (w(a) - l(a)) * z_a   -- pushes z down on upper-danger arcs
     and up on lower-danger arcs AS FAR AS CONSERVATION ALLOWS (soft
     version of the T2 steering, which showed hard forcing is infeasible).
  3. peel P3 (first available path; commodity 3 is damage-irrelevant
     in the floor chain).
  4. STEERED stage-B rounding g (same objective on the e2-grid).
  5. exhaustive last stage: enumerate P2 candidates (paths in supp(g)
     at level e2) x P1 candidates (paths in supp(g - e2*1_P2)); accept
     the first pair whose full routing is final-good (exact float check
     |y^d - x| <= d1 + 1e-9 arcwise).

If this rule succeeds on every instance/flow (especially the canonical
hard flows and the T3-failure flows), proving ITS correctness = proving
k=3, and the implementation doubles as the witness generator.

Usage:
  python3 t5rule.py corpus <seed> <n_instances> <out.jsonl>
  python3 t5rule.py hard <out.jsonl>          (c4d-s1-33 flows)
  python3 t5rule.py t3fail <out.jsonl>        (regenerated T3 failures)
"""
import itertools
import json
import random
import sys
from fractions import Fraction

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance
from e1 import make_chain, sort_commodities, DEMANDS
from t1tree import grid_round, peel_path, final_good
import gen

F = Fraction


def steered_round(inst, flow, grid, demands_left, cost, rng):
    """Box-grid flow minimizing sum cost_a * z_a (via random-free MILP)."""
    import usflow
    from scipy import sparse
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
    data, ri, ci = [], [], []
    for r, (cols, coefs) in enumerate(rows):
        for col, co in zip(cols, coefs):
            ri.append(r)
            ci.append(col)
            data.append(co)
    Amat = sparse.csr_matrix((data, (ri, ci)), shape=(len(rows), A))
    st, xv, _ = usflow._solve_milp_highspy(
        np.array(cost), Amat, lbs, ubs,
        np.array(lo, dtype=float), np.array(hi, dtype=float),
        np.ones(A), 20.0)
    if st not in ("optimal", "target") or xv is None:
        return None
    return [grid * round(v) for v in xv]


def all_paths_in_support(inst, flow, t, grid, cap=300):
    """All s->t paths using arcs with flow >= grid (DFS, capped)."""
    succ = {v: [] for v in inst.nodes}
    for a, (u, w) in enumerate(inst.arcs):
        if flow[a] >= grid - 1e-9:
            succ[u].append((a, w))
    out = []
    stack = [(inst.source, ())]
    while stack and len(out) < cap:
        v, pref = stack.pop()
        if v == t:
            out.append(pref)
            continue
        for (a, w) in succ[v]:
            stack.append((w, pref + (a,)))
    return out


def t5_run(inst, chain, x, x1, x2, rng):
    """Returns ('ok', routing) or ('fail', diagnostics)."""
    e1v, e2v, e3v = [float(v) for v in chain]
    d = [float(v) for v in inst.demands]
    rho1, rho2 = d[0] - e1v, d[1] - e2v
    A = len(inst.arcs)
    p1 = [x1[a] / d[0] for a in range(A)]
    p2 = [x2[a] / d[1] for a in range(A)]
    wU = [max(0.0, rho2 * (1 - p2[a]) - rho1 * p1[a]) for a in range(A)]
    wL = [max(0.0, rho2 * p2[a] - rho1 * (1 - p1[a])) for a in range(A)]
    cost = [wU[a] - wL[a] for a in range(A)]
    xp = [0.0] * A
    for a in range(A):
        xp[a] = (e1v / d[0]) * x1[a] + (e2v / d[1]) * x2[a] + \
                (x[a] - x1[a] - x2[a])
    t1, t2, t3 = inst.terminals
    dem = {}
    for t, dd in zip(inst.terminals, (e1v, e2v, e3v)):
        dem[t] = dem.get(t, 0.0) + dd
    z = steered_round(inst, xp, e3v, dem, cost, rng)
    if z is None:
        return ("fail", "zA")
    # try several P3 peels (commodity 3 damage-irrelevant but affects boxes)
    for p3try in range(6):
        P3 = peel_path(inst, z, t3, e3v, rng)
        if P3 is None:
            return ("fail", "P3")
        z3 = list(z)
        for a in P3:
            z3[a] -= e3v
        dem2 = {}
        for t, dd in ((t1, e1v), (t2, e2v)):
            dem2[t] = dem2.get(t, 0.0) + dd
        g = steered_round(inst, z3, e2v, dem2, cost, rng)
        if g is None:
            continue
        P2s = all_paths_in_support(inst, g, t2, e2v)
        for P2 in P2s:
            h = list(g)
            for a in P2:
                h[a] -= e2v
            if min(h) < -1e-9:
                continue
            P1s = all_paths_in_support(inst, h, t1, e1v * 0 + 1e-12)
            # supp(h) paths: arcs with h > 0 (any positive flow)
            for P1 in P1s:
                # P1 must be a valid e1-grid rounding of h: all arcs with
                # h_a = e1 (full value) must be on P1
                ok_forced = all((abs(h[a] - e1v) > 1e-9) or (a in P1)
                                for a in range(A))
                if not ok_forced:
                    continue
                routing = (P1, P2, P3)
                if final_good(inst, routing, x):
                    return ("ok", routing)
    return ("fail", "exhausted")


def gen_flow(inst, rng, chain):
    paths = inst.paths()
    d = [float(v) for v in inst.demands]
    A = len(inst.arcs)
    x = np.zeros(A)
    x1 = np.zeros(A)
    x2 = np.zeros(A)
    for i, pl in enumerate(paths):
        w = np.array([rng.random() ** 2 for _ in pl])
        w = w / w.sum() * d[i]
        for pid, p in enumerate(pl):
            for a in p:
                x[a] += w[pid]
                if i == 0:
                    x1[a] += w[pid]
                if i == 1:
                    x2[a] += w[pid]
    return list(x), list(x1), list(x2)


def main():
    mode = sys.argv[1]
    rng = random.Random(0)
    if mode == "hard":
        outfn = sys.argv[2]
        from a1adv import replay_c4d_instances
        from c4direct import lp_max_damage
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
        n = ok = 0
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
            x = [0.0] * A
            x1 = [0.0] * A
            x2 = [0.0] * A
            for (i, pid), idx in f_index.items():
                v = max(fv[idx], 0.0)
                for a in paths[i][pid]:
                    x[a] += v
                    if i == 0:
                        x1[a] += v
                    if i == 1:
                        x2[a] += v
            st, info = t5_run(inst, chain, x, x1, x2, rng)
            n += 1
            ok += (st == "ok")
            out.write(json.dumps({"flow": n, "status": st,
                                  "info": str(info)[:80]}) + "\n")
            print(f"hard flow {n}: {st}", flush=True)
            if n >= 8:
                break
        print(f"T5 hard: {ok}/{n} solved by the rule")
        return
    # corpus mode
    seed, n_inst, outfn = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = ok = fail = 0
    fails = []
    while made < n_inst:
        dp = rng.choice(DEMANDS)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0:
            continue
        inst = gen.random_dag_instance(rng, rng.randint(5, 9),
                                       rng.uniform(0.3, 0.75), 3,
                                       demands=dp,
                                       name=f"t5-s{seed}-{made}")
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
            x, x1, x2 = gen_flow(inst, rng, chain)
            st, info = t5_run(inst, chain, x, x1, x2, rng)
            if st == "ok":
                ok += 1
            else:
                fail += 1
                fails.append({"inst": inst.name,
                              "demands": [str(v) for v in inst.demands],
                              "why": str(info)[:60],
                              "x": [round(v, 9) for v in x],
                              "x1": [round(v, 9) for v in x1],
                              "x2": [round(v, 9) for v in x2],
                              "inst_json": inst.to_json()})
                out.write(json.dumps(fails[-1]) + "\n")
                out.flush()
        if made % 50 == 0:
            print(f"[{made}] rule ok={ok} fail={fail}", flush=True)
    out.write(json.dumps({"event": "done", "instances": made,
                          "ok": ok, "fail": fail}) + "\n")
    print(f"T5 DONE {made} instances x3: rule succeeded {ok}, failed {fail}")


if __name__ == "__main__":
    main()
