"""coverage_hunt.py — historical Coverage-Theorem statistics hunt.

ADVERSARIAL-REVIEW WARNING (round 8): this stage used Proposition T1's
printed C1/C2 criterion.  That criterion omitted the additional column
condition that no exit lie strictly between the first exit and first ferry.
Because this file records no positions, it cannot enforce the repaired
condition and must not be used to exclude a statistics vector.  Retained only
as a historical candidate generator; coverage_hunt2.py is the conservative
replacement.

A violating word (s notin S, all terminals inside) is HARD if it
defeats every proved weapon:
  V3  (full-window best per-anchor modes, d2-frame):
      Sum_phi >= c(c+2r2-r1) + c*d2*s_slack/c ... exact: see rhs()
  V6  (c-frame full window, t2-ferry upgrades):
      r2*(k_m - NF2) >= c-r1-r2 + r1*N_A + c*s
  T1  (threaded; needs C1 and C2):
      r2*(k_m + I + 2 - T_F) >= c + r1*(N_A-1) + c*s
  CORE' (proved chain, kills the word outright):
      NOT ( N_A*(3r2-r1) <= c-r1+2r2 )   i.e. hard needs
      N_A*(3r2-r1) > c-r1+2r2
plus violation T_A+T_F = k_t+2k_m+4+s (s>=0), targets: anchors
t in {1,2,3} (T_A = N1+2N2+3N3), ferries t in {1,2} (T_F=NF1+2NF2),
I <= k_t+k_m-1 (needs >=1 exit non-interior), all vars >= 0 int.

Stage 1: enumerate small statistics vectors over a parameter grid;
report hard vectors. Stage 2 (manual follow-up): realize as words,
run the gate arsenal, identify the missing validity condition.
"""
import itertools
import sys
from fractions import Fraction as F


def phi(t, c, r1, r2):
    G = c * (2 * r2 - r1) + r2 * r2
    if t == 3:
        return G
    if t == 2:
        return c * (2 * r2 - r1)
    return c * (r2 - r1)


def hard_vectors(c, r1, r2, maxn=6, maxk=8, maxs=1):
    out = []
    d2 = c + r2
    for N1, N2, N3 in itertools.product(range(maxn), repeat=3):
        N_A = N1 + N2 + N3
        T_A = N1 + 2 * N2 + 3 * N3
        # CORE' survival
        if not (N_A * (3 * r2 - r1) > c - r1 + 2 * r2):
            continue
        for NF1, NF2 in itertools.product(range(maxk), repeat=2):
            T_F = NF1 + 2 * NF2
            for kt, km in itertools.product(range(maxk), repeat=2):
                if kt + km == 0:
                    continue
                for s in range(maxs + 1):
                    if T_A + T_F != kt + 2 * km + 4 + s:
                        continue
                    # V3 fails
                    sphi = N1 * phi(1, c, r1, r2) \
                        + N2 * phi(2, c, r1, r2) \
                        + N3 * phi(3, c, r1, r2)
                    if not (sphi >= c * (c + 2 * r2 - r1) + d2 * c * s):
                        continue
                    # V6 fails
                    if not (r2 * (km - NF2) >= c - r1 - r2
                            + r1 * N_A + c * s):
                        continue
                    # T1 fails for ALL admissible I (i.e. even the
                    # max I = kt+km-1 makes T1's lhs largest, so T1
                    # failing at SOME word needs it to fail at that
                    # word's I; a word is hard only if its own I
                    # satisfies the failure. For existence hunting,
                    # take I = kt+km-1 (most T1-hostile).
                    I = kt + km - 1
                    if not (r2 * (km + I + 2 - T_F)
                            >= c + r1 * (N_A - 1) + c * s):
                        continue
                    out.append(dict(N1=N1, N2=N2, N3=N3, NF1=NF1,
                                    NF2=NF2, kt=kt, km=km, s=s, I=I))
    return out


def main():
    grid = []
    for cc in (5, 7, 9, 12):
        for r2 in range(1, cc):
            for r1 in range(r2, cc):      # q=1: r2 <= r1 < c
                grid.append((F(cc), F(r1), F(r2)))
    total_hard = 0
    examples = []
    for (c, r1, r2) in grid:
        hv = hard_vectors(c, r1, r2)
        if hv:
            total_hard += len(hv)
            examples.append(((int(c), int(r1), int(r2)), hv[:2],
                             len(hv)))
    print(f"parameter points scanned: {len(grid)}; "
          f"points with hard vectors: {len(examples)}; "
          f"total hard vectors: {total_hard}")
    for p, vs, n in examples[:10]:
        print(p, f"({n} vectors)")
        for v in vs:
            print("   ", v)


if __name__ == "__main__":
    main()
