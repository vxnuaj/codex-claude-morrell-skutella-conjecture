"""save_negv1.py — persist SELF-CONTAINED NEG-V1 certificates.

Each record contains everything an independent verifier needs, with no
reference to this repo's code: the DAG (nodes/arcs), source, terminals,
demands, the exact rational commodity flows x1,x2,x3 per arc, the
violated vertex set S, and the claimed system parameters. Written to
the legacy-results file `t1zig-cert-full.jsonl` (replaces the
metadata-only file).
"""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
LEGACY_CODE = REPO_ROOT / "experiments" / "legacy" / "code"
LEGACY_RESULTS = REPO_ROOT / "experiments" / "legacy" / "results"
VERIFICATION_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(LEGACY_CODE))
sys.path.insert(0, str(VERIFICATION_DIR))

import numpy as np  # noqa: E402
from scipy import optimize, sparse  # noqa: E402

from usflow import Instance  # noqa: E402
from e1 import make_chain, sort_commodities  # noqa: E402
from sstar import window_data  # noqa: E402
from fc_check import nlo_vec, supply  # noqa: E402
from t1cap import caps_for, INF  # noqa: E402
import t1zig  # noqa: E402


def full_cert(K, demands, delta=F(1, 100)):
    d1, d2, d3 = [F(v) for v in demands]
    chain = make_chain([d1, d2, d3], "floor")
    e1v, e2v, e3v = chain
    c = e2v
    nodes, arcs = t1zig.build_zig(K)
    inst = Instance(nodes, arcs, "a0", ["T1", "T2", "T3"],
                    [d1, d2, d3], name=f"zig{K}")
    A = len(arcs)
    aidx = {a: i for i, a in enumerate(arcs)}
    exits = [aidx[(f"a{i-1}", f"u{i}")] for i in range(1, K + 1)]
    returns = [aidx[(f"v{i}", f"a{i}")] for i in range(1, K + 2)]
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
        Aub_r.append({ai: -1.0, A + ai: -1.0, 2 * A + ai: -1.0})
        bub.append(-float(d3))
        Aub_r.append({ai: 1.0, A + ai: 1.0, 2 * A + ai: 1.0})
        bub.append(float(d2 - delta))
    for ai in returns:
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
    assert res.success, (K, demands)
    xf = [F(v).limit_denominator(10 ** 7) for v in res.x]
    x1 = xf[:A]; x2 = xf[A:2 * A]; x3 = xf[2 * A:]
    def divs_ok(xc, dm, term):
        dv = {v: F(0) for v in nodes}
        for ai, (tl, hd) in enumerate(arcs):
            dv[tl] += xc[ai]; dv[hd] -= xc[ai]
        return all(dv[v] == (dm if v == "a0" else (-dm if v == term else 0))
                   for v in nodes)
    assert divs_ok(x1, d1, "T1") and divs_ok(x2, d2, "T2") \
        and divs_ok(x3, d3, "T3"), "inexact rationalization"
    x = [x1[a] + x2[a] + x3[a] for a in range(A)]
    # re-verify the violation with project code as a sanity check
    inst2 = sort_commodities(inst)
    xp, wU, wL, p1, p2 = window_data(inst2, chain, x, x1, x2)
    lo = nlo_vec(inst2, chain, xp, wL)
    b = supply(inst2, chain, int(e2v / e3v) == 1)
    u = caps_for(inst2, chain, x, "v1")
    S = [v for v in nodes if v.startswith("a")] + ["T1", "T2", "T3"]
    Sset = set(S)
    bS = sum(b[v] for v in Sset)
    cap = 0; lo_in = 0; allcapped = True
    for ai, (tl, hd) in enumerate(inst2.arcs):
        tin, hin = tl in Sset, hd in Sset
        if tin and not hin:
            if u[ai] is INF:
                allcapped = False
            else:
                cap += u[ai]
        elif hin and not tin:
            lo_in += lo[ai]
    assert allcapped and bS + lo_in > cap, "violation did not reproduce"
    return {
        "statement": ("The system {n integer, n >= ceil(max(0, x'+l-c)/c), "
                      "n <= 1 on arcs with x < d3, n <= q on arcs with "
                      "d3 <= x < d2, div(n) = (q+1)@s -q@t1 -1@t2} is "
                      "INFEASIBLE for this instance+flow; witness cut S."),
        "definitions": ("e3=d3; c=e2=floor(d2/d3)*d3; e1=floor(d1/c)*c; "
                        "q=e1/c; rho1=d1-e1; rho2=d2-c; p_i=x_i/d_i; "
                        "x'=e1*p1+e2*p2+x3; "
                        "l=max(0, rho2*p2 - rho1*(1-p1)); "
                        "div = out minus in; violation: b(S) + "
                        "sum_{arcs entering S} n_lo > sum_{arcs leaving S} cap."),
        "demands": [str(v) for v in demands], "K": K,
        "nodes": list(inst2.nodes),
        "arcs": [[tl, hd] for (tl, hd) in inst2.arcs],
        "source": inst2.source, "terminals": list(inst2.terminals),
        "x1": [str(v) for v in x1], "x2": [str(v) for v in x2],
        "x3": [str(v) for v in x3],
        "witness_S": S, "bS": bS, "lo_in": lo_in, "cap": cap,
    }


def main():
    with open(LEGACY_RESULTS / "t1zig-cert-full.jsonl", "w") as f:
        for demands, K in [((5, 5, 2), 11), ((7, 7, 3), 15),
                           ((11, 11, 4), 8), ((13, 13, 5), 9)]:
            rec = full_cert(K, demands)
            f.write(json.dumps(rec) + "\n")
            print(f"saved: {demands} K={K} "
                  f"(bS={rec['bS']} lo_in={rec['lo_in']} cap={rec['cap']})")


if __name__ == "__main__":
    main()
