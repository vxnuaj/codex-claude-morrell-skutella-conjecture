"""Enumeration-free adversary for LARGE graphs (closes the blind spot).

The original Adversary enumerates all routings, capping instance size.
Here both sides are compact:

  * Routing-feasibility oracle (MIP, no path enumeration): binaries z^i_a
    with per-commodity unit-flow conservation; y_a = sum_i d_i z^i_a;
    feasible iff some routing satisfies |y_a - x_a| <= d_max + margin.
    UNSAT for a valid fractional x means x defeats EVERY routing ->
    counterexample to Conjecture 1.

  * Adversary x-step (pure LP, no binaries): given a working set R' of
    routings, maximize t s.t. every routing in R' violates by >= t
    (for a FIXED routing the violation is max over arcs of linear
    functions of x; we model it with per-routing violation-choice by
    iterating: for tractability we simply require, for each r in R', that
    a chosen (arc, side) violates -- the choice is re-optimized each
    round by picking the best (arc, side) for the current x).

  The loop: solve x-LP -> oracle: if some routing satisfies, add it to R'
  and repeat; if oracle says UNSAT (with margin), we have a candidate
  counterexample (then re-verified at tighter tolerances).

Usage: python3 bigadv.py <seed> <n_instances> <out.jsonl> [--long]
"""
import json
import random
import sys

import numpy as np
from scipy import sparse

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance, _solve_milp_highspy
from descend_long import long_layered
import gen


def routing_feasible(inst, x, margin=0.0, time_limit=60.0):
    """MIP: exists routing with y_a <= x_a + dmax + margin and
    y_a >= x_a - dmax - margin?  Returns (status, routing_loads_or_None).
    status in {'sat','unsat','unknown'}."""
    A = len(inst.arcs)
    V = list(inst.nodes)
    k = inst.k
    d = [float(dd) for dd in inst.demands]
    dmax = float(inst.dmax)
    n = k * A

    def zi(i, a):
        return i * A + a

    rows, lbs, ubs = [], [], []
    # per-commodity unit flow conservation
    for i in range(k):
        bal = {v: 0.0 for v in V}
        bal[inst.source] -= 1.0
        bal[inst.terminals[i]] += 1.0
        for v in V:
            cols, coefs = [], []
            for a, (u, w) in enumerate(inst.arcs):
                if w == v:
                    cols.append(zi(i, a))
                    coefs.append(1.0)
                if u == v:
                    cols.append(zi(i, a))
                    coefs.append(-1.0)
            if cols:
                rows.append((cols, coefs))
                lbs.append(bal[v])
                ubs.append(bal[v])
    # load bounds per arc
    for a in range(A):
        cols = [zi(i, a) for i in range(k)]
        coefs = [d[i] for i in range(k)]
        rows.append((cols, coefs))
        lbs.append(max(0.0, x[a] - dmax - margin))
        ubs.append(x[a] + dmax + margin)
    c = np.zeros(n)
    data, ri, ci = [], [], []
    for r, (cols, coefs) in enumerate(rows):
        for col, co in zip(cols, coefs):
            ri.append(r)
            ci.append(col)
            data.append(co)
    Amat = sparse.csr_matrix((data, (ri, ci)), shape=(len(rows), n))
    lb = np.zeros(n)
    ub = np.ones(n)
    integrality = np.ones(n)
    st, xv, _db = _solve_milp_highspy(c, Amat, lbs, ubs, lb, ub,
                                      integrality, time_limit)
    if st in ("optimal", "target") and xv is not None:
        y = [sum(d[i] * round(xv[zi(i, a)]) for i in range(k))
             for a in range(A)]
        z = [[int(round(xv[zi(i, a)])) for a in range(A)] for i in range(k)]
        return "sat", (y, z)
    if st == "infeasible":
        return "unsat", None
    return "unknown", None


def x_lp(inst, cuts):
    """MILP: maximize t s.t. x is a flow and EVERY load vector y in cuts
    violates somewhere: for each y, exists (arc, side) with
    side*(y_a - x_a) - dmax >= t  (disjunction via binaries).
    Sound upper bound for the cutting-plane loop.  Returns (t, x) or None."""
    A = len(inst.arcs)
    V = list(inst.nodes)
    dmax = float(inst.dmax)
    n = A + 1
    rows, lbs, ubs = [], [], []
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
    D = float(inst.total_demand)
    zcols_all = []
    nz = 0
    opt_list = []
    for y in cuts:
        opts = []
        for a in range(A):
            if y[a] > dmax + 1e-12:
                opts.append((a, +1))
            if D - y[a] > dmax + 1e-12:   # cap on x_a is D
                opts.append((a, -1))
        if not opts:
            return (0.0, None)  # this routing can never violate: holds
        opt_list.append(opts)
        zcols_all.append(list(range(n + nz, n + nz + len(opts))))
        nz += len(opts)
    ntot = n + nz
    for y, opts, zcs in zip(cuts, opt_list, zcols_all):
        for (a, side), zc in zip(opts, zcs):
            # value = side*(y_a - x_a) - dmax >= t - M(1-z)
            # => t + M z + side*x_a <= M - dmax + side*y_a
            M = 2 * D + 2 * dmax + 2
            rows.append(([A, zc, a], [1.0, M, float(side)]))
            lbs.append(-np.inf)
            ubs.append(M - dmax + side * y[a])
        rows.append((zcs, [1.0] * len(zcs)))
        lbs.append(1.0)
        ubs.append(1.0)
    c = np.zeros(ntot)
    c[A] = -1.0
    data, ri, ci = [], [], []
    for r, (cols, coefs) in enumerate(rows):
        for col, co in zip(cols, coefs):
            ri.append(r)
            ci.append(col)
            data.append(co)
    Amat = sparse.csr_matrix((data, (ri, ci)), shape=(len(rows), ntot))
    lb = np.concatenate([np.zeros(A), [-1e6], np.zeros(nz)])
    ub = np.concatenate([np.full(A, D), [1e6], np.ones(nz)])
    integrality = np.concatenate([np.zeros(A + 1), np.ones(nz)])
    st, xv, db = _solve_milp_highspy(c, Amat, lbs, ubs, lb, ub,
                                     integrality, 60.0,
                                     objective_bound=-1e-7)
    if st in ("bound", "infeasible"):
        # This MILP is ALWAYS feasible (any flow x, any option choice, and
        # t at its lower bound satisfy every constraint), so an
        # 'infeasible' report can only mean the objective cutoff
        # (objective_bound=-1e-7) pruned the whole tree: no solution has
        # -t < -1e-7, i.e. t* <= 1e-7.  Both statuses certify 'holds'.
        return (0.0, None)
    if st == "timeout" and db is not None and -db <= 1e-7:
        return (0.0, None)
    if st not in ("optimal", "target") or xv is None:
        return None
    return xv[A], xv[:A]


def big_adversary(inst, max_iters=200, verbose=False, wall_budget=300.0):
    """Cutting-plane adversary without path enumeration.
    Returns dict: status 'holds' | 'candidate' | 'inconclusive'."""
    A = len(inst.arcs)
    dmax = float(inst.dmax)
    cuts = []
    # seed: oracle on the all-zero... use x = fractional spread: first
    # solve with no cuts (t unbounded-ish) -> need at least one cut; get
    # one routing from oracle at x = uniform-ish flow.
    t_lp, x = None, None
    # initial x: LP with no cuts maximizing nothing -> just a flow
    r0 = x_lp(inst, [])
    if r0 is None:
        return {"status": "inconclusive", "why": "lp0"}
    _, x = r0
    import time as _t
    t0 = _t.time()
    for it in range(max_iters):
        if _t.time() - t0 > wall_budget:
            return {"status": "inconclusive", "why": "wall", "iters": it}
        st, sat = routing_feasible(inst, list(x), time_limit=45)
        if st == "unknown":
            return {"status": "inconclusive", "why": "oracle", "iters": it}
        if st == "unsat":
            return {"status": "candidate", "x": list(x), "iters": it}
        y, z = sat
        cuts.append(y)
        r = x_lp(inst, cuts)
        if r is None:
            return {"status": "inconclusive", "why": "lp", "iters": it}
        t_lp, x = r
        if x is None:
            return {"status": "holds", "t": t_lp, "iters": it,
                    "n_cuts": len(cuts)}
        if verbose:
            print(f"  it {it}: t_lp={t_lp:.4f} cuts={len(cuts)}")
        if t_lp <= 1e-7:
            return {"status": "holds", "t": t_lp, "iters": it,
                    "n_cuts": len(cuts)}
    return {"status": "inconclusive", "why": "iters"}


def main():
    seed, n_inst, outfn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    use_long = "--long" in sys.argv
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = 0
    counts = {}
    while made < n_inst:
        if use_long:
            inst = long_layered(rng, f"big-s{seed}-{made}")
        else:
            k = rng.choice([3, 4, 5])
            dp = tuple(rng.randint(1, 9) for _ in range(k))
            inst = gen.random_dag_instance(rng, rng.randint(10, 16),
                                           rng.uniform(0.25, 0.5), k,
                                           demands=dp,
                                           name=f"big-s{seed}-{made}")
        if inst is None:
            continue
        made += 1
        res = big_adversary(inst)
        counts[res["status"]] = counts.get(res["status"], 0) + 1
        rec = {"inst": inst.name, "n": len(inst.nodes),
               "arcs": len(inst.arcs), "k": inst.k,
               "demands": [str(dd) for dd in inst.demands],
               "status": res["status"], "iters": res.get("iters"),
               "t": res.get("t"), "why": res.get("why")}
        if res["status"] == "candidate":
            # tighten: re-check with negative margin (robustness) --
            # if still unsat at margin -1e-4 the violation is real-sized
            st2, _ = routing_feasible(inst, res["x"], margin=1e-4,
                                      time_limit=120)
            rec["recheck_wider"] = st2
            rec["inst_json"] = inst.to_json(
                [round(v, 9) for v in res["x"]])
            print(f"*** CANDIDATE counterexample {inst.name} "
                  f"(wider-margin recheck: {st2})", flush=True)
        out.write(json.dumps(rec) + "\n")
        out.flush()
        if made % 10 == 0:
            print(f"[{made}] {counts}", flush=True)
    out.write(json.dumps({"event": "done", "counts": counts}) + "\n")
    print("DONE", counts)


if __name__ == "__main__":
    main()
