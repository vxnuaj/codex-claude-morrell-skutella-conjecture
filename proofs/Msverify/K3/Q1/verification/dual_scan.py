"""dual_scan.py — Q1.1 step 2: decode the prefix-position rule of the
{c, d2, rho2} dual certificate on ARBITRARY violating words.

Extends dual_extract.py beyond the extremal family: builds the
two-ledger system for any word (entries t in {1,2,3} branch A/B,
exits thin/mid), placement s notin S + all terminals inside,
maximizes the common margin eps, and reports the LABELED nonzero
duals normalized so that branch-A entry rows carry weight c.

A word is admissible-violating iff Sum t >= Sum u + 4  (btilde(S) =
-3 for this placement, q=1). We scan tight (=) and strict (>) words.

Output per word: eps*, and the dual pattern grouped by row type:
  EA  entry-A row            (expect weight c)
  EB2 entry-B d2-envelope    (expect weight d2)
  EB1 entry-B d1-envelope    (expect 0)
  XC  exit class cap         (expect weight c)
  B3  m3<=c box
  P12i/P12o group-12 prefix (in/out) at slot j
  P3i/P3o   group-3  prefix (in/out) at slot j   <- THE RULE TARGET
  C12/C3 conservation
Evidence generation, NOT proof.
"""
import itertools
import json
import sys
from fractions import Fraction as F

import numpy as np
from scipy.optimize import linprog


def build(word, c, r1, r2):
    """word: list of ('I',t,'A'|'B') / ('O','thin'|'mid').
    Returns (labels, res). Placement: s notin S, all terminals in S."""
    d1, d2 = c + r1, c + r2
    D12 = d1 + d2
    K = len(word)
    nv = 2 * K + 1
    EPSV = nv - 1
    A_ub, b_ub, A_eq, b_eq, labels = [], [], [], [], []
    bounds = [(0, None)] * (2 * K) + [(None, None)]

    def row():
        return [0.0] * nv

    for j, s in enumerate(word):
        i12, i3 = 2 * j, 2 * j + 1
        r = row(); r[i12] = 1.0
        A_ub.append(r); b_ub.append(D12); labels.append(f"B12@{j}")
        r = row(); r[i3] = 1.0
        A_ub.append(r); b_ub.append(c); labels.append(f"B3@{j}")
        if s[0] == 'I':
            t, br = s[1], s[2]
            if br == 'A':
                r = row(); r[i12] = -1.0; r[i3] = -1.0; r[EPSV] = 1.0
                A_ub.append(r); b_ub.append(-(t * c + r1))
                labels.append(f"EA(t{t})@{j}")
            else:
                r = row(); r[i12] = -c / d2; r[i3] = -1.0; r[EPSV] = 1.0
                A_ub.append(r); b_ub.append(-(t * c))
                labels.append(f"EB2(t{t})@{j}")
                r = row(); r[i12] = -c / d1; r[i3] = -1.0; r[EPSV] = 1.0
                A_ub.append(r); b_ub.append(-(t * c) + c - c * d2 / d1)
                labels.append(f"EB1(t{t})@{j}")
        else:
            Be = c if s[1] == 'thin' else 2 * c + r2
            r = row(); r[i12] = 1.0; r[i3] = 1.0; r[EPSV] = 1.0
            A_ub.append(r); b_ub.append(Be)
            labels.append(f"XC({s[1]})@{j}")
    for (gi, sup, gname) in ((0, D12, "12"), (1, c, "3")):
        for j in range(K):
            if word[j][0] == 'I':
                r = row()
                for jj in range(j + 1):
                    if word[jj][0] == 'I':
                        r[2 * jj + gi] += 1.0
                for jj in range(j):
                    if word[jj][0] == 'O':
                        r[2 * jj + gi] -= 1.0
                A_ub.append(r); b_ub.append(sup)
                labels.append(f"P{gname}i@{j}")
            else:
                r = row()
                for jj in range(j + 1):
                    if word[jj][0] == 'O':
                        r[2 * jj + gi] += 1.0
                for jj in range(j):
                    if word[jj][0] == 'I':
                        r[2 * jj + gi] -= 1.0
                A_ub.append(r); b_ub.append(0.0)
                labels.append(f"P{gname}o@{j}")
        r = row()
        for jj in range(K):
            r[2 * jj + gi] = 1.0 if word[jj][0] == 'I' else -1.0
        A_eq.append(r); b_eq.append(sup)
    cobj = [0.0] * nv
    cobj[EPSV] = -1.0
    res = linprog(cobj, A_ub=np.array(A_ub), b_ub=np.array(b_ub),
                  A_eq=np.array(A_eq), b_eq=np.array(b_eq),
                  bounds=bounds, method='highs')
    return labels, res


def wname(word):
    out = []
    for s in word:
        if s[0] == 'I':
            out.append(f"E{s[1]}{s[2]}")
        else:
            out.append("Xt" if s[1] == 'thin' else "X2")
    return " ".join(out)


def analyze(word, c, r1, r2, verbose=True):
    st = sum(s[1] for s in word if s[0] == 'I')
    su = sum(1 if s[1] == 'thin' else 2 for s in word if s[0] == 'O')
    viol = st - su - 4          # >= 0 means admissible-violating
    labels, res = build(word, c, r1, r2)
    if res.status != 0:
        print(f"LPFAIL {wname(word)}: {res.message}")
        return None
    eps = -res.fun
    duals = list(res.ineqlin.marginals) if hasattr(res, "ineqlin") else []
    nz = [(labels[i], -float(m)) for i, m in enumerate(duals)
          if abs(m) > 1e-9]
    # normalize: EA weight -> c
    ea = [w for (lb, w) in nz if lb.startswith("EA")]
    scale = (c / ea[0]) if ea else None
    print(f"{wname(word)}  | St={st} Su={su} viol={viol:+d} "
          f"| eps*={eps:+.6f}")
    if verbose and eps < -1e-9:
        for lb, w in nz:
            wn = w * scale if scale else w
            frac = F(wn).limit_denominator(1000) if scale else None
            print(f"    {lb:14s} {wn:+.4f}"
                  + (f"  = {frac}" if frac is not None else ""))
        eqd = [(-float(m)) for m in res.eqlin.marginals]
        if scale:
            eqd = [m * scale for m in eqd]
        print(f"    C12/C3        {eqd[0]:+.4f} {eqd[1]:+.4f}")
    return eps


def main():
    c, r1, r2 = 12.0, 11.0, 6.0     # rho1 >= 2*rho2 regime off; generic
    E3A = ('I', 3, 'A')
    E2A = ('I', 2, 'A')
    E1A = ('I', 1, 'A')
    E1B = ('I', 1, 'B')
    E2B = ('I', 2, 'B')
    X2 = ('O', 'mid')
    XT = ('O', 'thin')

    words = [
        # baseline extremal family g=1,2
        [E3A, X2, E1B, E1B, X2, E3A],
        [E3A, X2, E1B, E1B, X2, E1B, E1B, X2, E3A],
        # uneven ferry groups
        [E3A, X2, E1B, X2, E1B, E1B, E1B, X2, E3A],
        [E3A, X2, E1B, E1B, E1B, X2, E1B, X2, E3A],
        # E2B replacing two E1B
        [E3A, X2, E2B, X2, E3A],
        [E3A, X2, E2B, E1B, E1B, X2, X2, E3A],
        # E2A in the interior
        [E3A, X2, E2A, X2, E3A, XT],
        [E3A, X2, E1B, E2A, X2, E3A, XT],
        # three A-anchors
        [E3A, X2, E3A, X2, E3A, X2, X2],
        [E3A, X2, E1B, X2, E3A, X2, E1B, X2, E3A, X2, X2],
        # thin exits in ferry position
        [E3A, XT, E1B, X2, E3A],
        [E3A, XT, E1B, E1B, XT, E3A],
        # strict violation (viol > 0)
        [E3A, X2, E1B, E1B, E1B, X2, E3A],
        [E3A, X2, E3A, X2, E3A, X2],
        # A-anchored ferries (E1A instead of E1B)
        [E3A, X2, E1A, E1A, X2, E3A],
        [E3A, X2, E1A, E1B, X2, E3A],
        # anchor not at the ends
        [E1B, E3A, X2, E1B, X2, E3A],
        [X2, E3A, E1B, E1B, X2, E3A],   # starts with exit (s notin S ok)
        [E3A, E3A, X2, X2, E1B, E1B, X2],
    ]
    for w in words:
        st = sum(s[1] for s in w if s[0] == 'I')
        su = sum(1 if s[1] == 'thin' else 2 for s in w if s[0] == 'O')
        if st - su - 4 < 0:
            print(f"skip (not violating): {wname(w)}")
            continue
        analyze(w, c, r1, r2)
        print()


if __name__ == "__main__":
    main()
