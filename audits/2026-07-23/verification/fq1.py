"""fq1.py — O2.3 coexistence falsifier (q=1, m=1).

Question: can a mid arc a* have FORCED n~=2 (CAP-M1 + cap-1-at-a*
infeasible) while head(a*) cannot reach t3?

Topology (t3-early downstream zigzag): outside chain h_0=s..h_{K+1};
T3 hangs off h_1 (so any vertex h_j, j>=2, and everything fed only
forward from it cannot reach T3); inside spine b_1..b_K (cut region,
s outside); per segment: E entry arcs h_{i-1}->g_{i,e}->b_i, exit
b_i->o_i, connector o_i->h_i. a* := the LAST exit (b_K->o_K):
head(a*)=o_K reaches only h_K -> h_{K+1} -> T1/T2-side, never T3.
T1 placement in/out per flag; T2 inside (off b_K).

For each LP-feasible steered flow (a* mid, p1(a*) suppressed, returns
forcing entering n~lo): exact check of system C (CAP-M1 caps + cap 1
at a*) at the designated cut. Any violation => forced n~=2 at a
t3-unreachable mid arc => forced {Q,R} pairing at x<d2 (q=1: the two
units are THE t1-unit and THE t2-unit) => JS-m=1 architecture broken
at this flow. Then immediately check the CONJECTURE on that flow
(exhaustive routing search, exact).
"""
import sys
from fractions import Fraction as F
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
LEGACY_CODE = REPO_ROOT / "experiments" / "legacy" / "code"
VERIFICATION_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(LEGACY_CODE))
sys.path.insert(0, str(VERIFICATION_DIR))

import numpy as np  # noqa: E402
from scipy import optimize, sparse  # noqa: E402

from usflow import Instance, min_max_violation  # noqa: E402
from e1 import make_chain, sort_commodities  # noqa: E402
from sstar import window_data  # noqa: E402
from fc_check import nlo_vec, supply  # noqa: E402
from t1cap import INF  # noqa: E402


def build_t3early(K, E, t1_inside, variant=0):
    nodes = [f"h{i}" for i in range(K + 2)]
    nodes += [f"b{i}" for i in range(1, K + 1)]
    nodes += [f"o{i}" for i in range(1, K + 1)]
    nodes += [f"g{i}_{e}" for i in range(1, K + 1) for e in range(E)]
    nodes += ["T1", "T2", "T3"]
    arcs = []
    for i in range(K + 1):
        arcs.append((f"h{i}", f"h{i+1}"))
    if variant == 0:
        arcs.append(("h0", "T3"))     # t3 at source side (z-free world)
    else:
        arcs.append((f"h{K}", "T3"))  # t3 mid-chain: reachable from o_i (i<K) only
    for i in range(1, K + 1):
        for e in range(E):
            arcs.append((f"h{i-1}", f"g{i}_{e}"))
            arcs.append((f"g{i}_{e}", f"b{i}"))
        arcs.append((f"b{i}", f"o{i}"))
        if variant == 1 and i == K:
            arcs.append((f"o{i}", f"h{K+1}"))   # last pocket skips h_K
        else:
            arcs.append((f"o{i}", f"h{i}"))
        if i < K:
            arcs.append((f"b{i}", f"b{i+1}"))
    arcs.append((f"b{K}", "T2"))
    if t1_inside:
        arcs.append((f"b{K}", "T1"))
    else:
        arcs.append((f"h{K+1}", "T1"))
    return nodes, arcs


def reaches(nodes, arcs, src, dst):
    adj = {}
    for tl, hd in arcs:
        adj.setdefault(tl, []).append(hd)
    seen = {src}
    stack = [src]
    while stack:
        v = stack.pop()
        if v == dst:
            return True
        for w in adj.get(v, []):
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return False


def try_cfg(K, E, demands, t1_inside, tvec, beta, variant=0, delta=F(1, 50)):
    d1, d2, d3 = [F(v) for v in demands]
    chain = make_chain([d1, d2, d3], "floor")
    e1v, e2v, e3v = chain
    c = e2v
    q = int(e1v / e2v)
    nodes, arcs = build_t3early(K, E, t1_inside, variant)
    inst = Instance(nodes, arcs, "h0", ["T1", "T2", "T3"],
                    [d1, d2, d3], name=f"t3e{K}x{E}")
    A = len(arcs)
    aidx = {a: i for i, a in enumerate(arcs)}
    exits = [aidx[(f"b{i}", f"o{i}")] for i in range(1, K + 1)]
    astar = exits[-1]
    entries = [aidx[(f"g{i}_{e}", f"b{i}")]
               for i in range(1, K + 1) for e in range(E)]
    nv = 3 * A
    Aeq_r, beq = [], []
    for ci, (dm, term) in enumerate(zip([d1, d2, d3], ["T1", "T2", "T3"])):
        for v in nodes:
            row = {}
            for ai, (tl, hd) in enumerate(arcs):
                if tl == v:
                    row[ci * A + ai] = 1.0
                if hd == v:
                    row[ci * A + ai] = -1.0
            rhs = float(dm) if v == "h0" else (-float(dm) if v == term
                                               else 0.0)
            Aeq_r.append(row); beq.append(rhs)
    Aub_r, bub = [], []
    for ai in exits:
        Aub_r.append({ai: -1.0, A + ai: -1.0, 2 * A + ai: -1.0})
        bub.append(-float(d3))
        Aub_r.append({ai: 1.0, A + ai: 1.0, 2 * A + ai: 1.0})
        bub.append(float(d2 - delta))
    # steering: suppress commodity-1 presence at a*
    Aub_r.append({astar: 1.0})
    bub.append(float(beta * d1))
    r1, r2 = float(e1v / d1), float(e2v / d2)
    rho1, rho2 = float(d1 - e1v), float(d2 - e2v)
    for j, ai in enumerate(entries):
        t = tvec[j % len(tvec)]
        if t == 3:
            Aub_r.append({ai: -(r1 + rho1 / float(d1)),
                          A + ai: -(r2 + rho2 / float(d2)),
                          2 * A + ai: -1.0})
            bub.append(-(float(2 * c + delta) + rho1))
            Aub_r.append({ai: -(rho1 / float(d1)),
                          A + ai: -(rho2 / float(d2))})
            bub.append(-rho1)
        else:
            Aub_r.append({ai: -r1, A + ai: -r2, 2 * A + ai: -1.0})
            bub.append(-float(c * t + delta))
    def mat(rows, ncols):
        ri, ci_, vv = [], [], []
        for i, r in enumerate(rows):
            for cc, val in r.items():
                ri.append(i); ci_.append(cc); vv.append(val)
        return sparse.csr_matrix((vv, (ri, ci_)), shape=(len(rows), ncols))
    res = optimize.linprog(np.zeros(nv), A_ub=mat(Aub_r, nv),
                           b_ub=np.array(bub), A_eq=mat(Aeq_r, nv),
                           b_eq=np.array(beq), bounds=[(0, None)] * nv,
                           method="highs")
    if not res.success:
        return None
    xf = [F(v).limit_denominator(10 ** 7) for v in res.x]
    x1v, x2v, x3v = xf[:A], xf[A:2 * A], xf[2 * A:]
    def divs_ok(xc, dm, term):
        dv = {v: F(0) for v in nodes}
        for ai, (tl, hd) in enumerate(arcs):
            dv[tl] += xc[ai]; dv[hd] -= xc[ai]
        return all(dv[v] == (dm if v == "h0" else (-dm if v == term else 0))
                   for v in nodes)
    if not (divs_ok(x1v, d1, "T1") and divs_ok(x2v, d2, "T2")
            and divs_ok(x3v, d3, "T3")):
        return ("inexact",)
    x = [x1v[a] + x2v[a] + x3v[a] for a in range(A)]
    inst2 = sort_commodities(inst)
    # confirm t3-unreachability of head(a*) (structural; skip if violated)
    if reaches(nodes, arcs, f"o{K}", "T3"):
        return ("t3-reachable-skip",)
    # system C check at designated cut
    xp, wU, wL, p1, p2 = window_data(inst2, chain, x, x1v, x2v)
    lo = nlo_vec(inst2, chain, xp, wL)
    b = supply(inst2, chain, True)
    Sset = {f"b{i}" for i in range(1, K + 1)} | {"T2"}
    if t1_inside:
        Sset.add("T1")
    bS = sum(b[v] for v in Sset)
    cap = 0
    lo_in = 0
    ok = True
    d = inst2.demands
    for ai, (tl, hd) in enumerate(inst2.arcs):
        tin, hin = tl in Sset, hd in Sset
        if tin and not hin:
            if x[ai] < d[2]:
                u = 1
            elif x[ai] < d[1]:
                u = q + 1
            else:
                ok = False
                break
            if ai == astar:
                u = min(u, 1)
            cap += u
        elif hin and not tin:
            lo_in += lo[ai]
    if ok and bS + lo_in > cap:
        return ("FORCED-PAIRING-WITNESS", dict(
            K=K, E=E, demands=[str(v) for v in demands],
            t1_inside=t1_inside, bS=bS, lo_in=lo_in, cap=cap,
            x_astar=str(x[astar])), inst2, x, (x1v, x2v, x3v))
    return ("cut-ok", dict(bS=bS, lo_in=lo_in,
                           cap=cap if ok else None, allcapped=ok))


def main():
    demands_list = [(11, 11, 6), (9, 9, 5), (7, 7, 4), (5, 5, 3),
                    (13, 13, 7), (7, 6, 4), (9, 8, 5)]
    hits = []
    for demands in demands_list:
        for K in (1, 2, 3, 4):
            for E in (1, 2, 3):
                for t1in in (True, False):
                    for tvec in ([1], [2], [3], [1, 2], [3, 1], [2, 3]):
                        for beta in (F(1, 10), F(3, 10), F(1, 2)):
                          for variant in (0, 1):
                            if variant == 1 and K < 2:
                                continue
                            r = try_cfg(K, E, demands, t1in, tvec, beta,
                                        variant)
                            if r and r[0] == "FORCED-PAIRING-WITNESS":
                                print("***", r[1], flush=True)
                                hits.append(r)
    print(f"\nforced-pairing witnesses: {len(hits)}")
    if hits:
        # conjecture-level check on the first witness
        _, info, inst2, x, _ = hits[0]
        print("checking Conjecture 1 on the witness flow (exact)...")
        v = min_max_violation(inst2, x)
        print("min-max violation over all routings:", v)
    else:
        print("coexistence NOT realized: no forced n~=2 at any "
              "t3-unreachable mid arc in this attack family "
              "(supports the pi-coverage theorem).")


if __name__ == "__main__":
    main()
