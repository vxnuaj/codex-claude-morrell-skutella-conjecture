"""t1zig.py — engineered zigzag adversary for T1's simultaneous system V1.

Target shape (from the audit's boundary analysis): m>=2, q=1, a cut S
(spine side) with s and ALL terminals inside, km mid exits, km+1 return
arcs each forced to carry n0lo >= 1, defeating the caps {n<=q on mid}.

Graph zig(K): spine a_0..a_K (s=a_0); per segment i in 1..K:
  exit arc  (a_{i-1} -> u_i)            [wants x in [d3, d2)]
  return    (v_i -> a_i)                [wants x' >= c + delta]
  outside connectors u_j -> v_i for all j <= i (cross-segment routing)
  spine arc (a_{i-1} -> a_i)
Returns outnumber exits by one: segment K+1 has a return v_{K+1}->a_{K+1}
fed by connectors, no exit. Terminals hang off the last spine node.

For a violation of V1 at S = {spine} u {terminals}:
  b(S)=0, cap = K (mid exits, q=1), entering lo >= K+1  => infeasible.

Method: LP over commodity arc-flows (soundness: the return constraint
x'_a >= c*t + delta implies nlo >= t; exit constraints keep exits mid).
If LP feasible -> rationalize -> EXACT verification (Fractions):
conservation, class membership, nlo, and the Hoffman violation.
A confirmed instance REFUTES V1 (T1-strong). Exact checker is the judge.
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
from t1cap import hoffman_check, caps_for, INF  # noqa: E402


def build_zig(K):
    nodes = [f"a{i}" for i in range(K + 2)]
    arcs = []
    for i in range(1, K + 1):
        nodes += [f"u{i}", f"v{i}"]
    nodes += [f"v{K+1}", "T1", "T2", "T3"]
    for i in range(1, K + 2):
        if i <= K:
            arcs.append((f"a{i-1}", f"u{i}"))          # exit
        arcs.append((f"v{i}", f"a{i}"))                # return
        arcs.append((f"a{i-1}", f"a{i}"))              # spine
    for i in range(1, K + 2):
        for j in range(1, min(i, K) + 1):
            if j <= i:
                arcs.append((f"u{j}", f"v{i}"))        # connectors
    for t in ["T1", "T2", "T3"]:
        arcs.append((f"a{K+1}", t))
    return nodes, arcs


def try_zig(K, demands, delta=F(1, 100), verbose=False):
    d1, d2, d3 = [F(v) for v in demands]
    chain = make_chain([d1, d2, d3], "floor")
    e1v, e2v, e3v = chain
    c = e2v
    q = int(e1v / e2v)
    nodes, arcs = build_zig(K)
    inst = Instance(nodes, arcs, "a0", ["T1", "T2", "T3"],
                    [d1, d2, d3], name=f"zig{K}")
    A = len(arcs)
    aidx = {a: i for i, a in enumerate(arcs)}
    exits = [aidx[(f"a{i-1}", f"u{i}")] for i in range(1, K + 1)]
    returns = [aidx[(f"v{i}", f"a{i}")] for i in range(1, K + 2)]
    # LP variables: x1,x2,x3 per arc (3A)
    nv = 3 * A
    Aeq_r, beq = [], []
    node_i = {v: i for i, v in enumerate(nodes)}
    for ci, (dm, term) in enumerate(zip([d1, d2, d3], ["T1", "T2", "T3"])):
        for v in nodes:
            row = {}
            for ai, (tl, hd) in enumerate(arcs):
                if tl == v:
                    row[ci * A + ai] = row.get(ci * A + ai, 0) + 1.0
                if hd == v:
                    row[ci * A + ai] = row.get(ci * A + ai, 0) - 1.0
            rhs = 0.0
            if v == "a0":
                rhs = float(dm)
            elif v == term:
                rhs = -float(dm)
            Aeq_r.append(row)
            beq.append(rhs)
    Aub_r, bub = [], []
    for ai in exits:
        # d3 <= x <= d2 - delta
        Aub_r.append({ai: -1.0, A + ai: -1.0, 2 * A + ai: -1.0})
        bub.append(-float(d3))
        Aub_r.append({ai: 1.0, A + ai: 1.0, 2 * A + ai: 1.0})
        bub.append(float(d2 - delta))
    for ai in returns:
        # x' = e1*p1 + e2*p2 + x3 = (e1/d1)x1 + (e2/d2)x2 + x3 >= c + delta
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
    # rationalize and verify exactly
    xf = [F(v).limit_denominator(10 ** 7) for v in res.x]
    x1 = xf[:A]; x2 = xf[A:2 * A]; x3 = xf[2 * A:]
    # exact repair of conservation: re-solve small adjustments? First check.
    def divs(xc, dm, term):
        dv = {v: F(0) for v in nodes}
        for ai, (tl, hd) in enumerate(arcs):
            dv[tl] += xc[ai]
            dv[hd] -= xc[ai]
        ok = all(dv[v] == (dm if v == "a0" else (-dm if v == term else 0))
                 for v in nodes)
        return ok
    ok = (divs(x1, d1, "T1") and divs(x2, d2, "T2") and divs(x3, d3, "T3"))
    x = [x1[a] + x2[a] + x3[a] for a in range(A)]
    if not ok:
        return ("lp-feasible-inexact", None)
    inst2 = sort_commodities(inst)
    xp, wU, wL, p1, p2 = window_data(inst2, chain, x, x1, x2)
    lo = nlo_vec(inst2, chain, xp, wL)
    b = supply(inst2, chain, int(e2v / e3v) == 1)
    u = caps_for(inst2, chain, x,
                 "v1p" if int(e2v / e3v) == 1 else "v1")
    viols = hoffman_check(inst2, lo, u, b)
    if viols == "skip":
        # too many nodes for exhaustive: check the designated cut directly
        S = set([f"a{i}" for i in range(K + 2)] + ["T1", "T2", "T3"])
        bS = sum(b[v] for v in S)
        cap = 0
        lo_in = 0
        okcut = True
        for ai, (tl, hd) in enumerate(arcs):
            if tl in S and hd not in S:
                if u[ai] is INF:
                    okcut = False
                    break
                cap += u[ai]
            elif hd in S and tl not in S:
                lo_in += lo[ai]
        if okcut and bS + lo_in > cap:
            return ("VIOLATION-CONFIRMED-EXACT", dict(
                K=K, demands=[str(v) for v in demands], bS=bS,
                lo_in=lo_in, cap=cap))
        return ("lp-feasible-but-cut-ok", dict(bS=bS, lo_in=lo_in, cap=cap,
                                               okcut=okcut))
    if viols:
        return ("VIOLATION-CONFIRMED-EXACT", dict(
            K=K, demands=[str(v) for v in demands], cuts=viols[:3]))
    return ("lp-feasible-but-no-violation", None)


def main():
    found = []
    for demands in [(5, 5, 2), (7, 7, 3), (11, 11, 4), (9, 9, 4),
                    (13, 13, 5), (11, 11, 3)]:
        d1, d2, d3 = demands
        for K in range(3, 17):
            r = try_zig(K, demands)
            tag = r[0] if r else "lp-infeasible"
            print(f"demands={demands} K={K}: {tag}", flush=True)
            if r and r[0].startswith("VIOLATION"):
                found.append(r)
                print("  *** ", r[1])
                break
    if found:
        print(f"\n*** V1 REFUTED: {len(found)} exact zigzag violations ***")
    else:
        print("\nno zigzag violation found (V1 survives this attack)")


if __name__ == "__main__":
    main()
