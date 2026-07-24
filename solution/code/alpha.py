"""(alpha'-a) falsifier: the repair-counting lemma behind S**.

For every S*-infeasible flow, every P3, and every violated Hoffman cut S
of the window system:

  (alpha'-a per-cut)  #{a in delta+(S) : nhi(a) = 0}  >=  deficit(S)

(nhi(a) = 0  <=>  x'_a - e3*1_P3(a) < w(a), i.e. the arc is "thin":
raising its capacity to one e2-unit is the capped repair of SL-2R.)

Also tests the GLOBAL hitting version on each flow: does there exist a
set O of repairable arcs, |O| <= 4, with |O cap delta+(S)| >= deficit(S)
for EVERY violated cut simultaneously (exhaustive over small O)?

Exact integer/Fraction arithmetic throughout (windows from sstar.py).

Usage: python3 alpha.py <out.jsonl> <sstar-log.jsonl> [...]
"""
import itertools
import json
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance
from sstar import (flow_from_pw, window_data, node_supply, sstar_nbounds,
                   hoffman_violations)

F = Fraction


def analyze_flow(inst, chain, x, x1, x2):
    xp, wU, wL, p1m, p2m = window_data(inst, chain, x, x1, x2)
    b = node_supply(inst, chain)
    nodes = list(inst.nodes)
    idx = {v: i for i, v in enumerate(nodes)}
    A = len(inst.arcs)
    out = {"per_cut_fail": [], "global_fail": [], "n_p3": 0,
           "worst_slack": None, "n_cuts": 0, "repair_w0": 0,
           "repair_tot": 0}
    for pid, P3 in enumerate(inst.paths()[2]):
        out["n_p3"] += 1
        nlo, nhi = sstar_nbounds(inst, chain, xp, wU, wL, P3)
        if any(nlo[a] > nhi[a] for a in range(A)):
            # arc-empty window: lower bound exceeds upper -- repair story
            # differs (record and skip; these P3 are not used by repair)
            continue
        cuts = hoffman_violations(inst, nlo, nhi, b, cap_list=10 ** 6)
        if not cuts:
            continue
        out["n_cuts"] += len(cuts)
        repairable_sets = []
        for nt, deficit, mask in cuts:
            rep = []
            for a, (u, v) in enumerate(inst.arcs):
                mu, mv = 1 << idx[u], 1 << idx[v]
                if (mask & mu) and not (mask & mv) and nhi[a] == 0:
                    rep.append(a)
            slack = len(rep) - deficit
            if out["worst_slack"] is None or slack < out["worst_slack"]:
                out["worst_slack"] = slack
            for a in rep:
                out["repair_tot"] += 1
                out["repair_w0"] += (wU[a] > 0)
            if slack < 0:
                out["per_cut_fail"].append(
                    {"p3": pid, "deficit": deficit,
                     "nodes": [str(v) for v in nt],
                     "repairable": rep})
            repairable_sets.append((mask, deficit, set(rep)))
        # global hitting check for this P3
        univ = sorted(set().union(*[r for _, _, r in repairable_sets]))
        found = False
        for k in range(0, 5):
            for O in itertools.combinations(univ, k):
                Os = set(O)
                if all(len(Os & r) >= dfc
                       for _, dfc, r in repairable_sets):
                    found = True
                    break
            if found:
                break
        if not found:
            out["global_fail"].append({"p3": pid})
    return out


def main():
    outfn, infns = sys.argv[2], sys.argv[2:]
    outfn = sys.argv[1]
    out = open(outfn, "a")
    n = pc_fail = gl_fail = 0
    worst = None
    rep_tot = rep_w0 = 0
    for fn in sys.argv[2:]:
        for line in open(fn):
            r = json.loads(line)
            if r.get("event") == "done" or r.get("sstar_feasible", True):
                continue
            inst, _ = Instance.from_json(r["inst_json"])
            chain = tuple(F(v) for v in r["chain"])
            pw = [[F(w) for w in wl] for wl in r["pw"]]
            x, x1, x2 = flow_from_pw(inst, pw)
            res = analyze_flow(inst, chain, x, x1, x2)
            n += 1
            pc_fail += len(res["per_cut_fail"])
            gl_fail += len(res["global_fail"])
            rep_tot += res["repair_tot"]
            rep_w0 += res["repair_w0"]
            if res["worst_slack"] is not None and \
                    (worst is None or res["worst_slack"] < worst):
                worst = res["worst_slack"]
            if res["per_cut_fail"] or res["global_fail"]:
                rec = {"inst": r["inst"], "trial": r.get("trial"),
                       "src": fn.rsplit("/", 1)[-1], **{
                           k: res[k] for k in
                           ("per_cut_fail", "global_fail")}}
                out.write(json.dumps(rec) + "\n")
                out.flush()
            if n % 40 == 0:
                print(f"[{n}] per-cut fails={pc_fail} "
                      f"global fails={gl_fail} worst slack={worst}",
                      flush=True)
    print(f"ALPHA DONE: {n} flows; per-cut (alpha'-a) failures={pc_fail}; "
          f"global hitting failures={gl_fail}; worst slack={worst}")
    print(f"repairable-arc occurrences: {rep_tot}, with w>0: {rep_w0}")


if __name__ == "__main__":
    main()
