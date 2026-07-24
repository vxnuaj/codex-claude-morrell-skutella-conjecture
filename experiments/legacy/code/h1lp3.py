"""Decisive falsifier for H1-STRICT: LP attack with a strictness margin.

Searches for (x, routing) where the routing is a strict local minimum of
Phi with margin sigma0 (every single-commodity alternative costs at least
w(P_i) + sigma0) AND some arc violates the two-sided d_max bounds.

Encoding (jointly linear in x and the potentials; sound and complete):
  * alpha^i: forward potentials, alpha_s = 0, alpha_v - alpha_u <= w^i_a,
    with equality summed along P_i (certifies P_i is shortest);
  * beta^i: backward potentials, beta_{t_i} = 0, beta_u - beta_v <= w^i_a
    for a=(u,v) (certifies beta_u lower-bounds dist(u -> t_i));
  * margin rows: for every arc b not in P_i usable by commodity i:
        alpha_{tail b} + w^i_b + beta_{head b} >= alpha_{t_i} + sigma0.
    Any alternative path must use such an arc b, and costs at least the
    LHS, hence at least w(P_i) + sigma0: strictness by margin sigma0.
  Completeness: true shortest-path distances realize alpha, beta.

If across an adversarial corpus (esp. long graphs) no violating
margin-strict local min exists, H1-strict survives its strongest attack
and (via Fact 2 of NOTES-H1.md) remains a live proof route.

Usage: python3 h1lp3.py <seed> <n_instances> <sigma0_frac> <out.jsonl> [--long]
"""
import json
import random
import sys

import numpy as np
from scipy import sparse

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance, _solve_milp_highspy
from descend_long import long_layered, reachable_to, sample_path
import gen


def build_strict_lp(inst, routing, arc_e, side, sigma0, reach):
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
    nV = len(V)
    n = nx + 2 * k * nV     # x, alpha^i, beta^i

    def ai(i, v):
        return nx + i * nV + vi[v]

    def bi(i, v):
        return nx + k * nV + i * nV + vi[v]

    rows, lbs, ubs = [], [], []
    # flow conservation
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
    for i in range(k):
        Pset = set(routing[i])
        t = inst.terminals[i]

        def wconst(a):
            return 2 * y[a] + d[i] - (2 * d[i] if a in Pset else 0.0)

        # alpha feasibility: alpha_w - alpha_u + 2 x_a <= wconst(a)
        for a, (u, w) in enumerate(inst.arcs):
            rows.append(([ai(i, w), ai(i, u), a], [1.0, -1.0, 2.0]))
            lbs.append(-np.inf)
            ubs.append(wconst(a))
        # alpha_s = 0
        rows.append(([ai(i, inst.source)], [1.0]))
        lbs.append(0.0)
        ubs.append(0.0)
        # equality along P_i: alpha_{t_i} + 2*sum_{a in P_i} x_a = sum wconst
        tot = sum(wconst(a) for a in routing[i])
        cols = [ai(i, t)]
        coefs = [1.0]
        for a in routing[i]:
            cols.append(a)
            coefs.append(2.0)
        rows.append((cols, coefs))
        lbs.append(tot)
        ubs.append(tot)
        # beta feasibility: beta_u - beta_w + 2 x_a <= wconst(a)
        for a, (u, w) in enumerate(inst.arcs):
            rows.append(([bi(i, u), bi(i, w), a], [1.0, -1.0, 2.0]))
            lbs.append(-np.inf)
            ubs.append(wconst(a))
        # beta_{t_i} = 0
        rows.append(([bi(i, t)], [1.0]))
        lbs.append(0.0)
        ubs.append(0.0)
        # margin rows: for b=(u,w) not in P_i, usable by i:
        # alpha_u + wconst(b) - 2 x_b + beta_w >= alpha_{t_i} + sigma0
        for b, (u, w) in enumerate(inst.arcs):
            if b in Pset:
                continue
            if w not in reach[i] and w != t:
                continue
            rows.append(([ai(i, u), b, bi(i, w), ai(i, t)],
                         [1.0, -2.0, 1.0, -1.0]))
            lbs.append(sigma0 - wconst(b))
            ubs.append(np.inf)
    # objective: maximize side*(y_e - x_e) => minimize side * x_e
    c = np.zeros(n)
    c[arc_e] = float(side)
    data, ri, ci = [], [], []
    for r, (cols, coefs) in enumerate(rows):
        for col, co in zip(cols, coefs):
            ri.append(r)
            ci.append(col)
            data.append(co)
    Amat = sparse.csr_matrix((data, (ri, ci)), shape=(len(rows), n))
    lb = np.concatenate([np.zeros(A), np.full(2 * k * nV, -1e6)])
    ub = np.concatenate([np.full(A, float(inst.total_demand)),
                         np.full(2 * k * nV, 1e6)])
    st, xv, _ = _solve_milp_highspy(c, Amat, lbs, ubs, lb, ub,
                                    np.zeros(n), 60.0)
    if st != "optimal" or xv is None:
        return None
    return float(side * (y[arc_e] - xv[arc_e]) - float(inst.dmax)), xv[:A]


def main():
    seed = int(sys.argv[1])
    n_inst = int(sys.argv[2])
    sigma_frac = float(sys.argv[3])
    outfn = sys.argv[4]
    use_long = "--long" in sys.argv
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = lp_pos = 0
    while made < n_inst:
        if use_long:
            inst = long_layered(rng, f"h1lp3L-s{seed}-{made}")
        else:
            k = rng.choice([3, 4, 5])
            dp = tuple(rng.randint(1, 9) for _ in range(k))
            inst = gen.random_dag_instance(rng, rng.randint(8, 14),
                                           rng.uniform(0.25, 0.6), k,
                                           demands=dp,
                                           name=f"h1lp3-s{seed}-{made}")
        if inst is None:
            continue
        made += 1
        sigma0 = sigma_frac * float(inst.dmax)
        A = len(inst.arcs)
        d = [float(dd) for dd in inst.demands]
        dmax = float(inst.dmax)
        order = inst.topo_order()
        succ = {v: [] for v in inst.nodes}
        for aid, (u, v) in enumerate(inst.arcs):
            succ[u].append((aid, v))
        reach = [reachable_to(inst, t) for t in inst.terminals]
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
            for (a, side) in cands[:6]:
                r = build_strict_lp(inst, routing, a, side, sigma0, reach)
                if r is None:
                    continue
                val, xval = r
                if val > 1e-6:
                    lp_pos += 1
                    out.write(json.dumps({
                        "inst": inst.name, "arcs": A, "k": inst.k,
                        "sigma0": sigma0, "lp_viol": val,
                        "routing": [list(p) for p in routing],
                        "inst_json": inst.to_json(
                            [round(v, 9) for v in xval])}) + "\n")
                    out.flush()
                    print(f"*** margin-strict violating local min: "
                          f"{inst.name} viol={val:.4f} sigma0={sigma0:.3f}",
                          flush=True)
        if made % 20 == 0:
            print(f"[{made}] margin-strict LP positives: {lp_pos}",
                  flush=True)
    out.write(json.dumps({"event": "done", "instances": made,
                          "lp_positive": lp_pos,
                          "sigma_frac": sigma_frac}) + "\n")
    print(f"DONE {made} instances, sigma0={sigma_frac}*dmax: "
          f"margin-strict violating minima found: {lp_pos}")


if __name__ == "__main__":
    main()
