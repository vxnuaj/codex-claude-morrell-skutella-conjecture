"""SL-2 falsifier (the structured S** sub-lemma).

SL-2: for every k=3 open-regime instance and flow there exist
  g  (e2-integral flow for demands (e1@t1, e2@t2)),
  P3 (s-t3 path), P2 (peel: g >= e2 on P2), P1 (support path of
      h = g - e2*1_P2, with forced full-value arcs on P1)
such that, writing sigma_a = g_a + e3*1_P3(a) - x'_a:
  (i)   sigma_a >= l(a) - e2 on EVERY arc (all lower windows hard);
  (ii)  arcs with sigma_a > e2 - w(a) (upper-violators, flag o_a) are
        never in P1 cap P2;
  (iii) the routing (P1, P2, P3) is final-good: |y - x| <= d1 arcwise.

SL-2 => S** => H-k3 => Conjecture 1 for k = 3.  This is the
falsify-before-prove gate: a single flow where the MILP is infeasible
(and exact escalation confirms) kills SL-2 and sends us to the weaker
S** forms (lower-violators covered by P2 / h-level slack).

Witnesses are re-verified in exact Fraction arithmetic (constraints AND
final-goodness); MILP-infeasible flows are recorded as candidate
refutations for escalation.

Modes:
  python3 sl2.py fromlog <out.jsonl> <in.jsonl> [...]   (S*-infeasible recs)
  python3 sl2.py corpus <seed> <n_instances> <out.jsonl>
  python3 sl2.py control
  python3 sl2.py tally <files...>
"""
import json
import math
import random
import sys
from fractions import Fraction

import numpy as np
from scipy import sparse

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance, _solve_milp_highspy
from e1 import make_chain, sort_commodities, DEMANDS
from sstar import (exact_flow, flow_from_pw, window_data, node_supply,
                   sstar_nbounds, hoffman_violations)
import gen

F = Fraction


def build_sl2_milp(inst, chain, x, x1, x2, budget_frac=1.0, capped_o=False,
                   forbid_p3o=False):
    """Returns (feasible?, witness dict or None, status) via MILP with
    objective min sum(o).  budget_frac scales the final-good budget
    (for the planted control)."""
    e1v, e2v, e3v = chain
    d = inst.demands
    q = int(e1v / e2v)
    A = len(inst.arcs)
    xp, wU, wL, p1m, p2m = window_data(inst, chain, x, x1, x2)
    V = list(inst.nodes)
    nv = 5 * A          # n, p1, p2, p3, o
    N0, P1o, P2o, P3o, Oo = 0, A, 2 * A, 3 * A, 4 * A
    rows = []           # (cols, coefs, lb, ub)

    def add(cols, coefs, lb, ub):
        rows.append((cols, coefs, lb, ub))

    # conservation: n in e2-units with supply b; paths unit
    b_n = node_supply(inst, chain)
    for v in V:
        outs = [a for a, (u, _) in enumerate(inst.arcs) if u == v]
        ins = [a for a, (_, w) in enumerate(inst.arcs) if w == v]
        cols = [N0 + a for a in outs] + [N0 + a for a in ins]
        coefs = [1.0] * len(outs) + [-1.0] * len(ins)
        bb = float(b_n.get(v, 0))
        add(cols, coefs, bb, bb)
        for i, off in enumerate((P1o, P2o, P3o)):
            bb = (1.0 if v == inst.source else 0.0) - \
                 (1.0 if v == inst.terminals[i] else 0.0)
            add([off + a for a in outs] + [off + a for a in ins],
                [1.0] * len(outs) + [-1.0] * len(ins), bb, bb)
    M = float(e2v * (q + 2) + e3v)
    bud = float(d[0]) * budget_frac
    for a in range(A):
        # p2 <= n
        add([P2o + a, N0 + a], [1.0, -1.0], -np.inf, 0.0)
        # p1 <= h = n - p2
        add([P1o + a, N0 + a, P2o + a], [1.0, -1.0, 1.0], -np.inf, 0.0)
        # forced: n - p2 - (q-1) <= p1
        add([N0 + a, P2o + a, P1o + a], [1.0, -1.0, -1.0],
            -np.inf, float(q - 1))
        # lower window hard: e2 n + e3 p3 >= xp + l - e2
        add([N0 + a, P3o + a], [float(e2v), float(e3v)],
            float(xp[a] + wL[a] - e2v), np.inf)
        # upper window soft: e2 n + e3 p3 - M o <= xp + e2 - w
        add([N0 + a, P3o + a, Oo + a], [float(e2v), float(e3v), -M],
            -np.inf, float(xp[a] + e2v - wU[a]))
        # avoidance: p1 + p2 + o <= 2
        add([P1o + a, P2o + a, Oo + a], [1.0, 1.0, 1.0], -np.inf, 2.0)
        # SL-2R capacity form: o = 1 => n <= 1 (pairing then impossible)
        if capped_o:
            add([N0 + a, Oo + a], [1.0, float(q)], -np.inf, float(q + 1))
        # SL-2R'' : additionally forbid P3 pairing with P1/P2 on O-arcs,
        # making every O-arc's sharing pattern a singleton or empty
        # (unconditionally safe)
        if forbid_p3o:
            add([P1o + a, P3o + a, Oo + a], [1.0, 1.0, 1.0], -np.inf, 2.0)
            add([P2o + a, P3o + a, Oo + a], [1.0, 1.0, 1.0], -np.inf, 2.0)
        # final-good: |d1 p1 + d2 p2 + d3 p3 - x| <= bud
        add([P1o + a, P2o + a, P3o + a],
            [float(d[0]), float(d[1]), float(d[2])],
            float(x[a]) - bud, float(x[a]) + bud)
    data, ri, ci = [], [], []
    lbs, ubs = [], []
    for r, (cols, coefs, lb, ub) in enumerate(rows):
        for c, co in zip(cols, coefs):
            ri.append(r); ci.append(c); data.append(co)
        lbs.append(lb); ubs.append(ub)
    Amat = sparse.csr_matrix((data, (ri, ci)), shape=(len(rows), nv))
    col_lb = np.zeros(nv)
    col_ub = np.concatenate([np.full(A, q + 1.0), np.ones(4 * A)])
    cost = np.concatenate([np.zeros(4 * A), np.ones(A)])  # min sum o
    st, xv, _ = _solve_milp_highspy(cost, Amat, lbs, ubs, col_lb, col_ub,
                                    np.ones(nv), 60.0)
    if st not in ("optimal", "target") or xv is None:
        return (st == "infeasible", None, st)
    n = [int(round(v)) for v in xv[:A]]
    p1 = [int(round(v)) for v in xv[A:2 * A]]
    p2 = [int(round(v)) for v in xv[2 * A:3 * A]]
    p3 = [int(round(v)) for v in xv[3 * A:4 * A]]
    o = [int(round(v)) for v in xv[4 * A:]]
    return (False, {"n": n, "p1": p1, "p2": p2, "p3": p3, "o": o}, st)


def exact_verify_witness(inst, chain, x, x1, x2, wit):
    """Exact Fraction re-check of every SL-2 clause.  Returns (ok, why,
    stats)."""
    e1v, e2v, e3v = chain
    d = inst.demands
    q = int(e1v / e2v)
    A = len(inst.arcs)
    xp, wU, wL, _, _ = window_data(inst, chain, x, x1, x2)
    n, p1, p2, p3, o = (wit[k] for k in ("n", "p1", "p2", "p3", "o"))
    # conservation checks
    b_n = node_supply(inst, chain)
    for v in inst.nodes:
        div_n = sum(n[a] for a, (u, _) in enumerate(inst.arcs) if u == v) \
            - sum(n[a] for a, (_, w) in enumerate(inst.arcs) if w == v)
        if div_n != b_n.get(v, 0):
            return False, f"n-conservation@{v}", None
        for i, pv in enumerate((p1, p2, p3)):
            div_p = sum(pv[a] for a, (u, _) in enumerate(inst.arcs)
                        if u == v) \
                - sum(pv[a] for a, (_, w) in enumerate(inst.arcs) if w == v)
            want = (1 if v == inst.source else 0) - \
                (1 if v == inst.terminals[i] else 0)
            if div_p != want:
                return False, f"p{i+1}-conservation@{v}", None
    stats = {"n_o": sum(o), "o_arcs": [], "sigma_gt_e2": 0,
             "lower_slack_min": None}
    for a in range(A):
        if p2[a] > n[a]:
            return False, f"p2>g@{a}", None
        h = n[a] - p2[a]
        if p1[a] > h:
            return False, f"p1-off-supp@{a}", None
        if h == q and not p1[a]:
            return False, f"forced@{a}", None
        sigma = e2v * n[a] + e3v * p3[a] - xp[a]
        if sigma < wL[a] - e2v:
            return False, f"lower-window@{a}", None
        ls = sigma - (wL[a] - e2v)
        if stats["lower_slack_min"] is None or ls < stats["lower_slack_min"]:
            stats["lower_slack_min"] = ls
        upper_ok = sigma <= e2v - wU[a]
        if not upper_ok:
            if not o[a]:
                # o under-declared by float boundary; treat as o=1
                o = list(o)
                o[a] = 1
                stats["n_o"] = sum(o)
            if p1[a] and p2[a]:
                return False, f"pairing-on-O@{a}", None
            stats["o_arcs"].append(
                {"a": a, "h": h, "sigma": str(sigma), "w": str(wU[a]),
                 "S": [i + 1 for i, pv in enumerate((p1, p2, p3))
                       if pv[a]],
                 "margin": str(sigma - (e2v - wU[a]))})
            if sigma > e2v:
                stats["sigma_gt_e2"] += 1
        y = d[0] * p1[a] + d[1] * p2[a] + d[2] * p3[a]
        if abs(y - x[a]) > d[0]:
            return False, f"final-bound@{a}", None
    stats["lower_slack_min"] = str(stats["lower_slack_min"])
    return True, None, stats


def cut_relation(inst, chain, x, x1, x2, wit):
    """Where do the o-arcs sit relative to the violated Hoffman cuts of
    the witness's own P3 window system?"""
    xp, wU, wL, _, _ = window_data(inst, chain, x, x1, x2)
    A = len(inst.arcs)
    P3 = tuple(a for a in range(A) if wit["p3"][a])
    nlo, nhi = sstar_nbounds(inst, chain, xp, wU, wL, P3)
    if any(nlo[a] > nhi[a] for a in range(A)):
        return {"p3_window_state": "empty-arc"}
    b = node_supply(inst, chain)
    cuts = hoffman_violations(inst, nlo, nhi, b)
    if not cuts:
        return {"p3_window_state": "feasible", "n_cuts": 0,
                "o_on_cut": None}
    nodes = list(inst.nodes)
    idx = {v: i for i, v in enumerate(nodes)}
    o_arcs = [a for a in range(A) if wit["o"][a]]
    rel = []
    for nt, deficit, mask in cuts[:8]:
        out_o, in_o = [], []
        for a in o_arcs:
            u, v = inst.arcs[a]
            mu, mv = 1 << idx[u], 1 << idx[v]
            if (mask & mu) and not (mask & mv):
                out_o.append(a)
            elif (mask & mv) and not (mask & mu):
                in_o.append(a)
        rel.append({"deficit": deficit, "o_out": out_o, "o_in": in_o})
    return {"p3_window_state": "infeasible", "n_cuts": len(cuts),
            "cut_rel": rel}


def run_one(inst, chain, x, x1, x2, rec, capped_o=False, forbid_p3o=False):
    infeas, wit, st = build_sl2_milp(inst, chain, x, x1, x2,
                                     capped_o=capped_o,
                                     forbid_p3o=forbid_p3o)
    rec["milp_status"] = st
    if wit is None:
        rec["sl2"] = "REFUTATION-CANDIDATE" if infeas else "solver-limit"
        return rec
    ok, why, stats = exact_verify_witness(inst, chain, x, x1, x2, wit)
    if not ok:
        rec["sl2"] = "witness-exact-fail"
        rec["why"] = why
        return rec
    if capped_o:
        # exact check of the capacity form: every exact violator has n <= 1
        for oa in stats["o_arcs"]:
            n_at = oa["h"] + (1 if 2 in oa["S"] else 0)
            if n_at > 1:
                rec["sl2"] = "witness-exact-fail"
                rec["why"] = f"capped-o-violated@{oa['a']}"
                return rec
    if forbid_p3o:
        for oa in stats["o_arcs"]:
            if 3 in oa["S"] and (1 in oa["S"] or 2 in oa["S"]):
                rec["sl2"] = "witness-exact-fail"
                rec["why"] = f"p3-pairing-on-O@{oa['a']}"
                return rec
    rec["sl2"] = "ok"
    rec["stats"] = stats
    rec["cuts"] = cut_relation(inst, chain, x, x1, x2, wit)
    return rec


def fromlog_main(outfn, infns, capped_o=False, forbid_p3o=False):
    out = open(outfn, "a")
    n = n_ok = n_ref = 0
    for fn in infns:
        for line in open(fn):
            r = json.loads(line)
            if r.get("event") == "done" or r.get("sstar_feasible", True):
                continue
            inst, _ = Instance.from_json(r["inst_json"])
            inst.demands = [F(v) for v in r["demands"]]
            chain = tuple(F(v) for v in r["chain"])
            pw = [[F(w) for w in wl] for wl in r["pw"]]
            x, x1, x2 = flow_from_pw(inst, pw)
            rec = {"inst": r["inst"], "trial": r.get("trial"),
                   "src": fn.rsplit("/", 1)[-1]}
            rec = run_one(inst, chain, x, x1, x2, rec, capped_o=capped_o,
                          forbid_p3o=forbid_p3o)
            n += 1
            n_ok += rec["sl2"] == "ok"
            n_ref += rec["sl2"] == "REFUTATION-CANDIDATE"
            out.write(json.dumps(rec) + "\n")
            out.flush()
            if n % 20 == 0:
                print(f"[{n}] ok={n_ok} refutation-candidates={n_ref}",
                      flush=True)
    print(f"SL2 fromlog DONE: {n} S*-infeasible flows, ok={n_ok}, "
          f"refutation-candidates={n_ref}, other={n - n_ok - n_ref}")


def corpus_main(seed, n_inst, outfn, capped_o=False, q1_only=False,
                demand_list=None):
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = n = n_ok = n_ref = 0
    while made < n_inst:
        dp = rng.choice(demand_list or DEMANDS)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0:
            continue
        if q1_only:
            ch = make_chain(ds, "floor")
            if int(ch[0] / ch[1]) != 1:
                continue
        inst = gen.random_dag_instance(rng, rng.randint(5, 9),
                                       rng.uniform(0.3, 0.75), 3,
                                       demands=dp,
                                       name=f"sl2-s{seed}-{made}")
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
        for trial in range(3):
            pw, x, x1, x2 = exact_flow(inst, rng)
            rec = {"inst": inst.name, "trial": trial,
                   "demands": [str(v) for v in inst.demands],
                   "chain": [str(v) for v in chain],
                   "pw": [[str(w) for w in wl] for wl in pw],
                   "inst_json": inst.to_json()}
            rec = run_one(inst, chain, x, x1, x2, rec, capped_o=capped_o)
            n += 1
            n_ok += rec["sl2"] == "ok"
            n_ref += rec["sl2"] == "REFUTATION-CANDIDATE"
            if rec["sl2"] != "ok":
                out.write(json.dumps(rec) + "\n")
                out.flush()
        if made % 25 == 0:
            print(f"[{made}] flows={n} ok={n_ok} ref-cand={n_ref}",
                  flush=True)
    out.write(json.dumps({"event": "done", "instances": made, "flows": n,
                          "ok": n_ok, "ref": n_ref}) + "\n")
    print(f"SL2 corpus DONE: {n} flows, ok={n_ok}, "
          f"refutation-candidates={n_ref}, other={n - n_ok - n_ref}")


def control_main():
    """Planted control: with the final budget shrunk to 0.55*d1 the MILP
    must go infeasible on a decent fraction of flows (detector works)."""
    rng = random.Random(7)
    made = n = n_infeas = 0
    while made < 10:
        dp = rng.choice(DEMANDS)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0:
            continue
        inst = gen.random_dag_instance(rng, rng.randint(5, 8),
                                       rng.uniform(0.35, 0.7), 3,
                                       demands=dp, name=f"sl2ctl-{made}")
        if inst is None:
            continue
        try:
            inst.paths(max_paths_per_commodity=20)
        except RuntimeError:
            continue
        if inst.n_routings() > 3000 or len(set(inst.terminals)) < 3:
            continue
        inst = sort_commodities(inst)
        chain = make_chain(list(inst.demands), "floor")
        made += 1
        for _ in range(2):
            pw, x, x1, x2 = exact_flow(inst, rng)
            infeas, wit, st = build_sl2_milp(inst, chain, x, x1, x2,
                                             budget_frac=0.15)
            n += 1
            n_infeas += infeas
    print(f"control (budget 0.15*d1): infeasible detected {n_infeas}/{n} "
          f"(expect a decent fraction > 0)")
    print("CONTROL PASS" if n_infeas > 0 else "CONTROL FAIL")


def tally_main(files):
    import statistics
    n = n_ok = n_ref = 0
    n_o_list = []
    sigma_gt = 0
    o_S = {}
    feas_p3 = 0
    o_on_cut = o_off_cut = 0
    deficits = []
    for fn in files:
        for line in open(fn):
            r = json.loads(line)
            if r.get("event") == "done" or "sl2" not in r:
                continue
            n += 1
            if r["sl2"] == "REFUTATION-CANDIDATE":
                n_ref += 1
                print(f"  !! SL-2 refutation candidate: {r['inst']} "
                      f"trial {r.get('trial')}")
                continue
            if r["sl2"] != "ok":
                print(f"  ?? {r['sl2']} on {r['inst']} ({r.get('why')})")
                continue
            n_ok += 1
            s = r["stats"]
            n_o_list.append(s["n_o"])
            sigma_gt += s["sigma_gt_e2"]
            for oa in s["o_arcs"]:
                key = tuple(oa["S"])
                o_S[key] = o_S.get(key, 0) + 1
            c = r.get("cuts", {})
            if c.get("p3_window_state") == "feasible":
                feas_p3 += 1
            for cr in c.get("cut_rel", []):
                deficits.append(cr["deficit"])
                o_on_cut += len(cr["o_out"]) + len(cr["o_in"])
    print(f"flows: {n}, SL-2 ok: {n_ok}, refutation-candidates: {n_ref}")
    if n_o_list:
        print(f"|O| (upper-violators in min-o witness): "
              f"mean {statistics.mean(n_o_list):.2f}, "
              f"max {max(n_o_list)}, zero on {n_o_list.count(0)}")
    print(f"witness sigma > e2 on O: {sigma_gt} arcs total")
    print(f"sharing pattern S(a) on O-arcs: {o_S}")
    print(f"witness-P3 window system feasible anyway: {feas_p3}")
    if deficits:
        print(f"cut deficits at witness P3: mean "
              f"{statistics.mean(deficits):.2f} max {max(deficits)}; "
              f"o-arcs incident to violated cuts: {o_on_cut}")


def main():
    mode = sys.argv[1]
    if mode == "fromlog":
        fromlog_main(sys.argv[2], sys.argv[3:])
    elif mode == "fromlogR":
        fromlog_main(sys.argv[2], sys.argv[3:], capped_o=True)
    elif mode == "fromlogRR":
        fromlog_main(sys.argv[2], sys.argv[3:], capped_o=True,
                     forbid_p3o=True)
    elif mode == "corpus":
        corpus_main(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif mode == "corpusR":
        corpus_main(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4],
                    capped_o=True, q1_only=("q1" in sys.argv))
    elif mode == "corpusX":
        from alphastress import EXTREME
        corpus_main(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4],
                    demand_list=EXTREME)
    elif mode == "control":
        control_main()
    elif mode == "tally":
        tally_main(sys.argv[2:])
    else:
        raise SystemExit(f"unknown mode {mode}")


if __name__ == "__main__":
    main()
