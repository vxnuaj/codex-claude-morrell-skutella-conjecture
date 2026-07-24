"""Scalable LP attack on H1-strict via shortest-path duality.

Routing y is a weak Phi-local-min  <=>  for each commodity i, its path P_i
is a minimum-weight s->t_i path w.r.t. arc weights
    w^i_a(x) = 2(y_a - x_a) + d_i - 2 d_i [a in P_i],
which by LP duality is equivalent to the existence of node potentials pi^i:
    pi^i_v - pi^i_u <= w^i_a(x)        for every arc a=(u,v),
    pi^i_{t_i} = sum_{a in P_i} w^i_a(x)   (P_i attains the minimum).
These constraints are JOINTLY LINEAR in (x, pi), so the search for
(x, potentials) making a FIXED routing a violating local minimum is an LP
of size O(k(|V|+|A|)) -- independent of the number of paths.  This scales
the H1 attack to long graphs where path enumeration is impossible (the
regime where quadratic-potential escape arguments are weakest).

For each sampled routing we also measure STRICTNESS at the LP optimum:
whether some non-P_i shortest path attains equality (plateau) -- detected
by re-running descent from the certificate and checking escape.

Usage: python3 h1lp2.py <seed> <n_instances> <out.jsonl> [--long]
"""
import json
import random
import sys

import numpy as np
from scipy import sparse

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance, _solve_milp_highspy
from descend import descend, sp_best_response
from descend_long import long_layered, reachable_to, sample_path
import gen


def build_lp(inst, routing, arc_e, side):
    """LP: maximize side*(y_e - x_e) subject to:
       - x is a fractional flow (arc form: conservation + nonneg);
       - for each commodity i: potentials certify P_i is w^i-shortest.
    Variables: x_a (A), pi^i_v (k*V).  Returns (val, x) or None."""
    A = len(inst.arcs)
    V = list(inst.nodes)
    vi = {v: j for j, v in enumerate(V)}
    k = inst.k
    d = [float(dd) for dd in inst.demands]
    y = [0.0] * A
    for i, p in enumerate(routing):
        for a in p:
            y[a] += d[i]
    nx = A
    npi = k * len(V)
    n = nx + npi

    def pidx(i, v):
        return nx + i * len(V) + vi[v]

    rows, lbs, ubs = [], [], []
    # flow conservation for aggregate x (single-source => commodity
    # decomposition exists automatically on a DAG)
    excess = {v: 0.0 for v in V}
    excess[inst.source] -= float(inst.total_demand)
    for t, dd in zip(inst.terminals, inst.demands):
        excess[t] += float(dd)
    for v in V:
        cols, coefs = [], []
        for a, (u, w) in enumerate(inst.arcs):
            if w == v:
                cols.append(a)
                coefs.append(1.0)
            if u == v:
                cols.append(a)
                coefs.append(-1.0)
        rows.append((cols, coefs))
        lbs.append(excess[v])
        ubs.append(excess[v])
    # potential constraints: pi_v - pi_u - w^i_a(x) <= 0
    # w^i_a(x) = 2 y_a + d_i - 2 d_i [a in P_i] - 2 x_a
    for i in range(k):
        Pset = set(routing[i])
        for a, (u, w) in enumerate(inst.arcs):
            wconst = 2 * y[a] + d[i] - (2 * d[i] if a in Pset else 0.0)
            # pi_w - pi_u + 2 x_a <= wconst
            rows.append(([pidx(i, w), pidx(i, u), a],
                         [1.0, -1.0, 2.0]))
            lbs.append(-np.inf)
            ubs.append(wconst)
        # equality along P_i: pi_{t_i} - pi_s = sum_{a in P_i} w^i_a(x)
        # i.e. pi_t - pi_s + 2*sum_{a in P_i} x_a = sum wconst
        tot = sum(2 * y[a] + d[i] - 2 * d[i] for a in routing[i])
        cols = [pidx(i, inst.terminals[i]), pidx(i, inst.source)]
        coefs = [1.0, -1.0]
        for a in routing[i]:
            cols.append(a)
            coefs.append(2.0)
        rows.append((cols, coefs))
        lbs.append(tot)
        ubs.append(tot)
    # objective: maximize side*(y_e - x_e) => minimize side*x_e
    c = np.zeros(n)
    c[arc_e] = float(side)
    data, ri, ci = [], [], []
    for r, (cols, coefs) in enumerate(rows):
        for col, co in zip(cols, coefs):
            ri.append(r)
            ci.append(col)
            data.append(co)
    Amat = sparse.csr_matrix((data, (ri, ci)), shape=(len(rows), n))
    lb = np.concatenate([np.zeros(A), np.full(npi, -1e5)])
    ub = np.concatenate([np.full(A, float(inst.total_demand)),
                         np.full(npi, 1e5)])
    st, xv, _ = _solve_milp_highspy(c, Amat, lbs, ubs, lb, ub,
                                    np.zeros(n), 60.0)
    if st != "optimal" or xv is None:
        return None
    xval = xv[:A]
    return side * (y[arc_e] - xval[arc_e]) - float(inst.dmax), xval, y


def main():
    seed, n_inst, outfn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    use_long = "--long" in sys.argv
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = lp_pos = escaped = robust = 0
    while made < n_inst:
        if use_long:
            inst = long_layered(rng, f"h1lp2L-s{seed}-{made}")
        else:
            k = rng.choice([3, 3, 4, 5])
            dp = tuple(rng.randint(1, 9) for _ in range(k))
            inst = gen.random_dag_instance(rng, rng.randint(8, 14),
                                           rng.uniform(0.25, 0.6), k,
                                           demands=dp,
                                           name=f"h1lp2-s{seed}-{made}")
        if inst is None:
            continue
        made += 1
        A = len(inst.arcs)
        d = [float(dd) for dd in inst.demands]
        dmax = float(inst.dmax)
        order = inst.topo_order()
        succ = {v: [] for v in inst.nodes}
        for aid, (u, v) in enumerate(inst.arcs):
            succ[u].append((aid, v))
        reach = [reachable_to(inst, t) for t in inst.terminals]
        caps = [sum(d[i] for i in range(inst.k)
                    if any(a2 == a for a2 in
                           range(A) if False) or True)
                for a in range(A)]  # loose cap: total demand
        for trial in range(6):
            routing = tuple(sample_path(inst, rng, i, succ, reach)
                            for i in range(inst.k))
            y = [0.0] * A
            for i, p in enumerate(routing):
                for a in p:
                    y[a] += d[i]
            cands = [(a, +1) for a in range(A) if y[a] > dmax + 1e-9]
            cands += [(a, -1) for a in range(A)
                      if float(inst.total_demand) - y[a] > dmax + 1e-9]
            rng.shuffle(cands)
            for (a, side) in cands[:8]:
                r = build_lp(inst, routing, a, side)
                if r is None:
                    continue
                val, xval, yv = r
                if val <= 1e-6:
                    continue
                lp_pos += 1
                # is this a plateau (escapable) or robust violation?
                # run strict descent from the certificate routing
                routing2, loads = descend(inst, list(xval), routing,
                                          order, succ)
                viol2 = max(max(loads[b] - xval[b] - dmax,
                                xval[b] - loads[b] - dmax)
                            for b in range(A))
                if viol2 <= 1e-6:
                    escaped += 1
                else:
                    robust += 1
                    out.write(json.dumps({
                        "inst": inst.name, "arcs": A, "k": inst.k,
                        "demands": [str(x) for x in inst.demands],
                        "arc": a, "side": side, "lp_viol": val,
                        "post_descent_viol": viol2,
                        "inst_json": inst.to_json(
                            [round(v, 9) for v in xval])}) + "\n")
                    out.flush()
                    print(f"*** ROBUST violating local min: {inst.name} "
                          f"viol={viol2:.4f}", flush=True)
        if made % 20 == 0:
            print(f"[{made}] LP-positive {lp_pos}, escaped-by-descent "
                  f"{escaped}, ROBUST {robust}", flush=True)
    out.write(json.dumps({"event": "done", "instances": made,
                          "lp_positive": lp_pos, "escaped": escaped,
                          "robust": robust}) + "\n")
    print(f"DONE {made}: LP-positive {lp_pos}, escaped {escaped}, "
          f"robust {robust}")


if __name__ == "__main__":
    main()
