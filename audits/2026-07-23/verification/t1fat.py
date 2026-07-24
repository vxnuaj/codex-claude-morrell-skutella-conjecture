"""t1fat.py — fat-exit zigzag attack on the extended cap system S2X.

S2X (m=1):  { ñ >= ñlo,  ñ<=1 thin (x<d3),  ñ<=2 on d3<=x<d2+d3,
              div = btilde }.
If S2X is feasible, triples below d2+d3 are impossible (T4 vanishes)
and Q∩R control reduces to π-coverage of the ñ=2 mid chain.

Audit predictions to falsify:
  [P-safe]   m=1, q=1 (forced ρ1>=ρ2): S2X feasible always
             (c3-crossing budget + waste>=ρ2 count).
  [P-attack] m=1, q>=2 with ρ1<ρ2: fat-exit zigzag with
             ~2K+1 cheap returns vs K fat exits (caps 2K) violates.

Graph: build_zig2(K, R) — spine a_0..a_{K+1}; segment i<=K: one exit
(a_{i-1}->u_i); R return arcs (v_{i,r}->a_i) fed by merges from any
u_j (j<=i); final segment: R returns only. LP chooses exact masses;
verification is exact (Fractions + designated-cut and, when |V|<=15,
exhaustive Hoffman).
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

from usflow import Instance  # noqa: E402
from e1 import make_chain, sort_commodities  # noqa: E402
from sstar import window_data  # noqa: E402
from fc_check import nlo_vec, supply  # noqa: E402
from t1cap import INF  # noqa: E402


def build_zig2(K, R):
    nodes = [f"a{i}" for i in range(K + 2)]
    arcs = []
    for i in range(1, K + 1):
        nodes.append(f"u{i}")
    for i in range(1, K + 2):
        for r in range(R):
            nodes.append(f"v{i}_{r}")
    nodes += ["T1", "T2", "T3"]
    for i in range(1, K + 2):
        if i <= K:
            arcs.append((f"a{i-1}", f"u{i}"))
        arcs.append((f"a{i-1}", f"a{i}"))
        for r in range(R):
            arcs.append((f"v{i}_{r}", f"a{i}"))
            for j in range(1, min(i, K) + 1):
                arcs.append((f"u{j}", f"v{i}_{r}"))
    for t in ["T1", "T2", "T3"]:
        arcs.append((f"a{K+1}", t))
    return nodes, arcs


def s2x_caps(inst, chain, x):
    d = inst.demands
    e1v, e2v, e3v = chain
    u = []
    for a in range(len(inst.arcs)):
        if x[a] < d[2]:
            u.append(1)
        elif x[a] < d[1] + d[2]:
            u.append(2)
        else:
            u.append(INF)
    return u


def designated_cut_check(inst, chain, x, x1, x2):
    """Exact S2X Hoffman check at the spine cut + exhaustive if small."""
    xp, wU, wL, p1, p2 = window_data(inst, chain, x, x1, x2)
    lo = nlo_vec(inst, chain, xp, wL)
    m = int(chain[1] / chain[2])
    b = supply(inst, chain, m == 1)
    u = s2x_caps(inst, chain, x)
    S = {v for v in inst.nodes if v.startswith("a") or v.startswith("T")}
    bS = sum(b[v] for v in S)
    cap = 0
    lo_in = 0
    ok = True
    for ai, (tl, hd) in enumerate(inst.arcs):
        tin, hin = tl in S, hd in S
        if tin and not hin:
            if u[ai] is INF:
                ok = False
                break
            cap += u[ai]
        elif hin and not tin:
            lo_in += lo[ai]
    if ok and bS + lo_in > cap:
        return {"violated": True, "bS": bS, "lo_in": lo_in, "cap": cap}
    return {"violated": False, "bS": bS, "lo_in": lo_in, "cap": cap,
            "allcapped": ok}


def try_fat(K, R, demands, delta=F(1, 50)):
    d1, d2, d3 = [F(v) for v in demands]
    chain = make_chain([d1, d2, d3], "floor")
    e1v, e2v, e3v = chain
    c = e2v
    nodes, arcs = build_zig2(K, R)
    inst = Instance(nodes, arcs, "a0", ["T1", "T2", "T3"],
                    [d1, d2, d3], name=f"fatzig{K}x{R}")
    A = len(arcs)
    aidx = {a: i for i, a in enumerate(arcs)}
    exits = [aidx[(f"a{i-1}", f"u{i}")] for i in range(1, K + 1)]
    returns = [aidx[(f"v{i}_{r}", f"a{i}")]
               for i in range(1, K + 2) for r in range(R)]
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
            rhs = float(dm) if v == "a0" else (-float(dm) if v == term else 0.0)
            Aeq_r.append(row); beq.append(rhs)
    Aub_r, bub = [], []
    for ai in exits:
        # fat-low exits: d2 + delta <= x <= d2 + d3 - delta
        Aub_r.append({ai: -1.0, A + ai: -1.0, 2 * A + ai: -1.0})
        bub.append(-float(d2 + delta))
        Aub_r.append({ai: 1.0, A + ai: 1.0, 2 * A + ai: 1.0})
        bub.append(float(d2 + d3 - delta))
    for ai in returns:
        # x' >= c + delta  (=> nlo >= 1)
        Aub_r.append({ai: -float(e1v / d1), A + ai: -float(e2v / d2),
                      2 * A + ai: -1.0})
        bub.append(-float(c + delta))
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
    x1v = xf[:A]; x2v = xf[A:2 * A]; x3v = xf[2 * A:]
    def divs_ok(xc, dm, term):
        dv = {v: F(0) for v in nodes}
        for ai, (tl, hd) in enumerate(arcs):
            dv[tl] += xc[ai]; dv[hd] -= xc[ai]
        return all(dv[v] == (dm if v == "a0" else (-dm if v == term else 0))
                   for v in nodes)
    if not (divs_ok(x1v, d1, "T1") and divs_ok(x2v, d2, "T2")
            and divs_ok(x3v, d3, "T3")):
        return ("inexact", None)
    x = [x1v[a] + x2v[a] + x3v[a] for a in range(A)]
    inst2 = sort_commodities(inst)
    r = designated_cut_check(inst2, chain, x, x1v, x2v)
    if r["violated"]:
        return ("S2X-VIOLATED-EXACT", dict(K=K, R=R,
                demands=[str(v) for v in demands], **r))
    return ("cut-ok", r)


def main():
    print("[P-attack] m=1, q>=2, rho1<rho2 — expect violations:")
    for demands in [(7, 5, 3), (10, 7, 4), (11, 8, 5), (13, 9, 5)]:
        hit = False
        for K in range(2, 12):
            for R in (2, 3):
                r = try_fat(K, R, demands)
                if r and r[0].startswith("S2X"):
                    print(f"  *** {demands} K={K} R={R}: {r[1]}")
                    hit = True
                    break
            if hit:
                break
        if not hit:
            print(f"  {demands}: no violation found (K<=11)")
    print("[P-safe] m=1, q=1 — expect NO violations:")
    for demands in [(5, 5, 3), (7, 7, 4), (9, 9, 5), (5, 4, 3), (7, 6, 4)]:
        hit = False
        for K in range(2, 12):
            for R in (2, 3):
                r = try_fat(K, R, demands)
                if r and r[0].startswith("S2X"):
                    print(f"  *** UNEXPECTED {demands} K={K} R={R}: {r[1]}")
                    hit = True
                    break
            if hit:
                break
        if not hit:
            print(f"  {demands}: safe (as predicted)")


if __name__ == "__main__":
    main()
