"""dual_extract.py — Q1.1 step 1: exact dual pattern of the two-ledger
system on the extremal family E3A [X2 E1B E1B]^g X2 E3A.

Two-ledger model (round-6 F16): per slot (m12, m3) >= 0, m12 <= d1+d2,
m3 <= c; entry rows: A: m12+m3 >= t*c+rho1 + eps ; B (envelope):
c*m12/d2 + m3 >= t*c + eps AND c + c*(m12-d2)/d1 + m3 >= t*c + eps ;
exit: m12+m3 <= B_e - eps, m3 <= c; group prefix rows (12 and 3);
group conservation. Placement: s notin S, all terminals in S.
Maximize eps (common margin). Report eps*(g) and the dual multipliers
of the binding rows, rationalized.
"""
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction as F

def build(g, c, r1, r2):
    d1, d2, d3 = c+r1, c+r2, c
    D12 = d1 + d2
    seq = [('I',3,'A')] + ([('O',2), ('I',1,'B'), ('I',1,'B')] * g) + [('O',2), ('I',3,'A')]
    K = len(seq)
    # vars: m12_j, m3_j for each slot, plus eps (last)
    nv = 2*K + 1
    EPSV = nv - 1
    A_ub, b_ub, A_eq, b_eq = [], [], [], []
    bounds = [(0, None)]*(2*K) + [(None, None)]
    def row(): return [0.0]*nv
    for j, s in enumerate(seq):
        i12, i3 = 2*j, 2*j+1
        r = row(); r[i12] = 1.0; A_ub.append(r); b_ub.append(D12)   # m12 <= D12
        r = row(); r[i3] = 1.0; A_ub.append(r); b_ub.append(c)      # m3 <= c
        if s[0] == 'I':
            t, br = s[1], s[2]
            if br == 'A':
                r = row(); r[i12] = -1.0; r[i3] = -1.0; r[EPSV] = 1.0
                A_ub.append(r); b_ub.append(-(t*c + r1))
            else:
                r = row(); r[i12] = -c/d2; r[i3] = -1.0; r[EPSV] = 1.0
                A_ub.append(r); b_ub.append(-(t*c))
                r = row(); r[i12] = -c/d1; r[i3] = -1.0; r[EPSV] = 1.0
                A_ub.append(r); b_ub.append(-(t*c) + c - c*d2/d1)
        else:
            Be = 2*c + r2
            r = row(); r[i12] = 1.0; r[i3] = 1.0; r[EPSV] = 1.0
            A_ub.append(r); b_ub.append(Be)
    # prefix rows per group; s notin S: sup12 = D12, sup3 = c
    for (gi, sup) in ((0, D12), (1, c)):
        for j in range(K):
            if seq[j][0] == 'I':
                r = row()
                for jj in range(j+1):
                    if seq[jj][0]=='I': r[2*jj+gi] += 1.0
                for jj in range(j):
                    if seq[jj][0]=='O': r[2*jj+gi] -= 1.0
                A_ub.append(r); b_ub.append(sup)
            else:
                r = row()
                for jj in range(j+1):
                    if seq[jj][0]=='O': r[2*jj+gi] += 1.0
                for jj in range(j):
                    if seq[jj][0]=='I': r[2*jj+gi] -= 1.0
                A_ub.append(r); b_ub.append(0.0)
        # conservation: In - Out = sup (all terminals in S, s notin S:
        # group12: d1+d2 ; group3: c)
        r = row()
        for jj in range(K):
            r[2*jj+gi] = 1.0 if seq[jj][0]=='I' else -1.0
        A_eq.append(r); b_eq.append(sup)
    cobj = [0.0]*nv; cobj[EPSV] = -1.0   # maximize eps
    res = linprog(cobj, A_ub=np.array(A_ub), b_ub=np.array(b_ub),
                  A_eq=np.array(A_eq), b_eq=np.array(b_eq),
                  bounds=bounds, method='highs')
    return seq, res

PARAMS = [(12.0, 11.0, 11.0), (12.0, 11.0, 6.0), (5.0, 4.0, 2.0)]

for (c, r1, r2) in PARAMS:
    extremal = (r1 == r2)
    print(f"===== (c,rho1,rho2)=({c},{r1},{r2})"
          + ("  [extremal: law -6/(29g+18) applies]" if extremal else "")
          + " =====")
    print("g | eps*      " + ("| -6/(29g+18) " if extremal else "")
          + "| duals(nonzero, rationalized)")
    for g in range(1, 7):
        seq, res = build(g, c, r1, r2)
        if res.status != 0:
            print(g, "LP failed", res.message); continue
        eps = -res.fun
        duals = res.ineqlin.marginals
        nz = [(i, F(-float(m)).limit_denominator(10**6))
              for i, m in enumerate(duals) if abs(m) > 1e-9]
        law = f"| {-6.0/(29*g+18):+.6f} " if extremal else ""
        print(f"{g} | {eps:+.6f} {law}| {len(nz)} nonzero duals")
        if g <= 2:
            for i, m in nz:
                print(f"    row {i}: {m}")
        eqd = res.eqlin.marginals
        print("    conservation duals:",
              [str(F(-float(m)).limit_denominator(10**6)) for m in eqd])
