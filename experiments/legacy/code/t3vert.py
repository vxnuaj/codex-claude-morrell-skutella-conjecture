"""Vertex-structure probe of the native T3 polytope.

For each flow: solve the LP relaxation of the T3 system with several
random objectives (each optimum is a vertex); record whether the
(Q,R,pi)-parts are integral (paths), whether n is integral, and the
fractionality profile. If native vertices are (nearly) always
path-integral, the no-gap proof target refines to a vertex-integrality
theorem; systematically fractional vertices become study objects.

Usage: python3 t3vert.py <seed> <n_inst> <out.jsonl> [x]
"""
import json
import random
import sys
from fractions import Fraction

import numpy as np
from scipy import sparse

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance, _solve_milp_highspy
from e1 import make_chain, sort_commodities, DEMANDS
from sstar import exact_flow, window_data
import gen

F = Fraction


def t3_lp_vertex(inst, chain, x, x1, x2, rng):
    e1v, e2v, e3v = chain
    d = inst.demands
    c = e2v
    q = int(e1v / e2v)
    A = len(inst.arcs)
    xp, wU, wL, _, _ = window_data(inst, chain, x, x1, x2)
    V = list(inst.nodes)
    N0, Qo, Ro, Po = 0, A, 2 * A, 3 * A
    nv = 4 * A
    rows = []

    def add(cols, coefs, lb, ub):
        rows.append((cols, coefs, lb, ub))

    for v in V:
        outs = [a for a, (u, _) in enumerate(inst.arcs) if u == v]
        ins = [a for a, (_, w) in enumerate(inst.arcs) if w == v]
        bb = float((q + 1) * (1 if v == inst.source else 0)
                   - q * (1 if v == inst.terminals[0] else 0)
                   - (1 if v == inst.terminals[1] else 0))
        add([N0 + a for a in outs] + [N0 + a for a in ins],
            [1.0] * len(outs) + [-1.0] * len(ins), bb, bb)
        for off, ti in ((Qo, inst.terminals[0]), (Ro, inst.terminals[1]),
                        (Po, inst.terminals[2])):
            bb = (1.0 if v == inst.source else 0.0) - \
                 (1.0 if v == ti else 0.0)
            add([off + a for a in outs] + [off + a for a in ins],
                [1.0] * len(outs) + [-1.0] * len(ins), bb, bb)
    for a in range(A):
        add([N0 + a, Po + a], [float(c), float(e3v)],
            float(xp[a] + wL[a] - c), np.inf)
        add([Qo + a, Ro + a, N0 + a], [1.0, 1.0, -1.0], -np.inf, 0.0)
        add([N0 + a, Ro + a], [1.0, -1.0], -np.inf, float(q))
        add([N0 + a, Ro + a, Qo + a], [1.0, -1.0, -1.0],
            -np.inf, float(q - 1))
        if x[a] < d[1]:
            add([Qo + a, Ro + a], [1.0, 1.0], -np.inf, 1.0)
        if x[a] < d[2]:
            add([Qo + a, Po + a], [1.0, 1.0], -np.inf, 1.0)
        if x[a] < d[1] + d[2] - d[0]:
            add([Ro + a, Po + a], [1.0, 1.0], -np.inf, 1.0)
        if x[a] < d[1] + d[2]:
            add([Qo + a, Ro + a, Po + a], [1.0, 1.0, 1.0], -np.inf, 2.0)
    data, ri, ci, lbs, ubs = [], [], [], [], []
    for r, (cols, coefs, lb, ub) in enumerate(rows):
        for cc, co in zip(cols, coefs):
            ri.append(r); ci.append(cc); data.append(co)
        lbs.append(lb); ubs.append(ub)
    Amat = sparse.csr_matrix((data, (ri, ci)), shape=(len(rows), nv))
    col_lb = np.zeros(nv)
    col_ub = np.concatenate([np.full(A, q + 1.0), np.ones(3 * A)])
    cost = np.array([rng.uniform(-1, 1) for _ in range(nv)])
    st, xv, _ = _solve_milp_highspy(cost, Amat, lbs, ubs, col_lb,
                                    col_ub, np.zeros(nv), 30.0)
    if st not in ("optimal", "target") or xv is None:
        return None
    def frac(v):
        return abs(v - round(v)) > 1e-6
    paths_frac = sum(1 for v in xv[A:] if frac(v))
    n_frac = sum(1 for v in xv[:A] if frac(v))
    return paths_frac, n_frac


def main():
    seed, n_inst, outfn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    extreme = len(sys.argv) > 4 and sys.argv[4] == "x"
    if extreme:
        from alphastress import EXTREME as DLIST
    else:
        DLIST = DEMANDS
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = draws = int_draws = flows_allint = flows = 0
    frac_profiles = []
    while made < n_inst:
        dp = rng.choice(DLIST)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0:
            continue
        inst = gen.random_dag_instance(rng, rng.randint(5, 9),
                                       rng.uniform(0.3, 0.75), 3,
                                       demands=dp,
                                       name=f"vt-s{seed}-{made}")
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
        for trial in range(2):
            pw, x, x1, x2 = exact_flow(inst, rng)
            flows += 1
            all_int = True
            for k in range(5):
                res = t3_lp_vertex(inst, chain, x, x1, x2, rng)
                if res is None:
                    continue
                pf, nf = res
                draws += 1
                if pf == 0:
                    int_draws += 1
                else:
                    all_int = False
                    frac_profiles.append((pf, nf))
            flows_allint += all_int
        if made % 25 == 0:
            print(f"[{made}] draws={draws} path-integral={int_draws} "
                  f"flows-all-integral={flows_allint}/{flows}", flush=True)
    print(f"T3VERT DONE: {draws} vertex draws, path-integral="
          f"{int_draws} ({100*int_draws/max(1,draws):.1f}%); "
          f"flows with all draws integral: {flows_allint}/{flows}")
    if frac_profiles:
        import collections
        print("fractional profiles (paths_frac, n_frac):",
              dict(collections.Counter(frac_profiles).most_common(10)))


if __name__ == "__main__":
    main()
