"""dual_rule.py — decode the per-row EB2 weight rule and the
rho2-thread positions from fresh dual extractions (positions kept).

Hypothesis under test (from dual_scan eyeballing):
  H-EB2: an EB2 row gets weight d2 iff the B-entry draws its z from
         the c3 buffer AND the buffer must be refilled downstream
         (i.e. the entry is part of the c3-thread); singleton groups
         or groups adjacent to the terminal anchor get c.
  H-THREAD: the rho2 rows are exactly: P3o at the first exit of the
         active window; B3 at every exit strictly between two
         threaded ferry groups; P3i at the LAST B-entry of the final
         ferry group; terminal P3i at weight c.
Prints, per word: EB2 weights by (group index, position in group),
and the rho2-row positions vs the word structure.
"""
import re
import sys

from dual_scan import build, wname

E3A = ('I', 3, 'A')
E2A = ('I', 2, 'A')
E1B = ('I', 1, 'B')
E2B = ('I', 2, 'B')
X2 = ('O', 'mid')
XT = ('O', 'thin')


def groups(word):
    """Return list of (kind, slots): kind in {'anchor','exit','ferry'}."""
    out = []
    cur = None
    for j, s in enumerate(word):
        if s[0] == 'I' and s[2] == 'B':
            k = 'ferry'
        elif s[0] == 'I':
            k = 'anchor'
        else:
            k = 'exit'
        if cur and cur[0] == k:
            cur[1].append(j)
        else:
            cur = (k, [j])
            out.append(cur)
    return out


def show(word, c, r1, r2):
    d2 = c + r2
    labels, res = build(word, c, r1, r2)
    if res.status != 0:
        print("LPFAIL", wname(word))
        return
    eps = -res.fun
    if eps >= -1e-9:
        print("FEASIBLE", wname(word))
        return
    nz = {labels[i]: -float(m)
          for i, m in enumerate(res.ineqlin.marginals) if abs(m) > 1e-9}
    ea = [v for k, v in nz.items() if k.startswith("EA")]
    if not ea:
        print("NO-EA", wname(word))
        return
    scale = c / ea[0]
    nrm = {k: round(v * scale, 3) for k, v in nz.items()}
    gs = groups(word)
    print(f"{wname(word)}   eps*={eps:+.4f}")
    print(f"  structure: " + " | ".join(f"{k}{sl}" for k, sl in gs))
    eb2 = {int(re.search(r"@(\d+)", k).group(1)): v
           for k, v in nrm.items() if k.startswith("EB2")}
    if eb2:
        tag = {v: n for v, n in ((round(c, 3), "c"), (round(d2, 3), "d2"))}
        print("  EB2:", {j: tag.get(v, v) for j, v in sorted(eb2.items())})
    rho = sorted((k, v) for k, v in nrm.items()
                 if k[0] in "PB" and v not in (round(c, 3),)
                 and not k.startswith("P12"))
    print("  rho2/other-P3:", rho)
    cp = sorted(k for k, v in nrm.items()
                if k.startswith("P") and v == round(c, 3))
    print("  c-prefix:", cp)
    print()


def main():
    c, r1, r2 = 12.0, 11.0, 6.0
    tests = [
        # vary group sizes: which EB2s get d2?
        [E3A, X2, E1B, X2, E1B, X2, E3A],
        [E3A, X2, E1B, E1B, X2, E1B, X2, E3A],
        [E3A, X2, E1B, X2, E1B, E1B, X2, E3A],
        [E3A, X2, E1B, E1B, X2, E1B, E1B, X2, E3A],
        [E3A, X2, E1B, E1B, E1B, X2, E3A],
        [E3A, X2, E1B, X2, E3A],          # single ferry, viol=-1? check
        [E3A, X2, E1B, E1B, X2, E3A],     # baseline g=1
        [E3A, XT, E1B, E1B, X2, E3A],
        [E3A, X2, E1B, E1B, XT, E3A],
        [E3A, XT, E1B, E1B, XT, E3A],
        [E2A, X2, E1B, E1B, X2, E3A],
        [E3A, X2, E1B, E1B, X2, E2A],
        [E3A, X2, E2B, E1B, X2, E3A],
        [E3A, X2, E1B, E2B, X2, E3A],
    ]
    for w in tests:
        st = sum(s[1] for s in w if s[0] == 'I')
        su = sum(1 if s[1] == 'thin' else 2 for s in w if s[0] == 'O')
        if st - su - 4 < 0:
            print(f"skip (viol={st-su-4}):", wname(w))
            continue
        show(w, c, r1, r2)


if __name__ == "__main__":
    main()
