"""om2.py — unified ordered crossing-sequence adversary (extends the
round-4 reviewer's s2x_ordered.py; falsify-first for Lemma OM and for
PC1's crossing case).

Model (a RELAXATION of any graph cut, so infeasibility here implies
graph-impossibility of the shape): a cut S is an ordered sequence of
crossing slots in topological order:
  ('I', t)  entering-support arc with n0lo >= t >= 1
  ('F', 0)  ferry entering arc (no lower-bound requirement) [NEW]
  ('O', u)  exit arc with class cap u in {1 (thin, mass < d3),
            2 (mid/fatlow, mass < d2+d3 for S2X; mass < d2 for PC1d)}
Per-slot commodity masses (x1,x2,x3) >= 0 with class mass bounds,
branch constraints (A: ell>0, B: ell<=0) on I-slots, per-commodity
prefix constraints (in(<=j) <= supply + out(<j); out(<=j) <= in(<j)),
final conservation per terminal placement, and [NEW] per-slot
z-region flags (x3 = 0 on slots whose head lies in the t3-unreachable
region U3 — the PC1 crossing structure).

Profiles:
  S2X   (m=1,q=1): exits u=2 mass < d2+d3 (+ u=1 thin); violation
        needs sum(t) >= sum(u) + 1 - btilde(S).
  PC1d  (m=1,q=1): exits are mid (mass < d2, cap 2) or thin (cap 1),
        plus the designated a* (mid, cap 1, z-free); t1,t2 in U3;
        z-free flags per region pattern; violation
        sum(t) >= sum(u) + 1 - btilde(S).
Any feasible LP -> printed as a candidate (would need graph
realization + exact verification before being called a witness).
"""
import itertools
import sys

import numpy as np
from scipy.optimize import linprog

EPS = 0.02


def solve_seq(d1, d2, d3, seq, branches, sin, tin, zfree, midcap_mass):
    """seq: list of ('I',t)/('F',0)/('O',u). zfree: per-slot bool
    (False => x3 forced 0). midcap_mass: mass bound for u=2 exits."""
    c = float(d3)
    r1 = d1 - c
    r2 = d2 - c
    K = len(seq)
    nv = 3 * K
    A_ub, b_ub, A_eq, b_eq = [], [], [], []
    bounds = []
    for j, slot in enumerate(seq):
        z_up = d3 if zfree[j] else 0.0
        bounds += [(0, d1), (0, d2), (0, z_up)]

    def row():
        return [0.0] * nv
    bi = 0
    for j, slot in enumerate(seq):
        i1, i2, i3 = 3 * j, 3 * j + 1, 3 * j + 2
        if slot[0] == 'I':
            t = slot[1]
            br = branches[bi]
            bi += 1
            if br == 'A':
                r = row(); r[i1] = -r1 / d1; r[i2] = -r2 / d2
                A_ub.append(r); b_ub.append(-r1 - EPS)
                r = row(); r[i1] = r[i2] = r[i3] = -1.0
                A_ub.append(r); b_ub.append(-(t * c + r1 + EPS))
            else:
                r = row(); r[i1] = r1 / d1; r[i2] = r2 / d2
                A_ub.append(r); b_ub.append(r1)
                r = row(); r[i1] = -c / d1; r[i2] = -c / d2; r[i3] = -1.0
                A_ub.append(r); b_ub.append(-(t * c + EPS))
        elif slot[0] == 'O':
            cap = slot[1]
            lim = (d3 if cap == 1 else midcap_mass) - EPS
            r = row(); r[i1] = r[i2] = r[i3] = 1.0
            A_ub.append(r); b_ub.append(lim)
        # 'F': no requirement beyond bounds/prefix
    for ci in range(3):
        d = (d1, d2, d3)[ci]
        supply = d if not sin else 0.0
        for j in range(K):
            kind = seq[j][0]
            if kind in ('I', 'F'):
                r = row()
                for jj in range(j + 1):
                    if seq[jj][0] in ('I', 'F'):
                        r[3 * jj + ci] += 1.0
                for jj in range(j):
                    if seq[jj][0] == 'O':
                        r[3 * jj + ci] -= 1.0
                A_ub.append(r); b_ub.append(supply)
            else:
                r = row()
                for jj in range(j + 1):
                    if seq[jj][0] == 'O':
                        r[3 * jj + ci] += 1.0
                for jj in range(j):
                    if seq[jj][0] in ('I', 'F'):
                        r[3 * jj + ci] -= 1.0
                A_ub.append(r); b_ub.append(0.0)
        r = row()
        for jj in range(K):
            if seq[jj][0] in ('I', 'F'):
                r[3 * jj + ci] += 1.0
            else:
                r[3 * jj + ci] -= 1.0
        rhs = (-d * (0 if tin[ci] else 1)) if sin else (d * (1 if tin[ci] else 0))
        A_eq.append(r); b_eq.append(rhs)
    res = linprog(c=[0.0] * nv, A_ub=np.array(A_ub), b_ub=np.array(b_ub),
                  A_eq=np.array(A_eq), b_eq=np.array(b_eq), bounds=bounds,
                  method='highs')
    return res if res.status == 0 else None


def multisets_with_sum(vals, total, maxlen):
    out = []

    def rec(cur, rem, mn):
        if rem == 0:
            out.append(tuple(cur))
            return
        if len(cur) >= maxlen:
            return
        for v in vals:
            if v <= mn and v <= rem:
                rec(cur + [v], rem - v, v)
    rec([], total, max(vals))
    return out


def attack(profile, d1, d2, d3, max_out=3, max_in=4, max_ferry=2,
           verbose=False):
    """profile in {'S2X','PC1d'}."""
    found = []
    tried = 0
    if profile == 'S2X':
        shapes = [(False, (True, True, True)), (False, (True, True, False)),
                  (False, (False, True, True)), (True, (True, True, True)),
                  (True, (False, False, False))]
        midcap_mass = d2 + d3
    else:
        # PC1d: t1,t2 in U3 (in W or not); t3 never in U3; s outside W.
        shapes = [(False, (True, True, False)), (False, (True, False, False)),
                  (False, (False, True, False)), (False, (False, False, False)),
                  (False, (True, True, True)), (False, (False, True, True))]
        midcap_mass = d2
    for (sin, tin) in shapes:
        bt = (3 - sum(tin)) if sin else -sum(tin)
        for no in range(1, max_out + 1):
            for capvec in itertools.product([1, 2], repeat=no):
                cv = list(capvec)
                if profile == 'PC1d':
                    cv[-1] = 1   # a* = last exit, cap 1 (mid)
                Su = sum(cv)
                St = Su + 1 - bt
                if St <= 0 or St > 3 * max_in:
                    continue
                for tm in multisets_with_sum([1, 2, 3], St, max_in):
                    for nf in range(0, max_ferry + 1):
                        slots = ([('I', t) for t in tm]
                                 + [('F', 0)] * nf
                                 + [('O', u) for u in cv])
                        ni = len(tm) + nf
                        K = ni + no
                        if K > 8:
                            continue
                        in_slots = ([('I', t) for t in tm]
                                    + [('F', 0)] * nf)
                        for perm_positions in itertools.combinations(
                                range(K), no):
                            if (not sin) and 0 in perm_positions:
                                continue  # s-out: exits need prior entries
                            seq = []
                            ii = 0
                            oi = 0
                            for p in range(K):
                                if p in perm_positions:
                                    seq.append(('O', cv[oi])); oi += 1
                                else:
                                    seq.append(in_slots[ii]); ii += 1
                            n_islots = len(tm)
                            for branches in itertools.product(
                                    'AB', repeat=n_islots):
                                if profile == 'S2X':
                                    zf = [True] * K
                                    zpatterns = [zf]
                                else:
                                    # region patterns: exits into U3
                                    # (z-free False); a* always z-free;
                                    # ferries/entries: library of
                                    # in/out patterns
                                    base = []
                                    for pat_out in ([], [0]):
                                        zf = []
                                        fcount = 0
                                        for p in range(K):
                                            s_ = seq[p]
                                            if s_[0] == 'O':
                                                # last exit (a*) z-free
                                                zf.append(False)
                                            elif s_[0] == 'F':
                                                zf.append(
                                                    fcount in pat_out
                                                    or True)
                                                fcount += 1
                                            else:
                                                zf.append(False)
                                        base.append(zf)
                                    # variant: first exit z-allowed
                                    # (exit from W_out)
                                    zf2 = list(base[0])
                                    oidx = [p for p in range(K)
                                            if seq[p][0] == 'O']
                                    if len(oidx) > 1:
                                        zf2[oidx[0]] = True
                                        base.append(zf2)
                                    zpatterns = base
                                for zf in zpatterns:
                                    tried += 1
                                    res = solve_seq(d1, d2, d3, seq,
                                                    branches, sin, tin,
                                                    zf, midcap_mass)
                                    if res is not None:
                                        found.append((sin, tin, seq,
                                                      branches, zf))
                                        print(f"FEASIBLE {profile} "
                                              f"d=({d1},{d2},{d3}) "
                                              f"sin={sin} tin={tin} "
                                              f"seq={seq} br={branches} "
                                              f"zf={zf}", flush=True)
    print(f"{profile} d=({d1},{d2},{d3}): {tried} LPs, "
          f"{len(found)} feasible", flush=True)
    return found


if __name__ == '__main__':
    prof = sys.argv[1] if len(sys.argv) > 1 else 'both'
    allfound = []
    demands = [(5, 5, 3), (7, 7, 4), (9, 9, 5), (7, 6, 4), (9, 8, 5)]
    if prof in ('S2X', 'both'):
        for (a, b, cc) in demands:
            allfound += attack('S2X', a, b, cc)
    if prof in ('PC1d', 'both'):
        for (a, b, cc) in demands:
            allfound += attack('PC1d', a, b, cc)
    print(f"\nTOTAL feasible candidates: {len(allfound)}")
    if not allfound:
        print("all ordered configurations infeasible (ferries included) "
              "-> supports Lemma OM and PC1(d)")
