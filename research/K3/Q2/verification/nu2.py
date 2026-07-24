"""nu2.py — deficit-2 hunter for the nu-system (PC2's Q2.1 gate).

nu-system (m=1, q=1): caps thin<=1 (mass<c), mid<=1 (mass<c+rho2),
fat uncapped; lower bounds ntlo; supply b = 2@s,-1@t1,-1@t2 (NO t3
term). Deficit-2 cut: b(S) + Sum t >= (kt+km) + 2. Ordered model with
entries t in {0..3} branch A/B, exits (cap1, thin/mid mass), prefix
rows, conservation, both placements. All LPs float (margin EPS);
any feasible hit would be rationalized before being believed.
"""
import itertools, sys
import numpy as np
from scipy.optimize import linprog
EPS = 0.02

def solve(d1, d2, d3, seq, branches, sin, tin):
    # seq: ('I',t) t in 0..3 / ('O', 'thin'|'mid')
    c = float(d3); r1 = d1 - c; r2 = d2 - c
    K = len(seq); nv = 3*K
    A_ub, b_ub, A_eq, b_eq, bounds = [], [], [], [], []
    for j in range(K):
        bounds += [(0, d1), (0, d2), (0, d3)]
    def row(): return [0.0]*nv
    bi = 0
    for j, slot in enumerate(seq):
        i1, i2, i3 = 3*j, 3*j+1, 3*j+2
        if slot[0] == 'I':
            t = slot[1]
            if t >= 1:
                br = branches[bi]; bi += 1
                if br == 'A':
                    r = row(); r[i1] = -r1/d1; r[i2] = -r2/d2
                    A_ub.append(r); b_ub.append(-r1)
                    r = row(); r[i1] = r[i2] = r[i3] = -1.0
                    A_ub.append(r); b_ub.append(-(t*c + r1 + EPS))
                else:
                    r = row(); r[i1] = -c/d1; r[i2] = -c/d2; r[i3] = -1.0
                    A_ub.append(r); b_ub.append(-(t*c + EPS))
        else:
            lim = (c if slot[1]=='thin' else d2) - EPS
            r = row(); r[i1] = r[i2] = r[i3] = 1.0
            A_ub.append(r); b_ub.append(lim)
    for ci in range(3):
        d = (d1, d2, d3)[ci]
        sup = d if not sin else 0.0
        for j in range(K):
            if seq[j][0] == 'I':
                r = row()
                for jj in range(j+1):
                    if seq[jj][0]=='I': r[3*jj+ci] += 1.0
                for jj in range(j):
                    if seq[jj][0]=='O': r[3*jj+ci] -= 1.0
                A_ub.append(r); b_ub.append(sup)
            else:
                r = row()
                for jj in range(j+1):
                    if seq[jj][0]=='O': r[3*jj+ci] += 1.0
                for jj in range(j):
                    if seq[jj][0]=='I': r[3*jj+ci] -= 1.0
                A_ub.append(r); b_ub.append(d - sup)  # s-in: exits get inside fresh d_i
        r = row()
        for jj in range(K):
            r[3*jj+ci] = 1.0 if seq[jj][0]=='I' else -1.0
        rhs = (-d*(0 if tin[ci] else 1)) if sin else (d*(1 if tin[ci] else 0))
        A_eq.append(r); b_eq.append(rhs)
    res = linprog(c=[0.0]*nv, A_ub=np.array(A_ub), b_ub=np.array(b_ub),
                  A_eq=np.array(A_eq), b_eq=np.array(b_eq), bounds=bounds,
                  method='highs')
    return res if res.status == 0 else None

def msum(vals, total, maxlen):
    out = []
    def rec(cur, rem, mn):
        if rem == 0: out.append(tuple(cur)); return
        if len(cur) >= maxlen: return
        for v in vals:
            if v <= mn and v <= rem: rec(cur+[v], rem-v, v)
    rec([], total, max(vals)); return out

def main():
    hits = 0; tried = 0
    for (d1, d2, d3) in [(5,5,3),(7,7,4),(9,9,5),(12,11,11),(7,6,4),(9,8,5)]:
        for sin in (False, True):
            for tin in itertools.product((True,False), repeat=3):
                b = 2*(1 if sin else 0) - (1 if tin[0] else 0) - (1 if tin[1] else 0)
                if sin and not all(tin):
                    pass  # allowed
                for nthin in range(0, 3):
                    for nmid in range(0, 5):
                        K_ex = nthin + nmid
                        if K_ex == 0: continue
                        St = K_ex + 2 - b
                        if St <= 0 or St > 12: continue
                        for tm in msum([1,2,3], St, 4):
                            for nf in (0, 1):
                                ins = [('I', t) for t in tm] + [('I', 0)]*nf
                                exs = [('O','thin')]*nthin + [('O','mid')]*nmid
                                K = len(ins) + K_ex
                                if K > 9: continue
                                for pos in itertools.combinations(range(K), K_ex):
                                    if (not sin) and 0 in pos: continue
                                    if sin and 0 not in pos: continue
                                    seq = []; ii = 0; oi = 0
                                    for p in range(K):
                                        if p in pos: seq.append(exs[oi]); oi += 1
                                        else: seq.append(ins[ii]); ii += 1
                                    nA = sum(1 for t in tm)
                                    for br in itertools.product('AB', repeat=len(tm)):
                                        tried += 1
                                        r = solve(float(d1), float(d2), float(d3), seq, br, sin, tin)
                                        if r is not None:
                                            hits += 1
                                            print("DEFICIT-2 FEASIBLE!", (d1,d2,d3), sin, tin, seq, br, flush=True)
    print(f"tried {tried} LPs, deficit-2 hits: {hits}")
    if hits == 0:
        print("no deficit-2 configuration exists at these sizes -> supports the deficit-1 lemma")

if __name__ == '__main__':
    main()
