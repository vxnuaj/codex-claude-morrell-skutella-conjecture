"""Measure the fat/thin composition of every violated cut (204 corpus).

Per violated cut S of every P3's window system:
  thin  = out-arcs, x'-e3*1P3 < w             (bottom cell; repairable)
  fatFD = out-arcs, (x'-e3*1P3) mod e2 < w, but >= e2  (fat forced-down)
  fUP   = in-arcs, (x'-e3*1P3) mod e2 > e2 - l         (forced-up)
Question: do fat forced arcs ever appear at violated cuts, and does
deficit ever exceed #thin?  (The (alpha'-a) proof needs: never.)

Usage: python3 fatcut.py <sstar-log.jsonl> [...]
"""
import json
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance
from sstar import (flow_from_pw, window_data, node_supply, sstar_nbounds,
                   hoffman_violations)

F = Fraction


def main():
    n_cuts = 0
    fat_present = 0
    fup_present = 0
    worst = None
    hist = {}
    for fn in sys.argv[1:]:
        for line in open(fn):
            r = json.loads(line)
            if r.get("event") == "done" or r.get("sstar_feasible", True):
                continue
            inst, _ = Instance.from_json(r["inst_json"])
            chain = tuple(F(v) for v in r["chain"])
            e1v, e2v, e3v = chain
            pw = [[F(w) for w in wl] for wl in r["pw"]]
            x, x1, x2 = flow_from_pw(inst, pw)
            xp, wU, wL, _, _ = window_data(inst, chain, x, x1, x2)
            b = node_supply(inst, chain)
            nodes = list(inst.nodes)
            idx = {v: i for i, v in enumerate(nodes)}
            A = len(inst.arcs)
            for P3 in inst.paths()[2]:
                nlo, nhi = sstar_nbounds(inst, chain, xp, wU, wL, P3)
                if any(nlo[a] > nhi[a] for a in range(A)):
                    continue
                inP3 = set(P3)
                base = [xp[a] - (e3v if a in inP3 else 0) for a in range(A)]
                for nt, deficit, mask in hoffman_violations(
                        inst, nlo, nhi, b, cap_list=10 ** 6):
                    thin = fatFD = fUP = 0
                    for a, (u, v) in enumerate(inst.arcs):
                        mu, mv = 1 << idx[u], 1 << idx[v]
                        if (mask & mu) and not (mask & mv):
                            if base[a] < wU[a]:
                                thin += 1
                            elif base[a] % e2v < wU[a]:
                                fatFD += 1
                        elif (mask & mv) and not (mask & mu):
                            if base[a] > 0 and \
                                    base[a] % e2v > e2v - wL[a]:
                                fUP += 1
                    n_cuts += 1
                    fat_present += (fatFD > 0)
                    fup_present += (fUP > 0)
                    key = (deficit, thin, fatFD, fUP)
                    hist[key] = hist.get(key, 0) + 1
                    slack = thin - deficit
                    if worst is None or slack < worst:
                        worst = slack
    print(f"violated cuts: {n_cuts}")
    print(f"cuts with fat forced-down out-arcs: {fat_present}")
    print(f"cuts with forced-up in-arcs: {fup_present}")
    print(f"worst (thin - deficit) slack: {worst}")
    print("(deficit, thin, fatFD, fUP) -> count:")
    for k in sorted(hist, key=lambda k: -hist[k])[:15]:
        print(f"  {k}: {hist[k]}")


if __name__ == "__main__":
    main()
