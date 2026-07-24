"""t1cap.py — falsify-first for TARGET T1 (forced-full / F4 face).

Decides, in exact arithmetic where possible, the candidate statements:

  [V1]   m>=2 SIMULTANEOUS: {n >= n0lo, n<=1 on thin (x<d3),
         n<=q on mid (d3<=x<d2), div=b} feasible.
         (If true: TP closes the whole Q-R face for m>=2.)

  [V1']  m=1 SIMULTANEOUS: {nt >= ntlo, nt<=1 thin, nt<=q+1 mid,
         div=btilde} feasible.
         (Audit derivation says provable; this is its falsifier.)

  [V2]   m=1 JOINT: additionally exists a t3-unit pi <= nt with
         nt_a <= q + pi_a on every mid arc  (then n = nt - pi has
         n<=q on all x<d2 arcs: TP closes the Q-R face for m=1).
         Decided by MILP (highspy), witnesses re-checked exactly.

  [PA]   per-arc probe (the original F4 form): for each mid arc a,
         {lo, thin caps, cap q at a alone, div} feasibility; records
         any forced-full mid arc (an F4 obstruction for that route).

Positive control: caps set to 0 on mid arcs must produce violations.
Focus regimes: q=1 (both m-regimes), killing regime (m=1, rho2>c/2),
excursion-prone graphs. Evidence generation, NOT proof.
"""
import json
import random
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
from scipy import sparse  # noqa: E402

from usflow import Instance, _solve_milp_highspy  # noqa: E402
from e1 import make_chain, sort_commodities  # noqa: E402
from sstar import exact_flow, flow_from_pw, window_data  # noqa: E402
import gen  # noqa: E402
from fc_check import nlo_vec, supply, corpus_records  # noqa: E402

INF = None


def caps_for(inst, chain, x, mode):
    """Upper caps per arc. mode: 'v1' (m>=2), 'v1p' (m=1), 'ctrl'."""
    d = inst.demands
    e1v, e2v, e3v = chain
    q = int(e1v / e2v)
    u = []
    for a in range(len(inst.arcs)):
        if x[a] < d[2]:
            u.append(1)
        elif x[a] < d[1]:
            u.append({"v1": q, "v1p": q + 1, "ctrl": 0}[mode])
        else:
            u.append(INF)
    return u


def hoffman_check(inst, lo, u, b):
    """Exhaustive Hoffman: returns list of violated cuts."""
    nodes = list(inst.nodes)
    if len(nodes) > 15:
        return "skip"
    idx = {v: i for i, v in enumerate(nodes)}
    arcs = [(idx[p], idx[qq]) for (p, qq) in inst.arcs]
    bvec = [b[v] for v in nodes]
    viols = []
    for mask in range(1, 1 << len(nodes)):
        bS = sum(bvec[i] for i in range(len(nodes)) if mask >> i & 1)
        cap = 0
        blocked = False
        lo_in = 0
        for aid, (p, qq) in enumerate(arcs):
            pin, qin = mask >> p & 1, mask >> qq & 1
            if pin and not qin:
                if u[aid] is INF:
                    blocked = True
                    break
                cap += u[aid]
            elif qin and not pin:
                lo_in += lo[aid]
        if blocked:
            continue
        if bS + lo_in > cap:
            viols.append({"S": [nodes[i] for i in range(len(nodes))
                                if mask >> i & 1],
                          "bS": bS, "lo_in": lo_in, "cap": cap})
    return viols


def joint_milp_m1(inst, chain, x, ntlo, b):
    """[V2] m=1: exists (nt, pi): div(nt)=btilde, nt>=ntlo, nt<=1 thin,
    nt<=q+pi on mid, pi a t3-unit flow with pi<=nt. Returns True/False/None."""
    d = inst.demands
    e1v, e2v, e3v = chain
    q = int(e1v / e2v)
    A = len(inst.arcs)
    nodes = list(inst.nodes)
    nidx = {v: i for i, v in enumerate(nodes)}
    # variables: nt_a (0..q+2) then pi_a (0/1)
    nv = 2 * A
    col_lb = np.zeros(nv)
    col_ub = np.full(nv, float(q + 2))
    for a in range(A):
        col_lb[a] = float(ntlo[a])
        if x[a] < d[2]:
            col_ub[a] = 1.0
        col_ub[A + a] = 1.0
    rows, rlb, rub = [], [], []
    # div(nt) = btilde ; div(pi) = 1s - 1t3
    bt = dict(b)
    pi_div = {v: 0 for v in nodes}
    pi_div[inst.source] += 1
    pi_div[inst.terminals[2]] -= 1
    for v in nodes:
        r1 = {}
        r2 = {}
        for a, (tl, hd) in enumerate(inst.arcs):
            if tl == v:
                r1[a] = r1.get(a, 0) + 1
                r2[A + a] = r2.get(A + a, 0) + 1
            if hd == v:
                r1[a] = r1.get(a, 0) - 1
                r2[A + a] = r2.get(A + a, 0) - 1
        rows.append(r1); rlb.append(float(bt[v])); rub.append(float(bt[v]))
        rows.append(r2); rlb.append(float(pi_div[v])); rub.append(float(pi_div[v]))
    for a in range(A):
        # pi <= nt
        rows.append({a: 1.0, A + a: -1.0}); rlb.append(0.0); rub.append(float("inf"))
        # mid: nt - pi <= q
        if d[2] <= x[a] < d[1]:
            rows.append({a: 1.0, A + a: -1.0}); rlb.append(-float("inf")); rub.append(float(q))
    ri, ci, vv = [], [], []
    for i, r in enumerate(rows):
        for c_, val in r.items():
            ri.append(i); ci.append(c_); vv.append(float(val))
    Amat = sparse.csr_matrix((vv, (ri, ci)), shape=(len(rows), nv))
    res = _solve_milp_highspy(np.zeros(nv), Amat, np.array(rlb), np.array(rub),
                              col_lb, col_ub, integrality=np.ones(nv, dtype=int),
                              time_limit=30.0)
    if res is None:
        return None
    status, sol, _ = res
    if status == "infeasible":
        return False
    if status in ("optimal", "feasible") and sol is not None:
        return True
    return None


def run_flow(inst, chain, x, x1, x2, tag, stats, bad):
    d = inst.demands
    e1v, e2v, e3v = chain
    q = int(e1v / e2v)
    m = int(e2v / e3v)
    absorbed = (m == 1)
    xp, wU, wL, p1, p2 = window_data(inst, chain, x, x1, x2)
    lo = nlo_vec(inst, chain, xp, wL)
    b = supply(inst, chain, absorbed)
    mode = "v1p" if absorbed else "v1"
    u = caps_for(inst, chain, x, mode)
    r = hoffman_check(inst, lo, u, b)
    if r == "skip":
        stats["skip"] += 1
        return
    stats["flows"] += 1
    stats["q1" if q == 1 else "q2+"] += 1
    if r:
        bad.append({"kind": mode.upper(), "tag": tag, "q": q, "m": m,
                    "demands": [str(v) for v in d], "cuts": r[:3]})
        stats["viol_" + mode] += len(r)
    # control
    rc = hoffman_check(inst, lo, caps_for(inst, chain, x, "ctrl"), b)
    if rc != "skip" and rc:
        stats["ctrl"] += len(rc)
    # per-arc probe [PA]
    mids = [a for a in range(len(inst.arcs)) if d[2] <= x[a] < d[1]]
    for a in mids:
        u2 = [1 if x[i] < d[2] else INF for i in range(len(inst.arcs))]
        u2[a] = q  # n-version cap (for m=1 this is nt<=q at a: strong probe)
        r2 = hoffman_check(inst, lo, u2, b)
        if r2 != "skip" and r2:
            stats["pa_forced"] += 1
            bad2 = {"kind": "PA-forced", "tag": tag, "arc": a, "q": q, "m": m,
                    "x_a": str(x[a]), "d2": str(d[1]), "cuts": r2[:2]}
            # for m=1 the joint [V2] decides whether pi rescues it
            bad.append(bad2)
    # [V2] joint decision for m=1
    if absorbed:
        jr = joint_milp_m1(inst, chain, x, lo, b)
        if jr is False:
            # exact certificate: enumerate ALL s-t3 paths pi and check
            # the per-pi Hoffman system exhaustively
            exact_fail = True
            for pi in inst.paths()[2]:
                pset = set(pi)
                lo2 = [max(lo[a], 1 if a in pset else 0)
                       for a in range(len(inst.arcs))]
                u2 = []
                for a in range(len(inst.arcs)):
                    if x[a] < d[2]:
                        u2.append(1)
                    elif x[a] < d[1]:
                        u2.append(q + (1 if a in pset else 0))
                    else:
                        u2.append(INF)
                rv = hoffman_check(inst, lo2, u2, b)
                if rv != "skip" and not rv:
                    exact_fail = False
                    break
            if exact_fail:
                bad.append({"kind": "V2-INFEASIBLE", "tag": tag, "q": q,
                            "demands": [str(v) for v in d],
                            "exact": True})
                stats["v2_fail"] += 1
            else:
                stats["v2_milp_false_neg"] = stats.get(
                    "v2_milp_false_neg", 0) + 1
        elif jr is True:
            stats["v2_ok"] += 1
        else:
            stats["v2_unk"] += 1


DEMANDS = [
    # m>=2, q=1 (the analytically suspicious corner)
    (5, 5, 2), (7, 7, 3), (9, 7, 3), (11, 9, 4), (13, 11, 5), (11, 11, 5),
    # m>=2, q>=2
    (7, 5, 2), (11, 7, 3), (13, 9, 2), (17, 5, 2), (23, 11, 5), (19, 7, 3),
    # m=1, q=1 (incl. killing rho2>c/2)
    (3, 3, 2), (5, 5, 3), (7, 7, 4), (9, 9, 5), (11, 11, 6), (7, 5, 3),
    # m=1, q>=2 + killing regime
    (5, 3, 2), (45, 11, 6), (16, 15, 8), (12, 11, 6), (9, 8, 5), (21, 11, 6),
]


def main():
    rng = random.Random(20260724)
    stats = {k: 0 for k in ["flows", "skip", "viol_v1", "viol_v1p", "ctrl",
                            "pa_forced", "v2_ok", "v2_fail", "v2_unk",
                            "q1", "q2+"]}
    bad = []
    n_flows = int(sys.argv[1]) if len(sys.argv) > 1 else 3

    def run_one(inst, pw=None, tag=""):
        inst = sort_commodities(inst)
        dm = list(inst.demands)
        if dm[1] % dm[2] == 0:
            return
        chain = make_chain(dm, "floor")
        if pw is None:
            _, x, x1, x2 = exact_flow(inst, rng)
        else:
            x, x1, x2 = flow_from_pw(inst, pw)
        run_flow(inst, chain, x, x1, x2, tag, stats, bad)

    insts = []
    for dm in DEMANDS:
        dmf = tuple(F(v) for v in dm)
        for _ in range(3):
            i1 = gen.random_dag_instance(rng, rng.randint(6, 10),
                                         rng.choice([0.4, 0.6, 0.8]), 3,
                                         demands=dmf)
            if i1 is not None:
                insts.append(i1)
        insts.append(gen.layered_instance([2, 3, 3, 2], dmf))
        insts.append(gen.layered_instance([3, 4, 3], dmf))
        insts.append(gen.k33_instance(dmf))
    for inst in insts:
        for _ in range(n_flows):
            run_one(inst, tag=f"fresh:{inst.name}")

    for name in ["astress-s511.jsonl",
                 "astress-s512.jsonl",
                 "sstar-s211.jsonl",
                 "sstar-s212.jsonl"]:
        fn = LEGACY_RESULTS / name
        for rec in corpus_records(fn, limit=60):
            inst, _ = Instance.from_json(rec["inst_json"])
            pw = [[F(w) for w in pl] for pl in rec["pw"]]
            try:
                run_one(inst, pw=pw, tag=f"corpus:{rec.get('inst', '?')}")
            except Exception as exc:  # noqa: BLE001
                print("load-fail", rec.get("inst"), exc)

    try:
        from a1adv import replay_c4d_instances
        inst = replay_c4d_instances({"c4d-s1-33"})["c4d-s1-33"]
        for _ in range(40):
            run_one(inst, tag="c4d-s1-33")
    except Exception as exc:  # noqa: BLE001
        print("c4d replay failed:", exc)

    print("stats:", stats)
    with open(LEGACY_RESULTS / "t1cap-findings.jsonl", "w") as f:
        for v in bad:
            f.write(json.dumps(v) + "\n")
    sim = [v for v in bad if v["kind"] in ("V1", "V1P")]
    v2f = [v for v in bad if v["kind"] == "V2-INFEASIBLE"]
    pa = [v for v in bad if v["kind"] == "PA-forced"]
    if stats["ctrl"] == 0:
        print("CONTROL FAILED — detector unvalidated")
        sys.exit(2)
    print(f"simultaneous violations: {len(sim)}  "
          f"per-arc forced-full: {len(pa)}  V2 infeasible: {len(v2f)}")
    for v in (sim + v2f)[:8]:
        print(json.dumps(v)[:400])
    for v in pa[:4]:
        print(json.dumps(v)[:400])


if __name__ == "__main__":
    main()
