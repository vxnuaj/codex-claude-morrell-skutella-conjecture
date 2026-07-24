"""coverage_hunt2.py — refined Coverage hardness system (round 2).

Weapons with PROVED validity conditions (s notin S, all-in):
  P-LEMMA-4 (T4): pre-first-exit target mass >= 4  -> covered.
  S-LEMMA-4 (best-mode d2 suffix window):
      post-last-exit target mass >= 4 -> covered.
  (M) grand-span:  rho2*(k_m + I_S + 2) <
       c + c*s + rho1*(N_A-1) + rho2*T_F + N3in*rho2*(c-rho2)/c
     where I_S = exits strictly inside the span and N3in = t3-anchors
     inside the selected all-ferry span.  Its value is positional and
     has no positive statistics-only lower bound available here.
  V6 c-frame: rho2*(k_m - NF2) < c-r1-r2 + r1*N_A + c*s.
  CORE' kill: N_A*(3r2-r1) <= c+2r2-r1.
  V3 best-modes: Sum phi < c(c+2r2-r1) + c*d2*s.

Hard = defeats all. Enumerate word POSITIONS abstractly:
  pre  = mass before first exit (<= 3 else covered)
  post = mass after last exit  (<= 3 else covered)
  interior entries/exits with the span structure.
We over-approximate positions: I_S <= k_t+k_m (all exits in span)
and conservatively set the nonnegative N3in credit to zero.  The earlier
N3in >= N3-1 assertion was false: P4/S4 allow one boundary t3-anchor on
each side, and the exact master-span endpoints require positional data.
A hard STATISTICS vector
is only a CANDIDATE: it must then be realized as an actual word and
run against the full gate.
"""
import itertools
from fractions import Fraction as F


def hard2(c, r1, r2, maxn=7, maxk=9, maxs=1):
    d2 = c + r2
    G = c * (2 * r2 - r1) + r2 * r2
    out = []
    for N1, N2, N3 in itertools.product(range(maxn), repeat=3):
        N_A = N1 + N2 + N3
        T_A = N1 + 2 * N2 + 3 * N3
        # CORE' survival
        if not (N_A * (3 * r2 - r1) > c + 2 * r2 - r1):
            continue
        # V3 fails
        sphi = (N3 * G + N2 * c * (2 * r2 - r1)
                + N1 * c * (r2 - r1))
        for NF1, NF2 in itertools.product(range(maxk), repeat=2):
            T_F = NF1 + 2 * NF2
            N_F = NF1 + NF2
            for kt, km in itertools.product(range(maxk), repeat=2):
                k = kt + km
                if k == 0:
                    continue
                for s in range(maxs + 1):
                    if T_A + T_F != kt + 2 * km + 4 + s:
                        continue
                    if not (sphi >= c * (c + 2 * r2 - r1)
                            + c * d2 * s):
                        continue
                    # V6 fails
                    if not (r2 * (km - NF2) >= c - r1 - r2
                            + r1 * N_A + c * s):
                        continue
                    # P4/S4 only imply pre,post target mass <= 3.
                    # They do not force a positive lower bound on the
                    # number of t3 anchors inside the chosen master span.
                    # Set the nonnegative credit to zero so this remains
                    # an over-approximation and cannot discard a genuine
                    # hard positional word.
                    N3in_min = 0
                    I_S = k          # over-approx: all exits in span
                    lhs = r2 * (km + I_S + 2)
                    rhs = (c + c * s + r1 * (N_A - 1) + r2 * T_F
                           + N3in_min * r2 * (c - r2) / c)
                    if not (lhs >= rhs):
                        continue
                    out.append(dict(N1=N1, N2=N2, N3=N3, NF1=NF1,
                                    NF2=NF2, kt=kt, km=km, s=s))
    return out


def main():
    grid = []
    for cc in (5, 7, 9, 12, 16):
        for r2 in range(1, cc):
            for r1 in range(r2, cc):
                grid.append((F(cc), F(r1), F(r2)))
    tot = 0
    pts = []
    for (c, r1, r2) in grid:
        hv = hard2(c, r1, r2)
        if hv:
            tot += len(hv)
            pts.append(((int(c), int(r1), int(r2)), hv[:3], len(hv)))
    print(f"scanned {len(grid)} params; hard points: {len(pts)}; "
          f"vectors: {tot}")
    for p, vs, n in pts[:12]:
        print(p, f"({n})")
        for v in vs:
            print("   ", v)


if __name__ == "__main__":
    main()
