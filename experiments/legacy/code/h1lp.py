"""Direct LP attack on hypothesis H1 (the candidate lemma).

H1: for every instance, every fractional flow x, every routing y that is a
(weak) local minimum of Phi(y) = sum_a (y_a - x_a)^2 under single-commodity
path changes satisfies the two-sided d_max bounds.

Key observation: for a FIXED routing y, the local-minimum conditions are
LINEAR in x:  moving commodity i from P to P' changes Phi by
    dPhi = sum_{a in P'\\P} d_i (d_i + 2 (y_a - x_a))
         + sum_{a in P \\P'} d_i (d_i - 2 (y_a - x_a))  >= 0.
So "exists x making y a violating local min" is an LP.  For each sampled
routing and each candidate (arc, side), we maximize the violation subject
to all local-min constraints; optimum > d_max refutes H1 (after exact
verification in rational arithmetic).

Usage: python3 h1lp.py <seed> <n_instances> <out.jsonl>
"""
import itertools
import json
import random
import sys
from fractions import Fraction

import numpy as np
from scipy import sparse

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import (Instance, routing_loads, check_flow_conservation,
                    _solve_milp_highspy)
import gen


def lp_max_violation(inst, paths, routing, arc, side):
    """LP: maximize side*(y_arc - x_arc) - dmax subject to y being a weak
    Phi-local-min.  Variables: path flows f.  Returns (value, f) or None."""
    d = [float(dd) for dd in inst.demands]
    A = len(inst.arcs)
    y = [0.0] * A
    for i, p in enumerate(routing):
        for a in p:
            y[a] += d[i]
    f_index = {}
    n = 0
    for i, pl in enumerate(paths):
        for pid in range(len(pl)):
            f_index[(i, pid)] = n
            n += 1
    rows, lbs, ubs = [], [], []

    def x_cols(a):
        return [f_index[(i, pid)] for i, pl in enumerate(paths)
                for pid, p in enumerate(pl) if a in p]

    # demand constraints
    for i, pl in enumerate(paths):
        cols = [f_index[(i, pid)] for pid in range(len(pl))]
        rows.append((cols, [1.0] * len(cols)))
        lbs.append(d[i])
        ubs.append(d[i])
    # local-min constraints: for each i, each P' != P_i:
    #   sum_{a in P'\P}(d_i + 2 y_a - 2 x_a) + sum_{a in P\P'}(d_i - 2 y_a + 2 x_a) >= 0
    # linear in x: coeff -2 on x_a for a in P'\P, +2 for a in P\P'.
    for i, pl in enumerate(paths):
        P = set(routing[i])
        for pid, P2 in enumerate(pl):
            if tuple(P2) == tuple(routing[i]):
                continue
            S_add = [a for a in P2 if a not in P]
            S_del = [a for a in P if a not in P2]
            const = sum(d[i] + 2 * y[a] for a in S_add) + \
                    sum(d[i] - 2 * y[a] for a in S_del)
            coef = {}
            for a in S_add:
                for c in x_cols(a):
                    coef[c] = coef.get(c, 0.0) - 2.0
            for a in S_del:
                for c in x_cols(a):
                    coef[c] = coef.get(c, 0.0) + 2.0
            cc = sorted(coef)
            rows.append((cc, [coef[c] for c in cc]))
            lbs.append(-const)
            ubs.append(np.inf)
    # objective: maximize side*(y_arc - x_arc)  => minimize side*x_arc
    c = np.zeros(n)
    for col in x_cols(arc):
        c[col] += float(side)
    data, ri, ci = [], [], []
    for r, (cols, coefs) in enumerate(rows):
        for col, co in zip(cols, coefs):
            ri.append(r)
            ci.append(col)
            data.append(co)
    Amat = sparse.csr_matrix((data, (ri, ci)), shape=(len(rows), n))
    lb = np.zeros(n)
    ub = np.full(n, float(inst.total_demand))
    st, xv, _ = _solve_milp_highspy(c, Amat, lbs, ubs, lb, ub,
                                    np.zeros(n), 30.0)
    if st != "optimal" or xv is None:
        return None
    x_arc = sum(xv[col] for col in x_cols(arc))
    val = side * (y[arc] - x_arc) - float(inst.dmax)
    return val, xv, f_index


def exact_check(inst, paths, routing, f_float, f_index):
    """Rationalize f, verify local-min property and violation EXACTLY."""
    F = Fraction
    f = {}
    for (i, pid), idx in f_index.items():
        f[(i, pid)] = F(max(f_float[idx], 0.0)).limit_denominator(10**7)
    for i, pl in enumerate(paths):
        tot = sum(f[(i, pid)] for pid in range(len(pl)))
        if tot == 0:
            return None
        sc = inst.demands[i] / tot
        for pid in range(len(pl)):
            f[(i, pid)] *= sc
    A = len(inst.arcs)
    x = [F(0)] * A
    for (i, pid), v in f.items():
        for a in paths[i][pid]:
            x[a] += v
    assert check_flow_conservation(inst, x)
    y = routing_loads(inst, routing)
    dmax = inst.dmax

    def phi(yy):
        return sum((yy[a] - x[a]) ** 2 for a in range(A))

    ph = phi(y)
    for i, pl in enumerate(paths):
        for P2 in pl:
            if P2 == routing[i]:
                continue
            y2 = list(y)
            for a in routing[i]:
                y2[a] -= inst.demands[i]
            for a in P2:
                y2[a] += inst.demands[i]
            if phi(y2) < ph:
                return None       # not a local min exactly
    viol = max(max(y[a] - x[a] - dmax, x[a] - y[a] - dmax) for a in range(A))
    return (x, viol) if viol > 0 else None


def main():
    seed, n_inst, outfn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = lp_pos = confirmed = 0
    while made < n_inst:
        k = rng.choice([2, 3, 3, 3, 4, 4])
        dp = tuple(rng.randint(1, 9) for _ in range(k))
        inst = gen.random_dag_instance(rng, rng.randint(5, 9),
                                       rng.uniform(0.3, 0.8), k, demands=dp,
                                       name=f"h1lp-s{seed}-{made}")
        if inst is None:
            continue
        try:
            paths = inst.paths(max_paths_per_commodity=30)
        except RuntimeError:
            continue
        if inst.n_routings() > 100_000:
            continue
        made += 1
        d = [float(dd) for dd in inst.demands]
        dmax = float(inst.dmax)
        caps = [sum(d[i] for i in range(k)
                    if any(a in p for p in paths[i]))
                for a in range(len(inst.arcs))]
        all_routings = list(itertools.product(*paths))
        rng.shuffle(all_routings)
        for routing in all_routings[:60]:
            y = [0.0] * len(inst.arcs)
            for i, p in enumerate(routing):
                for a in p:
                    y[a] += d[i]
            cands = []
            for a in range(len(inst.arcs)):
                if y[a] > dmax + 1e-9:
                    cands.append((a, +1))
                if caps[a] - y[a] > dmax + 1e-9:
                    cands.append((a, -1))
            for (a, side) in cands:
                r = lp_max_violation(inst, paths, routing, a, side)
                if r is None:
                    continue
                val, xv, f_index = r
                if val > 1e-6:
                    lp_pos += 1
                    chk = exact_check(inst, paths, routing, xv, f_index)
                    rec = {"inst": inst.name, "demands": list(dp),
                           "routing_arcs": [list(p) for p in routing],
                           "arc": a, "side": side, "lp_val": val,
                           "exact": None if chk is None else str(chk[1])}
                    if chk is not None:
                        confirmed += 1
                        rec["inst_json"] = inst.to_json(chk[0])
                        print("*** H1 REFUTED (exact) ***", flush=True)
                    out.write(json.dumps(rec) + "\n")
                    out.flush()
        if made % 25 == 0:
            print(f"[{made}] LP-positive: {lp_pos}, exact-confirmed: "
                  f"{confirmed}", flush=True)
    out.write(json.dumps({"event": "done", "instances": made,
                          "lp_positive": lp_pos,
                          "exact_confirmed": confirmed}) + "\n")
    print(f"DONE {made} instances; LP-positive {lp_pos}; "
          f"exact-confirmed {confirmed}")


if __name__ == "__main__":
    main()
