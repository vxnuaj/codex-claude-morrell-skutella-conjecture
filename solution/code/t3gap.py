"""Integrality-gap probe for the Lemma-T3 system.

For each flow, binary-search the budget scale lambda (final bound
lambda*d1 replacing d1 in the raw thresholds... more precisely: scale
the SLACK of the threshold constraints) to find the feasibility
threshold of the LP relaxation vs the IP. If lambda_IP == lambda_LP
at the resolution tested (i.e., no integrality gap at the threshold),
the T3 polytope is empirically integral => the final proof route is a
TDI/Edmonds-Giles theorem for the system, a standard-toolkit target.

Implementation: rather than scaling thresholds (which are raw
constants), we probe the native system: solve the IP and the LP
relaxation of the t3direct system per flow and record any flow with
LP-feasible but IP-infeasible (the direct gap witness). Additionally
stress with tightened systems: shrink every threshold class by a
factor: x >= tau becomes x >= tau + mu*(d1) for mu in a grid, pushing
toward infeasibility; report first-infeasibility points for LP vs IP.

Usage: python3 t3gap.py <seed> <n_inst> <out.jsonl> [x]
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


def t3_system(inst, chain, x, x1, x2, mu, integral):
    """Build & solve the t3direct system with thresholds tightened by
    mu*d1 (mu=0: native). integral: IP vs LP relaxation."""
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
    tt = mu * d[0]
    for a in range(A):
        add([N0 + a, Po + a], [float(c), float(e3v)],
            float(xp[a] + wL[a] - c), np.inf)
        add([Qo + a, Ro + a, N0 + a], [1.0, 1.0, -1.0], -np.inf, 0.0)
        add([N0 + a, Ro + a], [1.0, -1.0], -np.inf, float(q))
        add([N0 + a, Ro + a, Qo + a], [1.0, -1.0, -1.0],
            -np.inf, float(q - 1))
        if x[a] < d[1] + tt:
            add([Qo + a, Ro + a], [1.0, 1.0], -np.inf, 1.0)
        if x[a] < d[2] + tt:
            add([Qo + a, Po + a], [1.0, 1.0], -np.inf, 1.0)
        if x[a] < d[1] + d[2] - d[0] + tt:
            add([Ro + a, Po + a], [1.0, 1.0], -np.inf, 1.0)
        if x[a] < d[1] + d[2] + tt:
            add([Qo + a, Ro + a, Po + a], [1.0, 1.0, 1.0], -np.inf, 2.0)
    data, ri, ci, lbs, ubs = [], [], [], [], []
    for r, (cols, coefs, lb, ub) in enumerate(rows):
        for cc, co in zip(cols, coefs):
            ri.append(r); ci.append(cc); data.append(co)
        lbs.append(lb); ubs.append(ub)
    Amat = sparse.csr_matrix((data, (ri, ci)), shape=(len(rows), nv))
    col_lb = np.zeros(nv)
    col_ub = np.concatenate([np.full(A, q + 1.0), np.ones(3 * A)])
    integ = np.ones(nv) if integral else np.zeros(nv)
    st, xv, _ = _solve_milp_highspy(np.zeros(nv), Amat, lbs, ubs,
                                    col_lb, col_ub, integ, 30.0)
    return st == "optimal" or st == "target"


MUS = [F(0), F(1, 8), F(1, 4), F(1, 2), F(3, 4), F(1), F(3, 2), F(2)]


def main():
    seed, n_inst, outfn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    extreme = len(sys.argv) > 4 and sys.argv[4] == "x"
    if extreme:
        from alphastress import EXTREME as DLIST
    else:
        DLIST = DEMANDS
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = n_ = gaps = 0
    thr_pairs = []
    while made < n_inst:
        dp = rng.choice(DLIST)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0:
            continue
        inst = gen.random_dag_instance(rng, rng.randint(5, 9),
                                       rng.uniform(0.3, 0.75), 3,
                                       demands=dp,
                                       name=f"gap-s{seed}-{made}")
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
            n_ += 1
            # find first-infeasible mu for IP and for LP
            mu_ip = mu_lp = None
            for mu in MUS:
                if mu_ip is None and not t3_system(inst, chain, x, x1,
                                                   x2, mu, True):
                    mu_ip = mu
                if mu_lp is None and not t3_system(inst, chain, x, x1,
                                                   x2, mu, False):
                    mu_lp = mu
                if mu_ip is not None and mu_lp is not None:
                    break
            thr_pairs.append((str(mu_ip), str(mu_lp)))
            # gap witness: at mu just below mu_ip, LP feasible but IP not
            # (i.e. mu_lp > mu_ip strictly)
            if mu_ip is not None and (mu_lp is None or
                                      F(mu_lp) > F(mu_ip)):
                gaps += 1
                out.write(json.dumps(
                    {"inst": inst.name, "trial": trial,
                     "mu_ip": str(mu_ip), "mu_lp": str(mu_lp),
                     "demands": [str(v) for v in inst.demands],
                     "pw": [[str(w) for w in wl] for wl in pw],
                     "inst_json": inst.to_json()}) + "\n")
                out.flush()
                print(f"GAP: {inst.name} mu_ip={mu_ip} mu_lp={mu_lp}",
                      flush=True)
        if made % 25 == 0:
            print(f"[{made}] flows={n_} gap-witnesses={gaps}", flush=True)
    from collections import Counter
    print(f"T3GAP DONE: {n_} flows, gap-witnesses={gaps}")
    print("threshold pairs (mu_ip, mu_lp) histogram:",
          dict(Counter(thr_pairs)))


if __name__ == "__main__":
    main()
