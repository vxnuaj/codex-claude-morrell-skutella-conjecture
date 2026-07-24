"""(gamma2) constructive falsifier: the proof-shaped pipeline for SL-2.

Pipeline per (flow, P3):
  1. nlo from hard lower windows (always feasible: Lemma L1).
  2. n := min-total-overflow flow  (LP over TU system: min sum f,
     f >= n - nhi, n >= nlo, div(n) = b  -- integral vertex).
  3. SPLIT step: for each overflow arc with n = q+1, try cap n <= q
     (re-solve).  Infeasible => forced full-bridge => SAFE (Lemma L2);
     else adopt the split.  Iterate until stable.
  4. O := {a : n_a > nhi_a}.  Enumerate peels (P2 in supp(g) at e2,
     P1 in supp(h) with forced full-value arcs) that avoid pairing on
     O; check final-goodness EXACTLY (Fraction) for the first
     avoidance-respecting pair; fall back to any final-good pair.

Success grades (per flow, best over P3 choices):
  A: avoidance-respecting peel pair found and exactly final-good
     (the proof-shaped outcome);
  B: some peel pair is exactly final-good but every one pairs on O
     (safety came from slack, not avoidance -- gap for the proof);
  F: no final-good peel pair below this construction (pipeline fails;
     candidate refutation of gamma2).

Usage: python3 t6pipe.py corpus <seed> <n_inst> <out.jsonl> [x|std]
       python3 t6pipe.py fromlog <out.jsonl> <in.jsonl> [...]
"""
import itertools
import json
import random
import sys
from fractions import Fraction

import numpy as np
from scipy import sparse

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance, _solve_milp_highspy
from e1 import make_chain, sort_commodities, DEMANDS
from sstar import (exact_flow, flow_from_pw, window_data, node_supply,
                   sstar_nbounds)
from t5rule import all_paths_in_support
import gen

F = Fraction


def min_overflow_flow(inst, nlo, nhi, b, caps=None, time_limit=15.0,
                      zpen=None):
    """Integral min-cost-overflow flow via LP on the TU system.
    caps: optional dict arc -> hard upper cap.  zpen: optional per-arc
    overflow cost (default 1.0; use >1 to lexicographically avoid
    overflow on dangerous arcs).  Returns list n or None."""
    A = len(inst.arcs)
    V = list(inst.nodes)
    nv = 2 * A                       # n, f
    rows, lbs, ubs = [], [], []
    data, ri, ci = [], [], []

    def add(cols, coefs, lb, ub):
        r = len(rows)
        rows.append(None)
        for cc, co in zip(cols, coefs):
            ri.append(r); ci.append(cc); data.append(co)
        lbs.append(lb); ubs.append(ub)

    for v in V:
        outs = [a for a, (u, _) in enumerate(inst.arcs) if u == v]
        ins = [a for a, (_, w) in enumerate(inst.arcs) if w == v]
        bb = float(b.get(v, 0))
        add(outs + ins, [1.0] * len(outs) + [-1.0] * len(ins), bb, bb)
    for a in range(A):
        # f_a >= n_a - nhi_a
        add([A + a, a], [1.0, -1.0], float(-nhi[a]), np.inf)
    Amat = sparse.csr_matrix((data, (ri, ci)), shape=(len(lbs), nv))
    col_lb = np.array([float(v) for v in nlo] + [0.0] * A)
    col_ub = np.full(nv, np.inf)
    if caps:
        for a, cval in caps.items():
            col_ub[a] = float(cval)
            if col_lb[a] > col_ub[a]:
                return None
    fcost = np.ones(A) if zpen is None else np.array(zpen, dtype=float)
    cost = np.concatenate([np.zeros(A), fcost])
    st, xv, _ = _solve_milp_highspy(cost, Amat, lbs, ubs, col_lb, col_ub,
                                    np.zeros(nv), time_limit)
    if st not in ("optimal", "target") or xv is None:
        return None
    return [int(round(v)) for v in xv[:A]]


def graph_arcs_relevant(inst):
    return len(inst.arcs)


def run_pipe(inst, chain, x, x1, x2, P3):
    """Returns (grade, info) for one P3."""
    e1v, e2v, e3v = chain
    q = int(e1v / e2v)
    d = inst.demands
    A = len(inst.arcs)
    xp, wU, wL, p1m, p2m = window_data(inst, chain, x, x1, x2)
    nlo, nhi = sstar_nbounds(inst, chain, xp, wU, wL, P3)
    nhi = [max(v, 0) for v in nhi]
    b = node_supply(inst, chain)
    inP3 = set(P3)
    # lexicographic Z-penalty: overflow on P3-thin arcs (x < d3) costs 4x
    zpen = [4.0 if (a in inP3 and x[a] < d[2]) else 1.0 for a in range(A)]
    n = min_overflow_flow(inst, nlo, nhi, b, zpen=zpen)
    if n is None:
        return ("F", "no-lower-feasible-flow (contradicts L1)")
    # split step
    caps = {}
    bridges = set()
    for it in range(2 * A):
        over_full = [a for a in range(A)
                     if n[a] > nhi[a] and n[a] >= q + 1
                     and a not in bridges and a not in caps]
        if not over_full:
            break
        a = over_full[0]
        n2 = min_overflow_flow(inst, nlo, nhi, b, caps={**caps, a: q},
                               zpen=zpen)
        if n2 is None:
            bridges.add(a)      # forced full-bridge: safe by Lemma L2
        else:
            caps[a] = q
            n = n2
    O = [a for a in range(A) if n[a] > nhi[a]]
    Z1 = [a for a in O if a in inP3 and x[a] < d[2]]
    Z2 = [a for a in Z1 if x[a] < d[1] + d[2] - d[0]]
    g = [e2v * v for v in n]
    inP3 = set(P3)
    # peel enumeration
    t1, t2, _ = inst.terminals
    P2s = all_paths_in_support(inst, [float(v) for v in g], t2,
                               float(e2v), cap=400)
    best = None
    for P2 in P2s:
        h = list(g)
        okh = True
        for a in P2:
            h[a] -= e2v
            if h[a] < 0:
                okh = False
        if not okh:
            continue
        P1s = all_paths_in_support(inst, [float(v) for v in h], t1,
                                   1e-9, cap=400)
        for P1 in P1s:
            if not all((h[a] != e1v) or (a in P1) for a in range(A)):
                continue
            # exact final-good
            y = [F(0)] * A
            for i, p in enumerate((P1, P2, P3)):
                for a in p:
                    y[a] += d[i]
            if not all(abs(y[a] - x[a]) <= d[0] for a in range(A)):
                continue
            paired = [a for a in O if a in P1 and a in set(P2)]
            if not paired:
                zclean = (not any(a in P1 for a in Z1)) and \
                    (not any(a in set(P2) for a in Z2))
                return ("A", {"O": O, "bridges": sorted(bridges),
                              "splits": sorted(caps),
                              "nZ1_active": sum(1 for a in Z1 if n[a] >= 1),
                              "zclean": zclean})
            best = ("B", {"O": O, "paired": paired,
                          "bridges": sorted(bridges)})
    if best:
        return best
    return ("F", {"O": O, "why": "no-final-good-peel-pair",
                  "bridges": sorted(bridges), "n": n})


def run_flow(inst, chain, x, x1, x2, x3supp_only=True):
    """Best grade over P3 candidates."""
    A = len(inst.arcs)
    x3 = [x[a] - x1[a] - x2[a] for a in range(A)]
    paths3 = inst.paths()[2]
    order = sorted(range(len(paths3)),
                   key=lambda i: -min((x3[a] for a in paths3[i]),
                                      default=0))
    best = ("F", "no-P3")
    for pid in order[:12]:
        grade, info = run_pipe(inst, chain, x, x1, x2, paths3[pid])
        if grade == "A":
            return ("A", info, pid)
        if grade == "B" and best[0] != "B":
            best = ("B", info)
        elif best[0] == "F" and isinstance(best[1], str):
            best = (grade, info) if grade != "A" else best
    return (best[0], best[1], None)


def corpus_main(seed, n_inst, outfn, extreme):
    if extreme:
        from alphastress import EXTREME as DLIST
    else:
        DLIST = DEMANDS
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = n = nA = nB = nF = zact = zdirty = 0
    while made < n_inst:
        dp = rng.choice(DLIST)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0:
            continue
        inst = gen.random_dag_instance(rng, rng.randint(5, 9),
                                       rng.uniform(0.3, 0.75), 3,
                                       demands=dp,
                                       name=f"t6-s{seed}-{made}")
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
            grade, info, pid = run_flow(inst, chain, x, x1, x2)
            n += 1
            nA += grade == "A"
            nB += grade == "B"
            nF += grade == "F"
            if grade == "A" and isinstance(info, dict):
                zact += info.get("nZ1_active", 0) > 0
                zdirty += not info.get("zclean", True)
            if grade != "A":
                out.write(json.dumps(
                    {"inst": inst.name, "trial": trial, "grade": grade,
                     "demands": [str(v) for v in inst.demands],
                     "info": str(info)[:400],
                     "pw": [[str(w) for w in wl] for wl in pw],
                     "inst_json": inst.to_json()}) + "\n")
                out.flush()
        if made % 20 == 0:
            print(f"[{made}] flows={n} A={nA} B={nB} F={nF}", flush=True)
    out.write(json.dumps({"event": "done", "flows": n, "A": nA,
                          "B": nB, "F": nF, "zact": zact,
                          "zdirty": zdirty}) + "\n")
    print(f"T6PIPE DONE {made} inst / {n} flows: A={nA} B={nB} F={nF} "
          f"Z1-active-flows={zact} pair-not-zclean={zdirty}")


def fromlog_main(outfn, infns):
    out = open(outfn, "a")
    n = nA = nB = nF = zact = zdirty = 0
    for fn in infns:
        for line in open(fn):
            r = json.loads(line)
            if r.get("event") == "done" or "inst_json" not in r:
                continue
            if r.get("sstar_feasible", False):
                continue
            inst, _ = Instance.from_json(r["inst_json"])
            inst.demands = [F(v) for v in r["demands"]]
            chain = make_chain(list(inst.demands), "floor")
            if "pw" in r:
                pw = [[F(w) for w in wl] for wl in r["pw"]]
                x, x1, x2 = flow_from_pw(inst, pw)
            else:
                x = [F(v) for v in r["x"]]
                x1 = [F(v) for v in r["x1"]]
                x2 = [F(v) for v in r["x2"]]
            grade, info, pid = run_flow(inst, chain, x, x1, x2)
            n += 1
            nA += grade == "A"
            nB += grade == "B"
            nF += grade == "F"
            if grade == "A" and isinstance(info, dict):
                zact += info.get("nZ1_active", 0) > 0
                zdirty += not info.get("zclean", True)
            tag = f"{r['inst']} trial{r.get('trial')}: {grade}"
            if grade != "A":
                tag += f" info={str(info)[:200]}"
                out.write(json.dumps({"inst": r["inst"],
                                      "grade": grade,
                                      "info": str(info)[:400]}) + "\n")
                out.flush()
            print(tag, flush=True)
    print(f"T6PIPE fromlog DONE: {n} flows, A={nA} B={nB} F={nF} "
          f"Z1-active-flows={zact} pair-not-zclean={zdirty}")


def main():
    if sys.argv[1] == "corpus":
        corpus_main(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4],
                    extreme=(len(sys.argv) > 5 and sys.argv[5] == "x"))
    elif sys.argv[1] == "fromlog":
        fromlog_main(sys.argv[2], sys.argv[3:])
    else:
        raise SystemExit("unknown mode")


if __name__ == "__main__":
    main()
