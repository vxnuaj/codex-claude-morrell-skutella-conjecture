"""Direct decision procedure for Lemma T3 (the k=3 keystone).

Decides, per flow, the EXACT statement (not any particular
construction): do there exist an integral flow n and paths Q, R, pi
with
  (L)   c*n_a + e3*pi_a >= x'_a + l(a) - c   (pi-coupled lower windows)
  (i)   Q_a + R_a <= n_a,   n_a - R_a <= q
  (ii)  full value: n_a - R_a = q  =>  Q_a = 1
  (iii) raw thresholds: x<d2 => not both Q,R; x<d3 => not both Q,pi;
        x<d2+d3-d1 => not both R,pi; x<d2+d3 => not all three
Witnesses re-verified in exact arithmetic INCLUDING final-goodness
|y - x| <= d1 (which the proved sufficiency theorem derives from
(L)+(i)+(ii)+(iii) -- verified here independently as a check on that
theorem). MILP-infeasible => candidate refutation of Lemma T3
(escalate: exact min_max_violation for Conjecture-1 status).

Usage: python3 t3direct.py fromlog <out.jsonl> <in.jsonl> [...]
       python3 t3direct.py corpus <seed> <n_inst> <out.jsonl> [x]
"""
import json
import random
import sys
from fractions import Fraction

import numpy as np
from scipy import sparse

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance, _solve_milp_highspy, min_max_violation
from e1 import make_chain, sort_commodities, DEMANDS
from sstar import exact_flow, flow_from_pw, window_data
import gen

F = Fraction


def t3_milp(inst, chain, x, x1, x2):
    e1v, e2v, e3v = chain
    d = inst.demands
    c = e2v
    q = int(e1v / e2v)
    A = len(inst.arcs)
    xp, wU, wL, p1m, p2m = window_data(inst, chain, x, x1, x2)
    V = list(inst.nodes)
    # vars: n (A ints), Q, R, P (binaries)
    N0, Qo, Ro, Po = 0, A, 2 * A, 3 * A
    nv = 4 * A
    rows = []

    def add(cols, coefs, lb, ub):
        rows.append((cols, coefs, lb, ub))

    for v in V:
        outs = [a for a, (u, _) in enumerate(inst.arcs) if u == v]
        ins = [a for a, (_, w) in enumerate(inst.arcs) if w == v]
        bb = float((q + 1) * (v == inst.source)
                   - q * (v == inst.terminals[0])
                   - 1 * (v == inst.terminals[1]))
        # aggregate for repeated nodes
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
    for a in range(A):
        # (L): c n + e3 P >= xp + l - c
        add([N0 + a, Po + a], [float(c), float(e3v)],
            float(xp[a] + wL[a] - c), np.inf)
        # (i)
        add([Qo + a, Ro + a, N0 + a], [1.0, 1.0, -1.0], -np.inf, 0.0)
        add([N0 + a, Ro + a], [1.0, -1.0], -np.inf, float(q))
        # (ii): n - R - q + 1 <= Q
        add([N0 + a, Ro + a, Qo + a], [1.0, -1.0, -1.0],
            -np.inf, float(q - 1))
        # (iii)
        if x[a] < d[1]:
            add([Qo + a, Ro + a], [1.0, 1.0], -np.inf, 1.0)
        if x[a] < d[2]:
            add([Qo + a, Po + a], [1.0, 1.0], -np.inf, 1.0)
        if x[a] < d[1] + d[2] - d[0]:
            add([Ro + a, Po + a], [1.0, 1.0], -np.inf, 1.0)
        if x[a] < d[1] + d[2]:
            add([Qo + a, Ro + a, Po + a], [1.0, 1.0, 1.0], -np.inf, 2.0)
    data, ri, ci, lbs, ubs = [], [], [], [], []
    for r, (cols, coefs, lb, ub) in enumerate(rows):
        for cc, co in zip(cols, coefs):
            ri.append(r); ci.append(cc); data.append(co)
        lbs.append(lb); ubs.append(ub)
    Amat = sparse.csr_matrix((data, (ri, ci)), shape=(len(rows), nv))
    col_lb = np.zeros(nv)
    col_ub = np.concatenate([np.full(A, q + 1.0), np.ones(3 * A)])
    st, xv, _ = _solve_milp_highspy(np.zeros(nv), Amat, lbs, ubs,
                                    col_lb, col_ub, np.ones(nv), 60.0)
    if st not in ("optimal", "target") or xv is None:
        return ("infeasible" if st == "infeasible" else st), None
    n = [int(round(v)) for v in xv[:A]]
    Q = [int(round(v)) for v in xv[A:2 * A]]
    R = [int(round(v)) for v in xv[2 * A:3 * A]]
    P = [int(round(v)) for v in xv[3 * A:]]
    return "ok", (n, Q, R, P)


def exact_check(inst, chain, x, x1, x2, wit):
    """Exact verification of (L),(i),(ii),(iii) AND final-goodness."""
    e1v, e2v, e3v = chain
    c = e2v
    q = int(e1v / e2v)
    d = inst.demands
    A = len(inst.arcs)
    xp, wU, wL, _, _ = window_data(inst, chain, x, x1, x2)
    n, Q, R, P = wit
    for v in inst.nodes:
        for vec, val, ti in ((n, q + 1, None), (Q, 1, inst.terminals[0]),
                             (R, 1, inst.terminals[1]),
                             (P, 1, inst.terminals[2])):
            div = sum(vec[a] for a, (u, _) in enumerate(inst.arcs)
                      if u == v) - \
                sum(vec[a] for a, (_, w) in enumerate(inst.arcs) if w == v)
            if ti is None:
                want = val * (1 if v == inst.source else 0) \
                    - q * (1 if v == inst.terminals[0] else 0) \
                    - (1 if v == inst.terminals[1] else 0)
            else:
                want = (1 if v == inst.source else 0) - (1 if v == ti
                                                         else 0)
            if div != want:
                return False, f"div@{v}"
    for a in range(A):
        if c * n[a] + e3v * P[a] < xp[a] + wL[a] - c:
            return False, f"L@{a}"
        if Q[a] + R[a] > n[a] or n[a] - R[a] > q:
            return False, f"i@{a}"
        if n[a] - R[a] == q and not Q[a]:
            return False, f"ii@{a}"
        y = d[0] * Q[a] + d[1] * R[a] + d[2] * P[a]
        if abs(y - x[a]) > d[0]:
            return False, f"FINAL@{a} (sufficiency theorem violated!)"
    return True, None


def run_one(inst, chain, x, x1, x2):
    st, wit = t3_milp(inst, chain, x, x1, x2)
    if wit is None:
        return st
    ok, why = exact_check(inst, chain, x, x1, x2, wit)
    return "ok" if ok else f"exact-fail:{why}"


def fromlog_main(outfn, infns):
    out = open(outfn, "a")
    n_ = ok = bad = 0
    for fn in infns:
        for line in open(fn):
            r = json.loads(line)
            if r.get("event") == "done" or "inst_json" not in r:
                continue
            inst, _ = Instance.from_json(r["inst_json"])
            inst.demands = [F(v) for v in r["demands"]]
            chain = make_chain(list(inst.demands), "floor")
            if "pw" in r:
                pw = [[F(w) for w in wl] for wl in r["pw"]]
                x, x1, x2 = flow_from_pw(inst, pw)
            elif "x" in r:
                x = [F(v) for v in r["x"]]
                x1 = [F(v) for v in r["x1"]]
                x2 = [F(v) for v in r["x2"]]
            else:
                continue
            res = run_one(inst, chain, x, x1, x2)
            n_ += 1
            ok += res == "ok"
            bad += res == "infeasible"
            if res != "ok":
                viol = None
                try:
                    viol = min_max_violation(inst, x, max_routings=2_000_000)
                except RuntimeError:
                    pass
                out.write(json.dumps({"inst": r["inst"], "res": res,
                                      "conj_viol": str(viol)}) + "\n")
                out.flush()
                print(f"!! {r['inst']}: {res} conj_viol={viol}", flush=True)
    print(f"T3DIRECT fromlog: {n_} flows, T3-ok={ok}, "
          f"T3-infeasible={bad}, other={n_ - ok - bad}")


def corpus_main(seed, n_inst, outfn, extreme):
    if extreme:
        from alphastress import EXTREME as DLIST
    else:
        DLIST = DEMANDS
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = n_ = ok = bad = 0
    while made < n_inst:
        dp = rng.choice(DLIST)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0:
            continue
        inst = gen.random_dag_instance(rng, rng.randint(5, 9),
                                       rng.uniform(0.3, 0.75), 3,
                                       demands=dp,
                                       name=f"t3d-s{seed}-{made}")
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
            res = run_one(inst, chain, x, x1, x2)
            n_ += 1
            ok += res == "ok"
            bad += res == "infeasible"
            if res != "ok":
                out.write(json.dumps(
                    {"inst": inst.name, "res": res,
                     "pw": [[str(w) for w in wl] for wl in pw],
                     "inst_json": inst.to_json(),
                     "demands": [str(v) for v in inst.demands]}) + "\n")
                out.flush()
        if made % 25 == 0:
            print(f"[{made}] flows={n_} ok={ok} infeasible={bad}",
                  flush=True)
    print(f"T3DIRECT corpus DONE: {n_} flows, ok={ok}, infeasible={bad}")


def main():
    if sys.argv[1] == "fromlog":
        fromlog_main(sys.argv[2], sys.argv[3:])
    else:
        corpus_main(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4],
                    extreme=(len(sys.argv) > 5 and sys.argv[5] == "x"))


if __name__ == "__main__":
    main()
