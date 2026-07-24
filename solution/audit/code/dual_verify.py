"""dual_verify.py — Q1.1 step 3: RULE-BASED certificate verification.

Assigns the {c, d2, rho2} dual weights by the decoded RULE (no LP),
then checks exact dual infeasibility of the two-ledger system in
Fraction arithmetic (Farkas for {Ax <= b, x >= 0}):  lambda >= 0,
lambda^T A >= 0 columnwise, lambda^T b < 0  ==> the primal system
(at eps = 0) is infeasible.

RULE (full-word form; word = anchor / exits / ferry groups / anchor):
  skeleton: c on every EA row, every XC row, and the last anchor's
            P12i and P3i rows;
  envelope: d2 on every EB2 row if the thread is on, else c;
  thread (on iff not all flanking exits are thin):
            rho2 on P3o@(first exit), on B3@(each interior exit),
            and on P3i@(last B-entry of the last ferry group).

Round-8 review: for an active thread this particular full-word rule is
column-valid only with C1/C2 and the additional C3 condition that no exit
lies strictly between the first exit and first ferry.  This verifier always
checks the actual columns, so its historical PASS counts remain sound.

Exact-arithmetic; reports per-word PASS/FAIL and, on FAIL, the
uncancelled columns. Evidence toward the general construction —
each PASS is an exact infeasibility certificate for that word.
"""
import itertools
import sys
from fractions import Fraction as F

from dual_scan2 import gen_words, admissible
from dual_scan import wname


def rows_exact(word, c, r1, r2):
    """Rebuild the two-ledger system exactly (eps = 0).
    Returns list of (label, coeffs dict col->F, rhs F) as <= rows."""
    d1, d2 = c + r1, c + r2
    D12 = d1 + d2
    K = len(word)
    rows = []
    for j, s in enumerate(word):
        i12, i3 = 2 * j, 2 * j + 1
        rows.append((f"B12@{j}", {i12: F(1)}, D12))
        rows.append((f"B3@{j}", {i3: F(1)}, c))
        if s[0] == 'I':
            t, br = s[1], s[2]
            if t == 0:
                pass          # t=0 slot: no entry row (D16.1)
            elif br == 'A':
                rows.append((f"EA@{j}", {i12: F(-1), i3: F(-1)},
                             -(t * c + r1)))
            else:
                rows.append((f"EB2@{j}", {i12: -c / d2, i3: F(-1)},
                             -(t * c)))
                rows.append((f"EB1@{j}", {i12: -c / d1, i3: F(-1)},
                             -(t * c) + c - c * d2 / d1))
        else:
            Be = c if s[1] == 'thin' else 2 * c + r2
            rows.append((f"XC@{j}", {i12: F(1), i3: F(1)}, Be))
    for (gi, sup, gname) in ((0, D12, "12"), (1, c, "3")):
        for j in range(K):
            if word[j][0] == 'I':
                coeffs = {}
                for jj in range(j + 1):
                    if word[jj][0] == 'I':
                        coeffs[2 * jj + gi] = coeffs.get(2 * jj + gi,
                                                         F(0)) + 1
                for jj in range(j):
                    if word[jj][0] == 'O':
                        coeffs[2 * jj + gi] = coeffs.get(2 * jj + gi,
                                                         F(0)) - 1
                rows.append((f"P{gname}i@{j}", coeffs, sup))
            else:
                coeffs = {}
                for jj in range(j + 1):
                    if word[jj][0] == 'O':
                        coeffs[2 * jj + gi] = coeffs.get(2 * jj + gi,
                                                         F(0)) + 1
                for jj in range(j):
                    if word[jj][0] == 'I':
                        coeffs[2 * jj + gi] = coeffs.get(2 * jj + gi,
                                                         F(0)) - 1
                rows.append((f"P{gname}o@{j}", coeffs, F(0)))
    return rows, K


def structure(word):
    exits = [j for j, s in enumerate(word) if s[0] == 'O']
    ferry = [j for j, s in enumerate(word)
             if s[0] == 'I' and s[1] > 0 and s[2] == 'B']
    anchors = [j for j, s in enumerate(word)
               if s[0] == 'I' and s[1] > 0 and s[2] == 'A']
    return exits, ferry, anchors


def rule_weights(word, c, r1, r2):
    """The decoded rule. Returns dict label -> weight (Fraction)."""
    d2 = c + r2
    rho2 = r2
    exits, ferry, anchors = structure(word)
    lam = {}
    thread_on = not all(word[j][1] == 'thin' for j in exits)
    for j, s in enumerate(word):
        if s[0] == 'I':
            if s[1] == 0:
                pass          # t=0 slot: no entry row, no weight
            elif s[2] == 'A':
                lam[f"EA@{j}"] = c
            else:
                lam[f"EB2@{j}"] = d2 if thread_on else c
        else:
            lam[f"XC@{j}"] = c
    last = max(j for j, s in enumerate(word) if s[0] == 'I')
    lam[f"P12i@{last}"] = c
    lam[f"P3i@{last}"] = c
    if thread_on and ferry:
        first_exit = exits[0]
        lam[f"P3o@{first_exit}"] = lam.get(f"P3o@{first_exit}", F(0)) + rho2
        # interior exits: strictly between first and last ferry entry
        for j in exits:
            if ferry[0] < j < ferry[-1]:
                lam[f"B3@{j}"] = lam.get(f"B3@{j}", F(0)) + rho2
        lam[f"P3i@{ferry[-1]}"] = lam.get(f"P3i@{ferry[-1]}", F(0)) + rho2
    return lam


def verify(word, c, r1, r2, report=False):
    rows, K = rows_exact(word, c, r1, r2)
    lam = rule_weights(word, c, r1, r2)
    byl = {}
    for (lb, coeffs, rhs) in rows:
        byl[lb] = (coeffs, rhs)
    cols = {}
    total = F(0)
    for lb, w in lam.items():
        if w < 0:
            return False, f"negative weight {lb}"
        if lb not in byl:
            return False, f"rule names missing row {lb}"
        coeffs, rhs = byl[lb]
        for col, v in coeffs.items():
            cols[col] = cols.get(col, F(0)) + w * v
        total += w * rhs
    # Farkas for {A x <= b, x >= 0} infeasible:
    # lambda >= 0, lambda^T A >= 0 columnwise, lambda^T b < 0.
    bad = {col: v for col, v in cols.items() if v < 0}
    ok = (not bad) and total < 0
    if report and not ok:
        exits, ferry, anchors = structure(word)
        print(f"  FAIL {wname(word)}: "
              + (f"uncancelled cols {sorted(bad.items())[:6]} "
                 if bad else "")
              + (f"total={total} (need <0)" if not bad else ""))
    return ok, total


def main():
    stats = {"pass": 0, "fail": 0, "skip": 0}
    fails = []
    for (c, r1, r2) in [(F(12), F(11), F(6)), (F(7), F(5), F(3)),
                        (F(12), F(11), F(11)), (F(5), F(4), F(2))]:
        for w in gen_words():
            if admissible(w) < 0:
                stats["skip"] += 1
                continue
            ok, info = verify(w, c, r1, r2)
            if ok:
                stats["pass"] += 1
            else:
                stats["fail"] += 1
                if len(fails) < 12:
                    fails.append((wname(w), (c, r1, r2), info))
    print("rule-based exact certificate:", stats)
    for f in fails:
        print("  FAIL:", f)


if __name__ == "__main__":
    main()
