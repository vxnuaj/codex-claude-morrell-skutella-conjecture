"""dual_verify2.py — T2 (suffix-window) certificate, rule-based exact
verification, plus the T1-or-T2 combined coverage test.

T2 rule (decoded from the trailing-shape duals, d2-normalized;
§17.2): for a word whose tail after the LAST exit e* consists of
ferries (branch-B) followed by a terminal branch-A anchor at L:
   d2  on: EA@L, every trailing-ferry EB2, P3o@e*, P3i@L
   rho2 on: B12@L (the terminal anchor's m12 box)
   c   on: P12o@e*, P12i@L
Validity (proved by column algebra): all columns cancel exactly for
ALL in-regime parameters; lambda^T b = d2*(3c + rho2 - c*(t_L+T_tr))
< 0 iff t_L + T_tr >= 4.

This script: (1) verifies T2 as an exact Farkas certificate on
trailing-shape words; (2) runs the T1-OR-T2 coverage test over the
full generated family PLUS trailing shapes at adversarial parameter
points (incl. the killing band rho2 > c/2, rho1 > rho2).
"""
from fractions import Fraction as F

from dual_scan2 import gen_words, admissible
from dual_scan import wname
from dual_verify import rows_exact, rule_weights, structure


def t2_weights(word, c, r1, r2):
    """T2' (generalized suffix-window; subsumes the original T2).
    Tail = all slots after the LAST exit (must be entries). Weights:
    d2 on every tail entry row (EA and EB2 alike), rho2 on each tail
    A-entry's B12 box, d2 on P3o@e* and P3i@L, c on P12o@e* and
    P12i@L (L = last entry). Column algebra (proved): tail anchor
    m12: -d2 + rho2 + c = 0 at ANY tail position; tail ferry m12:
    -c + c = 0; all m3 telescope; earlier slots cancel via the
    paired o/i prefix rows. Validity = RHS < 0 (checked exactly)."""
    d2 = c + r2
    exits, ferry, anchors = structure(word)
    if not exits:
        return None
    estar = max(exits)
    entries = [j for j, s in enumerate(word) if s[0] == 'I']
    if not entries:
        return None
    L = max(entries)
    if L < estar:
        return None
    tail = [j for j in range(estar + 1, len(word))]
    if any(word[j][0] != 'I' for j in tail):
        return None
    lam = {}
    for j in tail:
        if word[j][1] == 0:
            continue                  # t=0: no row, no weight
        if word[j][2] == 'A':
            lam[f"EA@{j}"] = d2
            lam[f"B12@{j}"] = r2
        else:
            lam[f"EB2@{j}"] = d2
    if not lam:
        return None
    lam[f"P3o@{estar}"] = d2
    lam[f"P3i@{L}"] = d2
    lam[f"P12o@{estar}"] = c
    lam[f"P12i@{L}"] = c
    return lam


def check_farkas(word, lam, c, r1, r2):
    rows, K = rows_exact(word, c, r1, r2)
    byl = {lb: (coeffs, rhs) for (lb, coeffs, rhs) in rows}
    cols = {}
    total = F(0)
    for lb, w in lam.items():
        if w < 0 or lb not in byl:
            return False, None
    for lb, w in lam.items():
        coeffs, rhs = byl[lb]
        for col, v in coeffs.items():
            cols[col] = cols.get(col, F(0)) + w * v
        total += w * rhs
    ok = all(v >= 0 for v in cols.values()) and total < 0
    return ok, total


def trailing_words():
    E3A = ('I', 3, 'A')
    E2A = ('I', 2, 'A')
    E1B = ('I', 1, 'B')
    E2B = ('I', 2, 'B')
    X2 = ('O', 'mid')
    XT = ('O', 'thin')
    ws = [
        [E3A, X2, E1B, X2, E1B, E3A],
        [E3A, X2, E1B, X2, E1B, E1B, E3A],
        [E3A, X2, E1B, X2, E2B, E3A],
        [E3A, X2, E1B, E1B, X2, E1B, E3A],
        [E3A, XT, E1B, XT, E1B, E3A],
        [E3A, X2, E3A, X2, E1B, E1B, E3A],
        [E3A, X2, E1B, X2, E1B, X2, E1B, E1B, E3A],
        [E2A, X2, E1B, X2, E1B, E1B, E3A],
        [E3A, X2, E1B, X2, E2A],          # tail = bare anchor t=2: T2 rhs needs >=4 -> insufficient alone
    ]
    return [w for w in ws if admissible(w) >= 0]


def main():
    # adversarial parameter set: extremal, generic, killing band
    PARAMS = [(F(12), F(11), F(11)), (F(12), F(11), F(6)),
              (F(12), F(10), F(8)), (F(12), F(11), F(9)),
              (F(6), F(5), F(4)), (F(9), F(8), F(7)),
              (F(5), F(4), F(2)), (F(7), F(5), F(3))]
    print("== (1) T2 exact verification on trailing shapes ==")
    for (c, r1, r2) in PARAMS[:6]:
        for w in trailing_words():
            lam = t2_weights(w, c, r1, r2)
            if lam is None:
                continue
            ok, tot = check_farkas(w, lam, c, r1, r2)
            exits, ferry, anchors = structure(w)
            estar = max(exits)
            L = max(j for j, s in enumerate(w) if s[0] == 'I')
            tail_T = w[L][1] + sum(w[j][1] for j in range(estar + 1, L))
            pred = tail_T >= 4
            mark = "OK" if ok == pred else "**MISMATCH**"
            if not ok:
                mark += " (T2 insufficient, tail_T=%d<4)" % tail_T
            print(f"  ({c},{r1},{r2}) {wname(w):34s} T2:"
                  f"{'PASS' if ok else 'fail'} pred:{pred} {mark}")

    print("\n== (2) T1-or-T2 coverage over gen_words + trailing ==")
    stats = {"t1": 0, "t2": 0, "both": 0, "neither": 0}
    neither = []
    for (c, r1, r2) in PARAMS:
        for w in gen_words() + trailing_words():
            if admissible(w) < 0:
                continue
            ok1, _ = check_farkas(w, rule_weights(w, c, r1, r2), c, r1, r2)
            lam2 = t2_weights(w, c, r1, r2)
            ok2 = False
            if lam2 is not None:
                ok2, _ = check_farkas(w, lam2, c, r1, r2)
            key = ("both" if ok1 and ok2 else
                   "t1" if ok1 else "t2" if ok2 else "neither")
            stats[key] += 1
            if key == "neither" and len(neither) < 10:
                neither.append((wname(w), (int(c), int(r1), int(r2))))
    print("coverage:", stats)
    for n in neither:
        print("  NEITHER:", n)


if __name__ == "__main__":
    main()
