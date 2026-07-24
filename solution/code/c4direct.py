"""Falsifier for the strong candidate lemma:

  L-C4:  every routing satisfying the Corollary-4 divisible bounds
         ( -e1 <= D_a <= max_{i in S(a)} e_i  arc-wise, floor chain )
         also satisfies the final k=3 bounds  |y^d_a - x_a| <= d1.

If L-C4 is TRUE, k=3 follows immediately from MS Corollary 4 (its mixture
members are C4-good, hence final-good).  If FALSE, Route A must genuinely
average; the certificates show exactly where.

Method: for each instance, each sampled routing r, each arc/side with
positive slack: LP over path-flows f maximizing the final violation
  side*(y^d_a - x_a) - d1
subject to r being C4-good (linear in f).  Optimum > 0 (then exactly
verified in rationals) refutes L-C4.

Usage: python3 c4direct.py <seed> <n_instances> <out.jsonl>
"""
import itertools
import json
import random
import sys
from fractions import Fraction

import numpy as np
from scipy import sparse

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance, _solve_milp_highspy, check_flow_conservation
from e1 import make_chain, sort_commodities, DEMANDS
import gen

F = Fraction


def lp_max_damage(inst, chain, routing, arc, side):
    paths = inst.paths()
    A = len(inst.arcs)
    d = [float(v) for v in inst.demands]
    e = [float(v) for v in chain]
    e1v, d1 = e[0], d[0]
    ye = [0.0] * A
    yd = [0.0] * A
    S = [set() for _ in range(A)]
    for i, p in enumerate(routing):
        for a in p:
            ye[a] += e[i]
            yd[a] += d[i]
            S[a].add(i)
    f_index = {}
    n = 0
    for i, pl in enumerate(paths):
        for pid in range(len(pl)):
            f_index[(i, pid)] = n
            n += 1

    def cols_of(a, weights):
        cols, coefs = [], []
        for i, pl in enumerate(paths):
            for pid, p in enumerate(pl):
                if a in p:
                    cols.append(f_index[(i, pid)])
                    coefs.append(weights[i])
        return cols, coefs

    we = [e[i] / d[i] for i in range(3)]
    rows, lbs, ubs = [], [], []
    for i, pl in enumerate(paths):
        rows.append(([f_index[(i, pid)] for pid in range(len(pl))],
                     [1.0] * len(pl)))
        lbs.append(d[i])
        ubs.append(d[i])
    # C4-good constraints: -e1 <= ye_a - x'_a <= max_{i in S(a)} e_i
    for a in range(A):
        cols, coefs = cols_of(a, we)
        if not cols:
            continue
        up = max((e[i] for i in S[a]), default=0.0)
        # x'_a >= ye_a - up   and   x'_a <= ye_a + e1
        rows.append((cols, coefs))
        lbs.append(ye[a] - up)
        ubs.append(ye[a] + e1v)
    c = np.zeros(n)
    ccols, ccoefs = cols_of(arc, [1.0, 1.0, 1.0])
    for col, co in zip(ccols, ccoefs):
        c[col] += side * co      # minimize side*x_a  == maximize -side*x_a
    data, ri, ci = [], [], []
    for rr, (cols, coefs) in enumerate(rows):
        for col, co in zip(cols, coefs):
            ri.append(rr)
            ci.append(col)
            data.append(co)
    Amat = sparse.csr_matrix((data, (ri, ci)), shape=(len(rows), n))
    st, xv, _ = _solve_milp_highspy(c, Amat, lbs, ubs, np.zeros(n),
                                    np.full(n, sum(d)), np.zeros(n), 20.0)
    if st != "optimal" or xv is None:
        return None
    x_arc = sum(xv[col] * co for col, co in zip(ccols, ccoefs))
    return side * (yd[arc] - x_arc) - d1, xv, f_index


def exact_check(inst, chain, routing, f_float, f_index, arc, side):
    """Exact: rationalize f, re-verify C4-goodness and the damage."""
    paths = inst.paths()
    d = inst.demands
    e = list(chain)
    f = {}
    for i, pl in enumerate(paths):
        vals = [F(max(f_float[f_index[(i, pid)]], 0.0)
                  ).limit_denominator(10**7) for pid in range(len(pl))]
        tot = sum(vals)
        if tot == 0:
            return None
        for pid in range(len(pl)):
            f[(i, pid)] = vals[pid] * d[i] / tot
    A = len(inst.arcs)
    x = [F(0)] * A
    xp = [F(0)] * A
    for (i, pid), v in f.items():
        for a in paths[i][pid]:
            x[a] += v
            xp[a] += v * e[i] / d[i]
    assert check_flow_conservation(inst, x)
    ye = [F(0)] * A
    yd = [F(0)] * A
    S = [set() for _ in range(A)]
    for i, p in enumerate(routing):
        for a in p:
            ye[a] += e[i]
            yd[a] += d[i]
            S[a].add(i)
    for a in range(A):
        up = max((e[i] for i in S[a]), default=F(0))
        if not (-e[0] <= ye[a] - xp[a] <= up):
            return None          # not C4-good exactly
    dmg = side * (yd[arc] - x[arc]) - d[0]
    if dmg <= 0:
        return None
    return {"damage": str(dmg), "x": [str(v) for v in x]}


def main():
    seed, n_inst, outfn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = lp_pos = confirmed = 0
    while made < n_inst:
        dp = rng.choice(DEMANDS)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0:
            continue
        inst = gen.random_dag_instance(rng, rng.randint(5, 9),
                                       rng.uniform(0.3, 0.75), 3,
                                       demands=dp,
                                       name=f"c4d-s{seed}-{made}")
        if inst is None:
            continue
        try:
            paths = inst.paths(max_paths_per_commodity=25)
        except RuntimeError:
            continue
        if inst.n_routings() > 4000:
            continue
        inst = sort_commodities(inst)
        paths = inst.paths()
        chain = make_chain(list(inst.demands), "floor")
        made += 1
        d = [float(v) for v in inst.demands]
        d1 = d[0]
        A = len(inst.arcs)
        arc_comm = [set() for _ in range(A)]
        for i, pl in enumerate(paths):
            for p in pl:
                for a in p:
                    arc_comm[a].add(i)
        cap = [sum(d[i] for i in arc_comm[a]) for a in range(A)]
        all_r = list(itertools.product(*paths))
        rng.shuffle(all_r)
        for routing in all_r[:40]:
            yd = [0.0] * A
            for i, p in enumerate(routing):
                for a in p:
                    yd[a] += d[i]
            cands = [(a, +1) for a in range(A) if yd[a] > d1 + 1e-9]
            cands += [(a, -1) for a in range(A) if cap[a] - yd[a] > d1 + 1e-9]
            for (a, side) in cands:
                r = lp_max_damage(inst, chain, routing, a, side)
                if r is None:
                    continue
                val, xv, f_index = r
                if val > 1e-6:
                    lp_pos += 1
                    chk = exact_check(inst, chain, routing, xv, f_index,
                                      a, side)
                    rec = {"inst": inst.name,
                           "demands": [str(v) for v in inst.demands],
                           "routing": [list(p) for p in routing],
                           "arc": a, "side": side, "lp_damage": val,
                           "exact": chk}
                    if chk is not None:
                        confirmed += 1
                        rec["L_C4_REFUTED"] = True
                    out.write(json.dumps(rec) + "\n")
                    out.flush()
        if made % 50 == 0:
            print(f"[{made}] LP-positive={lp_pos} exact-confirmed={confirmed}",
                  flush=True)
    out.write(json.dumps({"event": "done", "instances": made,
                          "lp_positive": lp_pos,
                          "confirmed": confirmed}) + "\n")
    print(f"C4DIRECT DONE {made} instances: LP-positive={lp_pos}, "
          f"exact-confirmed refutations of L-C4: {confirmed}")


if __name__ == "__main__":
    main()
