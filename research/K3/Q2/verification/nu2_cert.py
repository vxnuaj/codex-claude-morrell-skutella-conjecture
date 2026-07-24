"""nu2_cert.py — exact-arithmetic certification of a deficit-2 hit
from nu2.py (the Q2.1 falsify-first gate for PC2's deficit-1 lemma).

Takes the reported configuration, re-solves the float LP to get a
point, rationalizes it, then verifies EVERY constraint of the ordered
nu-system in fractions.Fraction with genuinely strict inequalities
(no epsilon). Positive control: perturbing the certificate to violate
an entry bound must be caught.

Hit being certified (from task bzbhon55m):
  (d1,d2,d3) = (9,8,5)  ->  c=5, rho1=4, rho2=3, m=1, q=1
  s not in S; t1,t2 not in S; t3 in S       => b(S) = 0
  word: I3(A) Omid I1(B) Omid I1(B) Omid I1(B) Omid
  Sum t = 6, exits u = 4, deficit = 6 - 4 - 0 = 2.
"""
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog

D1, D2, D3 = 9, 8, 5
C, R1, R2 = F(5), F(4), F(3)
SEQ = [('I', 3), ('O', 'mid'), ('I', 1), ('O', 'mid'),
       ('I', 1), ('O', 'mid'), ('I', 1), ('O', 'mid')]
BR = ('A', 'B', 'B', 'B')
TIN = (False, False, True)   # t3 in S
SIN = False

def float_point():
    """Re-solve the float LP from nu2.py for this configuration."""
    import importlib.util, pathlib
    spec = importlib.util.spec_from_file_location(
        "nu2", pathlib.Path(__file__).parent / "nu2.py")
    nu2 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(nu2)
    r = nu2.solve(float(D1), float(D2), float(D3), SEQ, BR, SIN, TIN)
    assert r is not None, "float LP infeasible?!"
    return r.x

def check(xs, verbose=True):
    """xs: list of (x1,x2,x3) Fractions per slot. Returns list of
    constraint-check tuples (name, ok)."""
    d = (F(D1), F(D2), F(D3))
    out = []
    def rec(name, ok):
        out.append((name, ok))
        if verbose and not ok:
            print("  VIOLATED:", name)
    bi = 0
    for j, slot in enumerate(SEQ):
        x1, x2, x3 = xs[j]
        for ci, v in enumerate((x1, x2, x3)):
            rec(f"slot{j} 0<=x{ci+1}<=d{ci+1}", 0 <= v <= d[ci])
        if slot[0] == 'I':
            t = slot[1]
            if t >= 1:
                br = BR[bi]; bi += 1
                if br == 'A':
                    rec(f"slot{j} A-row (r1/d1)x1+(r2/d2)x2 >= r1",
                        R1 * x1 / d[0] + R2 * x2 / d[1] >= R1)
                    rec(f"slot{j} A-mass > t*c+r1 = {t*C+R1}",
                        x1 + x2 + x3 > t * C + R1)
                else:
                    rec(f"slot{j} B-row (c/d1)x1+(c/d2)x2+x3 > t*c = {t*C}",
                        C * x1 / d[0] + C * x2 / d[1] + x3 > t * C)
        else:
            lim = C if slot[1] == 'thin' else C + R2
            rec(f"slot{j} exit mass < {lim}", x1 + x2 + x3 < lim)
    # prefix rows (s not in S: outside stock of commodity i starts at d_i)
    for ci in range(3):
        sup = d[ci] if not SIN else F(0)
        for j in range(len(SEQ)):
            if SEQ[j][0] == 'I':
                pin = sum(xs[jj][ci] for jj in range(j + 1) if SEQ[jj][0] == 'I')
                pout = sum(xs[jj][ci] for jj in range(j) if SEQ[jj][0] == 'O')
                rec(f"prefix-in c{ci+1} slot{j}", pin - pout <= sup)
            else:
                pout = sum(xs[jj][ci] for jj in range(j + 1) if SEQ[jj][0] == 'O')
                pin = sum(xs[jj][ci] for jj in range(j) if SEQ[jj][0] == 'I')
                rec(f"prefix-out c{ci+1} slot{j}", pout - pin <= d[ci] - sup)
    # conservation
    for ci in range(3):
        net = sum(xs[j][ci] * (1 if SEQ[j][0] == 'I' else -1)
                  for j in range(len(SEQ)))
        rhs = d[ci] if (not SIN and TIN[ci]) else F(0)
        rec(f"conservation c{ci+1}: net = {rhs}", net == rhs)
    return out

def main():
    fx = float_point()
    K = len(SEQ)
    # rationalize
    xs = [tuple(F(fx[3 * j + i]).limit_denominator(10**6) for i in range(3))
          for j in range(K)]
    print("rationalized point:")
    for j, v in enumerate(xs):
        print(f"  slot {j} {SEQ[j]}: ({v[0]}, {v[1]}, {v[2]})")
    res = check(xs)
    bad = [n for n, ok in res if not ok]
    print(f"\n{len(res)} constraints checked, {len(bad)} violated")
    if bad:
        print("rationalized float point fails strict checks; "
              "attempting interior nudge...")
        # push strict constraints into the interior by re-solving with a
        # bigger epsilon, then re-rationalize
        import importlib.util, pathlib
        spec = importlib.util.spec_from_file_location(
            "nu2", pathlib.Path(__file__).parent / "nu2.py")
        nu2 = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(nu2)
        nu2.EPS = 0.25
        r = nu2.solve(float(D1), float(D2), float(D3), SEQ, BR, SIN, TIN)
        assert r is not None, "LP with fat epsilon infeasible"
        xs = [tuple(F(r.x[3 * j + i]).limit_denominator(10**4)
                    for i in range(3)) for j in range(K)]
        print("fat-eps rationalized point:")
        for j, v in enumerate(xs):
            print(f"  slot {j} {SEQ[j]}: ({v[0]}, {v[1]}, {v[2]})")
        res = check(xs)
        bad = [n for n, ok in res if not ok]
        print(f"{len(res)} constraints checked, {len(bad)} violated")
    if not bad:
        print("\nEXACT CERTIFICATE: deficit-2 configuration is feasible "
              "in the ordered nu-system (all constraints hold in "
              "Fraction arithmetic, strict where required).")
        # positive control: break an entry bound and confirm detection
        broken = [list(v) for v in xs]
        broken[0][0] = F(0); broken[0][1] = F(0); broken[0][2] = F(1)
        ctrl = check([tuple(v) for v in broken], verbose=False)
        nbad = sum(1 for _, ok in ctrl if not ok)
        assert nbad > 0, "positive control FAILED - checker is blind"
        print(f"positive control: corrupted point violates {nbad} "
              f"constraints -> checker is live.")
        # save
        import json, pathlib
        rec = {"kind": "nu-system-deficit2-exact",
               "d": [D1, D2, D3], "c": 5, "rho1": 4, "rho2": 3,
               "sin": SIN, "tin": list(TIN),
               "seq": [list(s) for s in SEQ], "branches": list(BR),
               "deficit": 2,
               "point": [[str(v) for v in row] for row in xs]}
        p = (
            pathlib.Path(__file__).resolve().parents[1]
            / "certificates"
            / "nu2-deficit2-cert.jsonl"
        )
        with open(p, "w") as f:
            f.write(json.dumps(rec) + "\n")
        print("saved:", p)
    else:
        print("\nNO exact certificate obtained; hit remains float-only "
              "evidence.")

if __name__ == '__main__':
    main()
