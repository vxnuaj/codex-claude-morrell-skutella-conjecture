"""A0 at ADVERSARIAL flows (the binding version of the A0 test).

Random flows are weak falsifiers (the H1 lesson).  Here, for each
instance, the E1 adversary's cutting-plane loop is run and the LAST flow
it constructed with a still-positive MILP objective is captured -- the
most H-k3-adversarial flow the MILP could build before the routing cuts
closed it down.  The A0 mixture LP is then evaluated exactly there:
  min over mixtures lambda (C4-good members, barycenter x') of
  E_lambda[# final-damaged arcs].
A0-strong requires < 1; the random-flow sweep suggested 0.

Usage: python3 a0adv.py <seed> <n_instances> <out.jsonl>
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
from e1 import E1Adversary, make_chain, sort_commodities, DEMANDS, TOL
import gen

F = Fraction


def eval_mixture_at_f(inst, chain, f):
    """A0 LP at a given path-flow dict f. Returns dict of metrics."""
    paths = inst.paths()
    A = len(inst.arcs)
    d = [float(v) for v in inst.demands]
    e = [float(v) for v in chain]
    e1v, d1 = e[0], d[0]
    x = np.zeros(A)
    xp = np.zeros(A)
    for (i, pid), v in f.items():
        for a in paths[i][pid]:
            x[a] += v
            xp[a] += v * e[i] / d[i]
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
        return {"error": "C4 empty"}
    R = len(good)
    rows, lbs, ubs = [], [], []
    for a in range(A):
        rows.append((list(range(R)), [Ye[r][a] for r in range(R)]))
        lbs.append(xp[a] - 1e-6)
        ubs.append(xp[a] + 1e-6)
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
    st, xv, _ = _solve_milp_highspy(c, Amat, lbs, ubs, np.zeros(R),
                                    np.ones(R), np.zeros(R), 30.0)
    if st != "optimal" or xv is None:
        return {"error": f"lp_{st}", "n_c4good": R,
                "min_damage_over_members": int(min(dmg))}
    return {"n_c4good": R, "min_expected_damage": round(float(c @ xv), 6),
            "min_damage_over_members": int(min(dmg)),
            "zero_damage_member_exists": bool(min(dmg) == 0)}


def adversarial_f(inst, chain):
    """Run the E1 cutting loop, returning the last f with MILP t > TOL."""
    adv = E1Adversary(inst, chain, 1.0)
    routings = [tuple(pl[0] for pl in adv.paths)]
    last_f = None
    import time
    t0 = time.time()
    for it in range(50):
        if time.time() - t0 > 180:
            break
        sol = adv.solve(routings, time_limit=20)
        if sol["status"] != "ok":
            break
        if sol["t"] <= TOL or sol["f"] is None:
            break
        last_f = sol["f"]
        V, br, x = adv.best_response(sol["f"])
        if V is None or V > TOL:
            break              # candidate territory; E1 handles that
        if br in routings:
            break
        routings.append(br)
    return last_f


def main():
    seed, n_inst, outfn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = evald = flags = 0
    worst = 0.0
    while made < n_inst:
        dp = rng.choice(DEMANDS)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0:
            continue
        inst = gen.random_dag_instance(rng, rng.randint(5, 9),
                                       rng.uniform(0.3, 0.75), 3,
                                       demands=dp,
                                       name=f"a0adv-s{seed}-{made}")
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
        f = adversarial_f(inst, chain)
        if f is None:
            continue
        rec = eval_mixture_at_f(inst, chain, f)
        rec.update(inst=inst.name, demands=[str(v) for v in inst.demands])
        evald += 1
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
        if made % 50 == 0:
            print(f"[{made}] evaluated={evald} flags={flags} "
                  f"worst={worst:.4f}", flush=True)
    out.write(json.dumps({"event": "done", "instances": made,
                          "evaluated": evald, "flags": flags,
                          "worst": worst}) + "\n")
    print(f"A0-ADV DONE {made} instances ({evald} adversarial flows): "
          f"flags={flags}, worst min-expected-damage={worst:.4f}")


if __name__ == "__main__":
    main()
