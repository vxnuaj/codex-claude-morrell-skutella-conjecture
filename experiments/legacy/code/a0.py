"""A0 sublemma falsifier (Route A groundwork; see NOTES-K3.md).

A0-strong: for every k=3 instance (d3 not dividing d2) and flow x, the
minimum over valid mixtures lambda (convex combinations of C4-good
routings with barycenter exactly x') of the expected number of
FINAL-damaged arcs is < 1.

Why it matters: damage counts are integers, so E_lambda[#damaged] < 1
forces some member with zero damaged arcs -- i.e. an H-k3 witness INSIDE
the mixture, which is exactly what Route A must prove exists.  A0-strong
is stronger than needed (any mixture works, not just MS4's), and its LP is
exactly solvable per instance, so it is the right falsification target
before attempting the averaging proof.

Per instance and flow:
  1. enumerate routings; C4-good = { r : D_a >= -e1 and
     D_a <= max_{i in S_r(a)} e_i for all arcs } (floor chain);
  2. damage(r) = # arcs where |y^d_a - x_a| > d1 (final bound, exact);
  3. LP: min sum_r lambda_r * damage(r)  s.t.  sum lambda_r y^e_r = x'
     (arc-wise), sum lambda = 1, lambda >= 0.
     Infeasibility would contradict MS Corollary 4 (consistency check).
  4. Record optimum; flag instances with optimum >= 1; for those, also
     check whether a zero-damage C4-good member exists at all.

Float LP (HiGHS); any flagged instance gets exact re-examination before
being treated as a genuine A0 failure.

Usage: python3 a0.py <seed> <n_instances> <out.jsonl>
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
import gen

F = Fraction


def run_one(rng, inst, chain):
    paths = inst.paths()
    A = len(inst.arcs)
    d = [float(v) for v in inst.demands]
    e = [float(v) for v in chain]
    e1v = e[0]
    d1 = d[0]
    # random exact-ish x via path mixture
    fw = []
    x = np.zeros(A)
    xp = np.zeros(A)
    for i, pl in enumerate(paths):
        w = np.array([rng.random() ** 2 for _ in pl])
        w = w / w.sum() * d[i]
        fw.append(w)
        for pid, p in enumerate(pl):
            for a in p:
                x[a] += w[pid]
                xp[a] += w[pid] * e[i] / d[i]
    # enumerate routings, classify
    routings = list(itertools.product(*paths))
    good, dmg, Ye = [], [], []
    for r in routings:
        ye = np.zeros(A)
        yd = np.zeros(A)
        S = [set() for _ in range(A)]
        for i, p in enumerate(r):
            for a in p:
                ye[a] += e[i]
                yd[a] += d[i]
                S[a].add(i)
        D = ye - xp
        ok = True
        for a in range(A):
            up = max((e[i] for i in S[a]), default=0.0)
            if D[a] < -e1v - 1e-9 or D[a] > up + 1e-9:
                ok = False
                break
        if not ok:
            continue
        good.append(r)
        Ye.append(ye)
        dmg.append(int(sum(1 for a in range(A)
                           if abs(yd[a] - x[a]) > d1 + 1e-9)))
    if not good:
        return {"error": "C4 set empty (contradicts Cor 4?)"}
    # LP: min sum lambda_r dmg_r  s.t.  sum lambda_r Ye_r = xp, sum = 1
    R = len(good)
    rows, lbs, ubs = [], [], []
    for a in range(A):
        rows.append((list(range(R)), [Ye[r][a] for r in range(R)]))
        lbs.append(xp[a] - 1e-7)
        ubs.append(xp[a] + 1e-7)
    rows.append((list(range(R)), [1.0] * R))
    lbs.append(1.0)
    ubs.append(1.0)
    c = np.array([float(v) for v in dmg])
    data, ri, ci = [], [], []
    for rr, (cols, coefs) in enumerate(rows):
        for col, co in zip(cols, coefs):
            ri.append(rr)
            ci.append(col)
            data.append(co)
    Amat = sparse.csr_matrix((data, (ri, ci)), shape=(len(rows), R))
    st, xv, _ = _solve_milp_highspy(c, Amat, lbs, ubs,
                                    np.zeros(R), np.ones(R),
                                    np.zeros(R), 30.0)
    if st != "optimal" or xv is None:
        return {"error": f"lp_{st}"}
    opt = float(c @ xv)
    return {"n_routings": len(routings), "n_c4good": R,
            "min_expected_damage": round(opt, 6),
            "zero_damage_member_exists": bool(min(dmg) == 0),
            "min_damage_over_members": int(min(dmg))}


def main():
    seed, n_inst, outfn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = flags = 0
    worst = 0.0
    while made < n_inst:
        dp = rng.choice(DEMANDS)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0:
            continue
        inst = gen.random_dag_instance(rng, rng.randint(5, 9),
                                       rng.uniform(0.3, 0.75), 3,
                                       demands=dp,
                                       name=f"a0-s{seed}-{made}")
        if inst is None:
            continue
        try:
            inst.paths(max_paths_per_commodity=25)
        except RuntimeError:
            continue
        if inst.n_routings() > 6000:
            continue
        inst = sort_commodities(inst)
        chain = make_chain(list(inst.demands), "floor")
        made += 1
        for trial in range(3):
            rec = run_one(rng, inst, chain)
            rec.update(inst=inst.name, trial=trial,
                       demands=[str(v) for v in inst.demands])
            v = rec.get("min_expected_damage")
            if v is not None:
                worst = max(worst, v)
                if v >= 1.0 - 1e-6:
                    flags += 1
                    rec["FLAG_A0"] = True
            if rec.get("error") or rec.get("FLAG_A0") or \
                    not rec.get("zero_damage_member_exists", True):
                out.write(json.dumps(rec) + "\n")
                out.flush()
        if made % 100 == 0:
            print(f"[{made}] A0 flags={flags} worst-E[dmg]={worst:.4f}",
                  flush=True)
    out.write(json.dumps({"event": "done", "instances": made,
                          "flags": flags, "worst": worst}) + "\n")
    print(f"A0 DONE {made} instances x3 flows: flags={flags}, "
          f"worst min-expected-damage={worst:.4f}")


if __name__ == "__main__":
    main()
