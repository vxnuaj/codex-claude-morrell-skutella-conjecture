"""dichotomy_gate.py — falsify-first gate for MANUSCRIPT §17 coverage.

Exhaustive enumeration over ALL words up to MAXLEN from the alphabet
{E1A,E2A,E3A,E1B,E2B,Xt,X2} (t3-B impossible — §14 structural lemma;
t=0 entries excluded: they carry no dual weight and only relax the
primal, so a certificate for the word without them is NOT generally
valid with them — they DO enter prefix rows; therefore include an
explicit E0 ferry-slot letter as well to be safe).

For each violating word (Sum t >= Sum u + 4), check the exact
T0/T1/T2/T3/T4/T5, master-span, and windowed assignments.  Report every
word covered by none, with its LP status (infeasible -> new template
needed; feasible -> LEMMA OM COUNTEREXAMPLE CANDIDATE, escalate!).

Round-8 review note: the pre-review length-7 code omitted the master-span
template even though MANUSCRIPT §17.4 counted it in the final arsenal.  That
run left four exact-template gaps.  master_weights_all repairs the omission.
"""
import itertools
import sys
from fractions import Fraction as F

from dual_scan import build, wname
from dual_verify import rows_exact, rule_weights, structure
from dual_verify2 import t2_weights, check_farkas


def t3_weights(word, c, r1, r2):
    """T3 (pure-B, conservation-augmented): lambda=1 on every EB2,
    mu3=1, mu12=c/d2. Only for words with entries only, all branch-B,
    t>=1. Handled as a special-cased Farkas check with equalities in
    check_farkas_eq below; here return a marker dict."""
    if any(s[0] == 'O' for s in word):
        return None
    if any(s[0] == 'I' and (s[1] == 0 or s[2] != 'B') for s in word):
        return None
    return {"__T3__": True}


def t4_weights(word, c, r1, r2, primed):
    """T4 / T4' (prefix-window): window P = slots before the first
    exit (whole word if no exit); L* = last entry in P.
    T4:  c on EA in P, d2 on EB2 in P, c on P12i@L*, d2 on P3i@L*.
    T4': d2 on EA in P and rho2 on each A-entry's B12 box; rest same.
    Columns cancel unconditionally (hand-proved); validity = RHS<0,
    checked by check_farkas."""
    d2 = c + r2
    exits = [j for j, s in enumerate(word) if s[0] == 'O']
    end = exits[0] if exits else len(word)
    P = [j for j in range(end) if word[j][0] == 'I' and word[j][1] > 0]
    if not P:
        return None
    Lstar = max(P)
    lam = {}
    for j in P:
        if word[j][2] == 'A':
            lam[f"EA@{j}"] = d2 if primed else c
            if primed:
                lam[f"B12@{j}"] = r2
        else:
            lam[f"EB2@{j}"] = d2
    lam[f"P12i@{Lstar}"] = c
    lam[f"P3i@{Lstar}"] = d2
    return lam


def t5_weights_all(word, c, r1, r2):
    """T5 (unified windowed template). Window [a, b]: b an entry
    (t>=1); a = 0, or a-1 is an exit carrying restart rows
    P12o/P3o. Inside the window: ferry EB2 = d2; anchor EA = d2 +
    B12 box rho2; exit XC = c + B3 box rho2 (exit m3 column:
    c + rho2 - d2 = 0); terminal P12i@b = c, P3i@b = d2. Columns
    cancel by the proved patterns (T2'/T4' algebra + the exit-box
    identity). Yields one candidate lambda per window; validity =
    RHS < 0, checked by the caller."""
    d2 = c + r2
    K = len(word)
    entries = [j for j, s in enumerate(word)
               if s[0] == 'I' and s[1] > 0]
    exits = [j for j, s in enumerate(word) if s[0] == 'O']
    starts = [0] + [e + 1 for e in exits if e + 1 < K]
    for a in starts:
        for b in entries:
            if b < a:
                continue
            win_anchors = [j for j in range(a, b + 1)
                           if word[j][0] == 'I' and word[j][1] > 0
                           and word[j][2] == 'A']
            # per-anchor mode: True = d2+box mode, False = c mode
            # (both column-valid inside the d2-frame window; anchor
            # m12: -d2+rho2+c=0 resp. -c+c=0; m3 slack rho2 in
            # c-mode). Cap the enumeration at 2^8.
            nmodes = min(len(win_anchors), 8)
            for mask in range(1 << nmodes):
                lam = {}
                for j in range(a, b + 1):
                    s = word[j]
                    if s[0] == 'I':
                        if s[1] == 0:
                            continue
                        if s[2] == 'A':
                            k = win_anchors.index(j)
                            if k < nmodes and not (mask >> k & 1):
                                lam[f"EA@{j}"] = c
                            else:
                                lam[f"EA@{j}"] = d2
                                lam[f"B12@{j}"] = r2
                        else:
                            lam[f"EB2@{j}"] = d2
                    else:
                        lam[f"XC@{j}"] = c
                        lam[f"B3@{j}"] = r2
                lam[f"P12i@{b}"] = lam.get(f"P12i@{b}", 0) + c
                lam[f"P3i@{b}"] = lam.get(f"P3i@{b}", 0) + d2
                if a > 0:
                    lam[f"P12o@{a-1}"] = c
                    lam[f"P3o@{a-1}"] = d2
                yield lam


def t0_weights_all(word, c, r1, r2):
    """Windowed T0: uniform weight c on every entry row and exit cap
    inside window [a,b] (b an entry; a=0 or a-1 an exit with restart
    rows at c), plus terminal P12i@b, P3i@b at c. Columns: A rows
    cancel exactly; ferry m12 leaves +c*rho2/d2 >= 0; window exits
    cancel; restart pairs cancel the pre-window slots. Validity =
    RHS < 0 (checked by caller)."""
    K = len(word)
    entries = [j for j, s in enumerate(word)
               if s[0] == 'I' and s[1] > 0]
    exits = [j for j, s in enumerate(word) if s[0] == 'O']
    starts = [0] + [e + 1 for e in exits if e + 1 < K]
    d2 = c + r2
    for a in starts:
        for b in entries:
            if b < a:
                continue
            # per-ferry upgrade candidates: t>=2 ferries in-window
            # (c-frame upgrade: EB2 -> d2 with own B3 box at rho2;
            # entry m3 column -d2+rho2+c = 0; RHS gain rho2*c*(t-1)).
            ups = [j for j in range(a, b + 1)
                   if word[j][0] == 'I' and word[j][1] >= 2
                   and word[j][2] == 'B']
            nup = min(len(ups), 6)
            for mask in range(1 << nup):
                lam = {}
                for j in range(a, b + 1):
                    s = word[j]
                    if s[0] == 'I':
                        if s[1] == 0:
                            continue
                        if s[2] == 'B' and j in ups \
                                and ups.index(j) < nup \
                                and (mask >> ups.index(j) & 1):
                            lam[f"EB2@{j}"] = d2
                            lam[f"B3@{j}"] = r2
                        else:
                            lam[f"EA@{j}" if s[2] == 'A'
                                else f"EB2@{j}"] = c
                    else:
                        lam[f"XC@{j}"] = c
                lam[f"P12i@{b}"] = lam.get(f"P12i@{b}", 0) + c
                lam[f"P3i@{b}"] = lam.get(f"P3i@{b}", 0) + c
                if a > 0:
                    lam[f"P12o@{a-1}"] = c
                    lam[f"P3o@{a-1}"] = c
                yield lam


def master_weights_all(word, c, r1, r2):
    """Corrected master-span family (round-8 adversarial review).

    Start with the full-word T0 certificate.  Add one rho2-incremental
    group-3 block containing every positive branch-B entry:

      * upgrade each enclosed EB2 row from c to d2;
      * upgrade each enclosed t3 anchor from c to d2 and repair its
        m12 column with a rho2 B12 box;
      * repair every enclosed exit with a rho2 B3 box;
      * pair rho2 P3o/P3i rows at the block interfaces.

    The starts are zero or immediately after an exit preceding the first
    ferry.  The end is the last ferry or a later t3 anchor.  Each assignment
    is column-valid by construction.  This is the explicit certificate
    underlying the corrected criterion (M); it also repairs the checked-in
    length-7 gate, which previously omitted M despite MANUSCRIPT §17.4
    counting it in the "final arsenal."
    """
    ferries = [j for j, s in enumerate(word)
               if s[0] == 'I' and s[1] > 0 and s[2] == 'B']
    if not ferries:
        return
    base = t0_weights(word, c, r1, r2)
    if base is None:
        return
    exits = [j for j, s in enumerate(word) if s[0] == 'O']
    first_ferry, last_ferry = min(ferries), max(ferries)
    starts = [0] + [e + 1 for e in exits if e < first_ferry]
    ends = [last_ferry] + [
        j for j, s in enumerate(word)
        if j > last_ferry and s[0] == 'I' and s[1] == 3 and s[2] == 'A'
    ]
    for a in starts:
        if a > first_ferry:
            continue
        for b in ends:
            lam = dict(base)
            for j in range(a, b + 1):
                s = word[j]
                if s[0] == 'I' and s[1] > 0 and s[2] == 'B':
                    lam[f"EB2@{j}"] = lam.get(f"EB2@{j}", 0) + r2
                elif s[0] == 'I' and s[1] == 3 and s[2] == 'A':
                    lam[f"EA@{j}"] = lam.get(f"EA@{j}", 0) + r2
                    lam[f"B12@{j}"] = lam.get(f"B12@{j}", 0) + r2
                elif s[0] == 'O':
                    lam[f"B3@{j}"] = lam.get(f"B3@{j}", 0) + r2
            lam[f"P3i@{b}"] = lam.get(f"P3i@{b}", 0) + r2
            if a > 0:
                lam[f"P3o@{a-1}"] = lam.get(f"P3o@{a-1}", 0) + r2
            yield lam


def t0_weights(word, c, r1, r2):
    """T0: the UNTHREADED skeleton — weight c on every entry row
    (EA and EB2 alike), every exit cap, and the terminal prefix rows
    of both groups. No thread. Valid columnwise unconditionally
    (ferry m12: -c^2/d2 + c = c*rho2/d2 >= 0); RHS < 0 iff
    rho2*(k_m+1) < c + rho1*(N_A-1) + c*(T - Sum u - 4)."""
    lam = {}
    entries = [j for j, s in enumerate(word) if s[0] == 'I']
    if not entries:
        return None
    for j, s in enumerate(word):
        if s[0] == 'I':
            if s[1] == 0:
                continue
            lam[f"EA@{j}" if s[2] == 'A' else f"EB2@{j}"] = c
        else:
            lam[f"XC@{j}"] = c
    L = max(entries)
    lam[f"P12i@{L}"] = c
    lam[f"P3i@{L}"] = c
    return lam

LETTERS = [
    ('I', 1, 'A'), ('I', 2, 'A'), ('I', 3, 'A'),
    ('I', 1, 'B'), ('I', 2, 'B'),
    ('I', 0, 'F'),                    # t=0 ferry slot (no entry row)
    ('O', 'thin'), ('O', 'mid'),
]


def check_t3(word, c, r1, r2):
    """T3 Farkas check with conservation equalities (mu3=1,
    mu12=c/d2); pure-B words only."""
    d2 = c + r2
    D12 = 2 * c + r1 + r2
    rows, K = rows_exact(word, c, r1, r2)
    byl = {lb: (co, rh) for (lb, co, rh) in rows}
    cols = {}
    total = F(0)
    for j, s in enumerate(word):
        lb = f"EB2@{j}"
        if lb not in byl:
            return False
        co, rh = byl[lb]
        for col, v in co.items():
            cols[col] = cols.get(col, F(0)) + v
        total += rh
    for j in range(len(word)):
        cols[2 * j] = cols.get(2 * j, F(0)) + c / d2
        cols[2 * j + 1] = cols.get(2 * j + 1, F(0)) + 1
    total += c + (c / d2) * D12
    return all(v >= 0 for v in cols.values()) and total < 0


def violation(word):
    st = sum(s[1] for s in word if s[0] == 'I' and s[1] > 0)
    su = sum(1 if s[1] == 'thin' else 2 for s in word if s[0] == 'O')
    return st - su - 4


def has_entry(word):
    return any(s[0] == 'I' for s in word)


def main():
    maxlen = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    params = [(F(12), F(11), F(11)), (F(12), F(10), F(8)),
              (F(12), F(11), F(6)), (F(6), F(5), F(4))]
    uncovered = []
    checked = 0
    for K in range(2, maxlen + 1):
        for word in itertools.product(LETTERS, repeat=K):
            word = list(word)
            if violation(word) < 0 or not has_entry(word):
                continue
            # canonical pruning: skip words with >2 consecutive
            # identical exit letters? no — keep exhaustive.
            checked += 1
            for (c, r1, r2) in params:
                covered = False
                makers = [t0_weights, rule_weights, t2_weights,
                          lambda w, a, b, d: t4_weights(w, a, b, d, False),
                          lambda w, a, b, d: t4_weights(w, a, b, d, True)]
                for mk in makers:
                    lam = mk(word, c, r1, r2)
                    if lam is None:
                        continue
                    ok, _ = check_farkas(word, lam, c, r1, r2)
                    if ok:
                        covered = True
                        break
                if not covered:
                    for gen in (master_weights_all, t5_weights_all,
                                t0_weights_all):
                        for lam in gen(word, c, r1, r2):
                            ok, _ = check_farkas(word, lam, c, r1, r2)
                            if ok:
                                covered = True
                                break
                        if covered:
                            break
                if not covered and t3_weights(word, c, r1, r2):
                    covered = check_t3(word, c, r1, r2)
                if covered:
                    continue
                uncovered.append((wname(word), (int(c), int(r1), int(r2))))
                if len(uncovered) <= 40:
                    print("NEITHER:", wname(word),
                          (int(c), int(r1), int(r2)))
    print(f"\nchecked {checked} violating words (len<= {maxlen}) x "
          f"{len(params)} params; uncovered: {len(uncovered)}")
    if uncovered:
        # LP triage of the first few uncovered
        print("\nLP triage (float; infeasible -> template gap, "
              "feasible -> LEMMA-OM ALERT):")
        seen = set()
        for (nm, p) in uncovered[:200]:
            if nm in seen:
                continue
            seen.add(nm)
            if len(seen) > 12:
                break
            # rebuild word from name
            back = {'E1A': ('I', 1, 'A'), 'E2A': ('I', 2, 'A'),
                    'E3A': ('I', 3, 'A'), 'E1B': ('I', 1, 'B'),
                    'E2B': ('I', 2, 'B'), 'E0F': ('I', 0, 'F'),
                    'Xt': ('O', 'thin'), 'X2': ('O', 'mid')}
            w = [back[t] for t in nm.split()]
            labels, res = build(w, float(p[0]), float(p[1]),
                                float(p[2]))
            eps = -res.fun if res.status == 0 else None
            print(f"  {nm} @{p}: eps* = "
                  f"{eps:+.5f}" if eps is not None else "LP fail",
                  "FEASIBLE(!!)" if eps is not None and eps >= 0
                  else "")


if __name__ == "__main__":
    main()
