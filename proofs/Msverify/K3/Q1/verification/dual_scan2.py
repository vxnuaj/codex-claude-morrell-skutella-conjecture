"""dual_scan2.py — systematic dual-pattern scan (Q1.1 step 2).

Auto-generates violating words (anchors E3A/E2A, ferry groups of
E1B/E2B, exits mid/thin), extracts maximized-margin duals of the
two-ledger system at TWO parameter points, normalizes (EA -> c), and
classifies each certificate into the observed schema:

  skeleton: {EA:c, XC:c, terminal P12i:c, terminal P3i:c}
  rho2-thread: P3o@firstexit -> B3@midexits -> P3i@lastferryentry
  EB2 weight in {c, d2}
  localization: does the dual drop a prefix of the word?

Dumps per-word JSON records to results/dual-scan.jsonl for the
construction step. Evidence generation, NOT proof.
"""
import itertools
import json
import sys

import numpy as np
from fractions import Fraction as F

from dual_scan import build, wname

E3A = ('I', 3, 'A')
E2A = ('I', 2, 'A')
E1A = ('I', 1, 'A')
E1B = ('I', 1, 'B')
E2B = ('I', 2, 'B')
X2 = ('O', 'mid')
XT = ('O', 'thin')


def gen_words(max_len=10):
    """Anchored words: A-anchor, alternating exit blocks and ferry
    groups, final A-anchor; plus optional leading exit."""
    words = []
    anchors = [E3A, E2A]
    for a1 in anchors:
        for a2 in anchors:
            for ng in (1, 2, 3):
                for sizes in itertools.product((1, 2, 3), repeat=ng):
                    for exits in itertools.product((X2, XT), repeat=ng + 1):
                        w = [a1]
                        for gi in range(ng):
                            w.append(exits[gi])
                            w += [E1B] * sizes[gi]
                        w.append(exits[ng])
                        w.append(a2)
                        if len(w) <= max_len:
                            words.append(w)
    # E2B variants
    words.append([E3A, X2, E2B, E1B, X2, E3A])
    words.append([E3A, X2, E1B, E2B, X2, E3A])
    words.append([E3A, X2, E2B, E2B, X2, E3A])
    # no trailing anchor (anchor mass at start only)
    words.append([E3A, E3A, X2, E1B, E1B, X2])
    words.append([E3A, E3A, X2, E1B, X2, E1B, X2])
    return words


def admissible(w):
    st = sum(s[1] for s in w if s[0] == 'I')
    su = sum(1 if s[1] == 'thin' else 2 for s in w if s[0] == 'O')
    return st - su - 4


def classify(word, labels, duals, c, r1, r2, tol=1e-7):
    d2 = c + r2
    nz = {labels[i]: -float(m) for i, m in enumerate(duals)
          if abs(m) > 1e-9}
    ea = [v for k, v in nz.items() if k.startswith("EA")]
    if not ea:
        return {"pattern": "NO-EA", "nz": {k: round(v, 4)
                                           for k, v in nz.items()}}
    scale = c / ea[0]
    nrm = {k: v * scale for k, v in nz.items()}

    def close(v, target):
        return abs(v - target) < 1e-4 * max(1.0, abs(target))
    rec = {"ea_all_c": all(close(v, c) for k, v in nrm.items()
                           if k.startswith("EA")),
           "xc_all_c": all(close(v, c) for k, v in nrm.items()
                           if k.startswith("XC")),
           "eb2": sorted(set(round(v, 3) for k, v in nrm.items()
                             if k.startswith("EB2"))),
           "eb1_used": any(k.startswith("EB1") for k in nrm),
           "rho2_rows": sorted((k, round(v, 3)) for k, v in nrm.items()
                               if k[0] in "PB" and not close(v, c)
                               and not close(v, 0)),
           "c_prefix_rows": sorted(k for k, v in nrm.items()
                                   if k.startswith("P") and close(v, c)),
           "dropped_prefix_slots": None}
    # localization: first slot index referenced by any nonzero row
    import re
    idxs = [int(re.search(r"@(\d+)$", k).group(1)) for k in nrm]
    rec["first_active_slot"] = min(idxs) if idxs else None
    return rec


def main():
    out = open("../../results/dual-scan.jsonl", "w")
    stats = {"words": 0, "skeleton_ok": 0, "eb2_c": 0, "eb2_d2": 0,
             "eb2_mixed": 0, "localized": 0, "no_ea": 0, "lp_fail": 0,
             "feasible": 0}
    for (c, r1, r2) in [(12.0, 11.0, 6.0), (7.0, 5.0, 3.0)]:
        d2 = c + r2
        print(f"===== params c={c} rho1={r1} rho2={r2} (d2={d2}) =====")
        for w in gen_words():
            if admissible(w) < 0:
                continue
            labels, res = build(w, c, r1, r2)
            if res.status != 0:
                stats["lp_fail"] += 1
                continue
            eps = -res.fun
            stats["words"] += 1
            if eps >= -1e-9:
                stats["feasible"] += 1
                print(f"  FEASIBLE(!!) {wname(w)} eps*={eps:+.5f} "
                      f"viol={admissible(w)}")
                continue
            rec = classify(w, labels, list(res.ineqlin.marginals),
                           c, r1, r2)
            rec["word"] = wname(w)
            rec["eps"] = round(eps, 6)
            rec["viol"] = admissible(w)
            rec["params"] = [c, r1, r2]
            out.write(json.dumps(rec) + "\n")
            if rec.get("pattern") == "NO-EA":
                stats["no_ea"] += 1
                continue
            if rec["ea_all_c"] and rec["xc_all_c"]:
                stats["skeleton_ok"] += 1
            eb2 = rec["eb2"]
            if eb2 == [round(c, 3)]:
                stats["eb2_c"] += 1
            elif eb2 == [round(d2, 3)]:
                stats["eb2_d2"] += 1
            elif eb2:
                stats["eb2_mixed"] += 1
            if rec["first_active_slot"] and rec["first_active_slot"] > 0:
                stats["localized"] += 1
    out.close()
    print("\nstats:", stats)


if __name__ == "__main__":
    main()
