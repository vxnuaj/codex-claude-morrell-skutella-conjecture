"""t1dzig.py — downstream (s NOT in S) zigzag adversary.

Attacks three systems at cuts S* that EXCLUDE the source (the shape no
prior falsifier realized):

  [A] CAP-M1  (m=1: thin<=1, mid<=q+1)         — audit proof says SAFE
  [B] S2X     (m=1: thin<=1, mid&fatlow<=2)    — s-out branch OPEN
  [C] PAIR1   (CAP-M1 + cap 1 at one designated mid arc a*)
              — the rho2>c/2 corner; realizing a violation here gives
                the first forced-pairing witness.

Graph dzig(K,E): outside chain h_0=s -> h_1 -> ... -> h_{K+1};
inside spine b_1..b_K; per segment i: E entry arcs (via nodes
g_{i,e}: h_{i-1} -> g_{i,e} -> b_i), one exit arc b_i -> o_i,
connector o_i -> h_i. T2 (and optionally T1) hang inside off b_K;
T3 (and optionally T1) outside off h_{K+1}.
Cut S* = {b_1..b_K} + inside terminals.  b~(S*) = -(q*i1 + i2).

LP chooses exact commodity masses; exits constrained to the target
class; entry arcs g->b constrained x' >= c*t + delta. Exact
verification recomputes everything from the flow (Fractions) and
checks the Hoffman violation of each system at S*.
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


def build_dzig(K, E, t1_inside):
    nodes = [f"h{i}" for i in range(K + 2)]
    nodes += [f"b{i}" for i in range(1, K + 1)]
    nodes += [f"o{i}" for i in range(1, K + 1)]
    nodes += [f"g{i}_{e}" for i in range(1, K + 1) for e in range(E)]
    nodes += ["T1", "T2", "T3"]
    arcs = []
    for i in range(K + 1):
        arcs.append((f"h{i}", f"h{i+1}"))
    for i in range(1, K + 1):
        for e in range(E):
            arcs.append((f"h{i-1}", f"g{i}_{e}"))
            arcs.append((f"g{i}_{e}", f"b{i}"))
        arcs.append((f"b{i}", f"o{i}"))          # exit of S*
        arcs.append((f"o{i}", f"h{i}"))
        if i < K:
            arcs.append((f"b{i}", f"b{i+1}"))    # inside spine
    arcs.append((f"b{K}", "T2"))
    if t1_inside:
        arcs.append((f"b{K}", "T1"))
    else:
        arcs.append((f"h{K+1}", "T1"))
    arcs.append((f"h{K+1}", "T3"))
    return nodes, arcs


def check_systems(inst, chain, x, x1, x2, Sset, astar):
    """Exact Hoffman-violation check at Sset for systems A, B, C."""
    d = inst.demands
    e1v, e2v, e3v = chain
    q = int(e1v / e2v)
    xp, wU, wL, p1, p2 = window_data(inst, chain, x, x1, x2)
    lo = nlo_vec(inst, chain, xp, wL)
    b = supply(inst, chain, int(e2v / e3v) == 1)
    bS = sum(b[v] for v in Sset)
    out = {}
    for name in ("A", "B", "C"):
        cap = 0
        lo_in = 0
        ok = True
        for ai, (tl, hd) in enumerate(inst.arcs):
            tin, hin = tl in Sset, hd in Sset
            if tin and not hin:
                if x[ai] < d[2]:
                    u = 1
                elif x[ai] < d[1]:
                    u = q + 1 if name in ("A", "C") else 2
                elif name == "B" and x[ai] < d[1] + d[2]:
                    u = 2
                else:
                    ok = False
                    break
                if name == "C" and ai == astar:
                    u = min(u, 1)
                cap += u
            elif hin and not tin:
                lo_in += lo[ai]
        out[name] = {"allcapped": ok, "bS": bS, "lo_in": lo_in,
                     "cap": cap if ok else None,
                     "violated": ok and bS + lo_in > cap}
    return out


def try_dzig(K, E, demands, t1_inside, tvec, exit_lo, exit_hi,
             delta=F(1, 50)):
    d1, d2, d3 = [F(v) for v in demands]
    chain = make_chain([d1, d2, d3], "floor")
    e1v, e2v, e3v = chain
    c = e2v
    nodes, arcs = build_dzig(K, E, t1_inside)
    inst = Instance(nodes, arcs, "h0", ["T1", "T2", "T3"],
                    [d1, d2, d3], name=f"dzig{K}x{E}")
    A = len(arcs)
    aidx = {a: i for i, a in enumerate(arcs)}
    exits = [aidx[(f"b{i}", f"o{i}")] for i in range(1, K + 1)]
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
        bub.append(-float(exit_lo))
        Aub_r.append({ai: 1.0, A + ai: 1.0, 2 * A + ai: 1.0})
        bub.append(float(exit_hi - delta))
    for j, ai in enumerate(entries):
        t = tvec[j % len(tvec)]
        if t == 3:
            # deficit mode: nlo>=2 via x' + ell > 2c with ell>=0 enforced
            r1, r2 = float(e1v / d1), float(e2v / d2)
            rho1, rho2 = float(d1 - e1v), float(d2 - e2v)
            # x' + ltilde = r1*x1 + r2*x2 + x3 + (rho2/d2)x2 - rho1(1 - x1/d1)
            Aub_r.append({ai: -(r1 + rho1 / float(d1)),
                          A + ai: -(r2 + rho2 / float(d2)),
                          2 * A + ai: -1.0})
            bub.append(-(float(2 * c + delta) + rho1))
            # ltilde >= 0:  (rho2/d2)x2 + (rho1/d1)x1 >= rho1
            Aub_r.append({ai: -(rho1 / float(d1)),
                          A + ai: -(rho2 / float(d2))})
            bub.append(-rho1)
        else:
            Aub_r.append({ai: -float(e1v / d1), A + ai: -float(e2v / d2),
                          2 * A + ai: -1.0})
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
    x1v = xf[:A]; x2v = xf[A:2 * A]; x3v = xf[2 * A:]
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
    Sset = {f"b{i}" for i in range(1, K + 1)} | {"T2"}
    if t1_inside:
        Sset.add("T1")
    inst2 = sort_commodities(inst)
    r = check_systems(inst2, chain, x, x1v, x2v, Sset, exits[0])
    return ("checked", r)


def main():
    demands_list = [(5, 5, 3), (7, 7, 4), (9, 8, 5), (16, 15, 8),
                    (12, 11, 6), (9, 9, 5), (7, 5, 3), (5, 4, 3)]
    hits = []
    for demands in demands_list:
        d1, d2, d3 = [F(v) for v in demands]
        for K in (1, 2, 3, 4, 6):
            for E in (1, 2, 3):
                for t1_inside in (True, False):
                    for tvec in ([1], [2], [1, 2], [2, 1]):
                        for lo_, hi_ in [(d3, d2), (d2, d2 + d3)]:
                            r = try_dzig(K, E, demands, t1_inside, tvec,
                                         lo_, hi_)
                            if r and r[0] == "checked":
                                for name, info in r[1].items():
                                    if info["violated"]:
                                        hits.append((demands, K, E,
                                                     t1_inside,
                                                     tuple(tvec),
                                                     str(lo_), name,
                                                     info))
                                        print("VIOLATION", demands,
                                              f"K={K} E={E} "
                                              f"t1in={t1_inside} "
                                              f"t={tvec} lo={lo_} "
                                              f"sys={name}", info,
                                              flush=True)
    print(f"\ntotal violations: {len(hits)}")
    if not hits:
        print("no s-out violation found "
              "(A safe as proved; B s-out branch holds empirically; "
              "C corner not realized)")


if __name__ == "__main__":
    main()
