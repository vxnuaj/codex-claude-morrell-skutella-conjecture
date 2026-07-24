"""A1 at adversarial flows (closes the k=3 program's standing caveat).

A1(x) = max over valid mixtures (C4-good members, barycenter x') of the
total weight on DAMAGED members.  A1 < 1 on an instance/flow means every
valid mixture contains an undamaged member (an H-k3 witness).

Random flows gave worst A1 = 0.826.  This script measures A1 at flows
DESIGNED to be hard, from two sources:

  mode 'cert':  the exact flows stored in the c4direct certificates --
                flows optimized to make a specific C4-good member damaged
                (1,677 of them; replays instances deterministically);
  mode 'e1':    flows constructed by the E1 adversary's cutting loop
                (the most H-k3-adversarial flows the MILP could build).

Usage:
  python3 a1adv.py cert <c4direct.jsonl> <out.jsonl>
  python3 a1adv.py e1 <seed> <n_instances> <out.jsonl>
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
from a0adv import adversarial_f
import gen

F = Fraction


def a1_lp(inst, chain, x, xp):
    """Returns (A1 value, n_damaged_members, n_c4good) or None."""
    paths = inst.paths()
    A = len(inst.arcs)
    d = [float(v) for v in inst.demands]
    e = [float(v) for v in chain]
    e1v, d1 = e[0], d[0]
    good, dmg, Ye = [], [], []
    for r in itertools.product(*paths):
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
        dmg.append(1.0 if any(abs(yd[a] - x[a]) > d1 + 1e-9
                              for a in range(A)) else 0.0)
    if not good:
        return None
    R = len(good)
    rows, lbs, ubs = [], [], []
    for a in range(A):
        rows.append((list(range(R)), [Ye[r][a] for r in range(R)]))
        lbs.append(xp[a] - 1e-6)
        ubs.append(xp[a] + 1e-6)
    rows.append((list(range(R)), [1.0] * R))
    lbs.append(1.0)
    ubs.append(1.0)
    c = -np.array(dmg)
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
        return None
    return float(np.array(dmg) @ xv), int(sum(dmg)), R


def replay_c4d_instances(names):
    """Deterministically regenerate c4d-s<seed>-<idx> instances."""
    need = {}
    for nm in names:
        seed = int(nm.split("-s")[1].split("-")[0])
        need.setdefault(seed, set()).add(nm)
    got = {}
    for seed, want in need.items():
        rng = random.Random(seed)
        made = 0
        while made < 2000 and want:
            dp = rng.choice(DEMANDS)
            ds = sorted([F(v) for v in dp], reverse=True)
            if ds[1] % ds[2] == 0:
                continue
            inst = gen.random_dag_instance(rng, rng.randint(5, 9),
                                           rng.uniform(0.3, 0.75), 3,
                                           demands=dp,
                                           name=f"c4d-s{seed}-{made}")
            if inst is None:
                continue
            try:
                inst.paths(max_paths_per_commodity=25)
            except RuntimeError:
                continue
            if inst.n_routings() > 4000:
                continue
            made += 1
            if inst.name in want:
                got[inst.name] = inst
                want.discard(inst.name)
            # replicate c4direct's RNG consumption exactly: it shuffled
            # the full routing list after generating each instance
            rng.shuffle([0] * inst.n_routings())
    return got


def main():
    mode = sys.argv[1]
    out = open(sys.argv[-1], "a")
    worst = 0.0
    hits1 = n_eval = 0
    if mode == "cert":
        recs = []
        for line in open(sys.argv[2]):
            d = json.loads(line)
            if d.get("exact") and d["exact"].get("x"):
                recs.append(d)
        names = {r["inst"] for r in recs}
        insts = replay_c4d_instances(names)
        print(f"{len(recs)} certificate flows on {len(names)} instances "
              f"({len(insts)} replayed)", flush=True)
        seen = set()
        for rec in recs:
            key = (rec["inst"], tuple(rec["exact"]["x"]))
            if key in seen or rec["inst"] not in insts:
                continue
            seen.add(key)
            inst = sort_commodities(insts[rec["inst"]])
            chain = make_chain(list(inst.demands), "floor")
            e = [float(v) for v in chain]
            d = [float(v) for v in inst.demands]
            xF = [F(v) for v in rec["exact"]["x"]]
            x = np.array([float(v) for v in xF])
            # x' must be recomputed from a commodity decomposition; the
            # certificate stores only aggregate x.  Recover a decomposition
            # by LP?  Instead: certificates came from path-flow LPs; store
            # aggregate only -> recompute xp via proportional heuristic is
            # UNSOUND.  So: skip records without decomposition and rely on
            # re-solving the c4direct LP to regenerate f.  Simpler sound
            # route: re-run the damage LP for this record's (routing, arc,
            # side) to regenerate the full f, then use it.
            from c4direct import lp_max_damage
            routing = tuple(tuple(p) for p in rec["routing"])
            r2 = lp_max_damage(inst, chain, routing, rec["arc"], rec["side"])
            if r2 is None or r2[0] <= 1e-6:
                continue
            _, fv, f_index = r2
            paths = inst.paths()
            A = len(inst.arcs)
            x = np.zeros(A)
            xp = np.zeros(A)
            for (i, pid), idx in f_index.items():
                v = max(fv[idx], 0.0)
                for a in paths[i][pid]:
                    x[a] += v
                    xp[a] += v * e[i] / d[i]
            r3 = a1_lp(inst, chain, x, xp)
            if r3 is None:
                continue
            v, ndmg, R = r3
            n_eval += 1
            worst = max(worst, v)
            if v > 1 - 1e-6 and ndmg > 0:
                hits1 += 1
                out.write(json.dumps({"inst": rec["inst"], "A1": v,
                                      "n_dmg": ndmg, "n_c4": R,
                                      "FLAG": True}) + "\n")
                out.flush()
            if n_eval % 100 == 0:
                print(f"[{n_eval}] worst A1 = {worst:.4f}, "
                      f"spanned={hits1}", flush=True)
    else:  # e1 mode
        seed, n_inst = int(sys.argv[2]), int(sys.argv[3])
        rng = random.Random(seed)
        made = 0
        while made < n_inst:
            dp = rng.choice(DEMANDS)
            ds = sorted([F(v) for v in dp], reverse=True)
            if ds[1] % ds[2] == 0:
                continue
            inst = gen.random_dag_instance(rng, rng.randint(5, 9),
                                           rng.uniform(0.3, 0.75), 3,
                                           demands=dp,
                                           name=f"a1e1-s{seed}-{made}")
            if inst is None:
                continue
            try:
                inst.paths(max_paths_per_commodity=25)
            except RuntimeError:
                continue
            if inst.n_routings() > 4000:
                continue
            inst = sort_commodities(inst)
            chain = make_chain(list(inst.demands), "floor")
            made += 1
            f = adversarial_f(inst, chain)
            if f is None:
                continue
            paths = inst.paths()
            A = len(inst.arcs)
            e = [float(v) for v in chain]
            d = [float(v) for v in inst.demands]
            x = np.zeros(A)
            xp = np.zeros(A)
            for (i, pid), v in f.items():
                for a in paths[i][pid]:
                    x[a] += v
                    xp[a] += v * e[i] / d[i]
            r3 = a1_lp(inst, chain, x, xp)
            if r3 is None:
                continue
            v, ndmg, R = r3
            n_eval += 1
            worst = max(worst, v)
            if v > 1 - 1e-6 and ndmg > 0:
                hits1 += 1
                out.write(json.dumps({"inst": inst.name, "A1": v,
                                      "FLAG": True}) + "\n")
                out.flush()
            if made % 50 == 0:
                print(f"[{made}] evaluated={n_eval} worst={worst:.4f} "
                      f"spanned={hits1}", flush=True)
    out.write(json.dumps({"event": "done", "mode": mode,
                          "evaluated": n_eval, "worst_A1": worst,
                          "fully_spanned": hits1}) + "\n")
    print(f"A1-ADV({mode}) DONE: {n_eval} flows, worst A1 = {worst:.4f}, "
          f"fully-spanned: {hits1}")


if __name__ == "__main__":
    main()
