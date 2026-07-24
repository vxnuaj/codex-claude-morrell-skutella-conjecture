"""nu3.py — REALIZATION of the deficit-2 ordered-model certificate
(nu2/nu2_cert) as a genuine flow instance. Decides whether the PC2
deficit-1 lemma (MANUSCRIPT §15 Open (i)) is FALSE at flow level.

Construction (m=1, q=1 regime, demands (9,8,5): c=5, rho1=4, rho2=3):
commodity 3 rides ONE s->t3 path weaving across S = {v0,v2,v4,v6,t3}
four times; commodity 1 enters 8 on the trunk and drains 2 per exit;
commodity 2 ferries (7/8 out, 1/2 back in at each B-entry).

Verification is done ONLY with the audited primitives:
  window_data (sstar.py), nlo_vec + supply (fc_check.py),
plus exhaustive exact cut enumeration of the nu-system baseline
deficit v0(S) = b(S) + sum_{delta^-} n~lo - (k_t + k_m)  over ALL
2^|V| cuts, in Fraction arithmetic. Positive control included.
"""
import itertools
import json
import sys
from fractions import Fraction as F
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
LEGACY_CODE = REPO_ROOT / "experiments" / "legacy" / "code"
AUDIT_VERIFICATION = (
    REPO_ROOT / "audits" / "2026-07-23" / "verification"
)
CERTIFICATES = Path(__file__).resolve().parents[1] / "certificates"
sys.path.insert(0, str(LEGACY_CODE))
sys.path.insert(0, str(AUDIT_VERIFICATION))

from usflow import Instance          # noqa: E402
from e1 import make_chain            # noqa: E402
from sstar import window_data        # noqa: E402
from fc_check import nlo_vec         # noqa: E402

H = F(1, 2)


def build():
    nodes = ["s", "o0", "o1", "v0", "u1", "v2", "u3", "v4", "u5", "v6",
             "t3", "w7", "t1", "t2"]
    arcs = [
        ("o0", "v0"),   # 0  a0 trunk  ENTER   (8, 13/2, 5)
        ("v0", "u1"),   # 1  a1        EXIT    (2, 7/8, 5)
        ("u1", "v2"),   # 2  a2        ENTER   (0, 1/2, 5)
        ("v2", "u3"),   # 3  a3        EXIT    (2, 7/8, 5)
        ("u3", "v4"),   # 4  a4        ENTER   (0, 1/2, 5)
        ("v4", "u5"),   # 5  a5        EXIT    (2, 7/8, 5)
        ("u5", "v6"),   # 6  a6        ENTER   (0, 1/2, 5)
        ("v6", "w7"),   # 7  a7        EXIT    (2, 43/8, 0)
        # feeds / drains (all non-crossing)
        ("s", "o0"),    # 8   (8, 13/2, 5)
        ("s", "o1"),    # 9   (0, 3/2, 0)
        ("s", "t1"),    # 10  (1, 0, 0)
        ("o1", "t2"),   # 11  (0, 3/2, 0)
        ("v0", "v2"),   # 12  internal (2, 3/8, 0)
        ("v0", "v4"),   # 13  internal (2, 3/8, 0)
        ("v0", "v6"),   # 14  internal (2, 39/8, 0)
        ("v6", "t3"),   # 15  internal (0, 0, 5)
        ("u1", "t1"),   # 16  (2, 0, 0)
        ("u1", "t2"),   # 17  (0, 3/8, 0)
        ("u3", "t1"),   # 18  (2, 0, 0)
        ("u3", "t2"),   # 19  (0, 3/8, 0)
        ("u5", "t1"),   # 20  (2, 0, 0)
        ("u5", "t2"),   # 21  (0, 3/8, 0)
        ("w7", "t1"),   # 22  (2, 0, 0)
        ("w7", "t2"),   # 23  (0, 43/8, 0)
    ]
    inst = Instance(nodes=nodes, arcs=arcs, source="s",
                    terminals=["t1", "t2", "t3"],
                    demands=[F(9), F(8), F(5)], name="nu3-ferry")
    A = len(arcs)
    x1 = [F(0)] * A
    x2 = [F(0)] * A
    x3 = [F(0)] * A

    def put(i, a, b_, c_):
        x1[i], x2[i], x3[i] = F(a), F(b_), F(c_)

    put(0, 8, F(13, 2), 5)
    put(1, 2, F(7, 8), 5)
    put(2, 0, H, 5)
    put(3, 2, F(7, 8), 5)
    put(4, 0, H, 5)
    put(5, 2, F(7, 8), 5)
    put(6, 0, H, 5)
    put(7, 2, F(43, 8), 0)
    put(8, 8, F(13, 2), 5)
    put(9, 0, F(3, 2), 0)
    put(10, 1, 0, 0)
    put(11, 0, F(3, 2), 0)
    put(12, 2, F(3, 8), 0)
    put(13, 2, F(3, 8), 0)
    put(14, 2, F(39, 8), 0)
    put(15, 0, 0, 5)
    put(16, 2, 0, 0)
    put(17, 0, F(3, 8), 0)
    put(18, 2, 0, 0)
    put(19, 0, F(3, 8), 0)
    put(20, 2, 0, 0)
    put(21, 0, F(3, 8), 0)
    put(22, 2, 0, 0)
    put(23, 0, F(43, 8), 0)
    return inst, x1, x2, x3


def check_commodity_flow(inst, xi, ti, di):
    """xi is a valid s->ti flow of value di: conservation + nonneg."""
    ok = True
    for v in inst.nodes:
        net = sum(xi[a] for a, (u, _) in enumerate(inst.arcs) if u == v) \
            - sum(xi[a] for a, (_, w) in enumerate(inst.arcs) if w == v)
        want = di if v == inst.source else (-di if v == ti else F(0))
        if net != want:
            print(f"  CONSERVATION FAIL commodity->{ti} at {v}: "
                  f"net={net} want={want}")
            ok = False
    if any(v < 0 for v in xi):
        print("  NEGATIVE flow value")
        ok = False
    return ok


def nu_deficits(inst, nlo, x, d2, d3, b):
    """All cuts' baseline nu-deficit v0(S); returns (max, argmax list)."""
    nodes = list(inst.nodes)
    idx = {v: i for i, v in enumerate(nodes)}
    arcs = [(idx[p], idx[q]) for (p, q) in inst.arcs]
    best, arg = None, []
    for mask in range(1, (1 << len(nodes)) - 1):
        bS = sum(b[v] for v in nodes if mask >> idx[v] & 1)
        lo_in = 0
        cap = 0
        blocked = False
        for aid, (p, q) in enumerate(arcs):
            pin, qin = mask >> p & 1, mask >> q & 1
            if pin and not qin:                      # exit
                if x[aid] >= d2:                     # fat: cap infinite
                    blocked = True
                    break
                cap += 1                             # thin or mid: cap 1
            elif qin and not pin:                    # entry
                lo_in += nlo[aid]
        if blocked:
            continue
        v0 = bS + lo_in - cap
        if best is None or v0 > best:
            best, arg = v0, [mask]
        elif v0 == best and len(arg) < 5:
            arg.append(mask)
    return best, arg, nodes, idx


def main():
    inst, x1, x2, x3 = build()
    d1, d2, d3 = inst.demands
    A = len(inst.arcs)
    x = [x1[a] + x2[a] + x3[a] for a in range(A)]

    print("== flow validity (exact) ==")
    ok = True
    ok &= check_commodity_flow(inst, x1, "t1", d1)
    ok &= check_commodity_flow(inst, x2, "t2", d2)
    ok &= check_commodity_flow(inst, x3, "t3", d3)
    print("  x1,x2,x3 are valid commodity flows:", ok)
    if not ok:
        sys.exit(1)

    chain = make_chain([d1, d2, d3], "floor")
    e1v, e2v, e3v = chain
    q, m = int(e1v / e2v), int(e2v / e3v)
    print(f"chain e=({e1v},{e2v},{e3v}) q={q} m={m} "
          f"rho1={d1-e1v} rho2={d2-e2v}")
    assert (q, m) == (1, 1), "not the m=1,q=1 regime"
    assert d2 % d3 != 0, "must be open regime"

    xp, wU, wL, p1, p2 = window_data(inst, chain, x, x1, x2)
    nlo = nlo_vec(inst, chain, xp, wL)

    print("\n== crossing arcs of S = {v0,v2,v4,v6,t3} ==")
    S = {"v0", "v2", "v4", "v6", "t3"}
    for a, (u, v) in enumerate(inst.arcs):
        if (u in S) != (v in S):
            kind = "ENTER" if v in S else "EXIT"
            cls = ("thin" if x[a] < d3 else
                   "mid" if x[a] < d2 else "FAT")
            print(f"  a{a} {u}->{v} {kind}: x=({x1[a]},{x2[a]},{x3[a]}) "
                  f"mass={x[a]} class={cls} x'={xp[a]} l={wL[a]} "
                  f"nlo={nlo[a]}")

    # nu-system supply: 2@s, -1@t1, -1@t2 (t3 term moved into pi)
    b = {v: 0 for v in inst.nodes}
    b["s"] = 2
    b["t1"] = -1
    b["t2"] = -1

    best, arg, nodes, idx = nu_deficits(inst, nlo, x, d2, d3, b)
    print(f"\n== exhaustive nu-baseline deficit over all "
          f"{2**len(nodes)-2} cuts ==")
    print("max v0(S) =", best)
    for mk in arg:
        print("  argmax S =", sorted(v for v in nodes if mk >> idx[v] & 1))

    # positive control: zero out nlo -> max deficit must DROP below best
    z, _, _, _ = nu_deficits(inst, [0] * A, x, d2, d3, b)
    print("control (nlo:=0) max v0 =", z, "-> checker live" if z < best
          else "-> CONTROL FAILED")
    if z >= best:
        sys.exit(2)

    if best >= 2:
        print("\nDEFICIT-1 LEMMA REFUTED AT FLOW LEVEL: exact instance "
              "with baseline nu-deficit v0 =", best)
        rec = {"kind": "nu-deficit2-flow-realization",
               "inst": inst.name, "demands": [str(v) for v in inst.demands],
               "chain": [str(v) for v in chain], "q": q, "m": m,
               "nodes": inst.nodes, "arcs": [list(a) for a in inst.arcs],
               "x1": [str(v) for v in x1], "x2": [str(v) for v in x2],
               "x3": [str(v) for v in x3],
               "S": sorted(S), "v0": int(best),
               "nlo_entering": {f"{u}->{v}": int(nlo[a])
                                for a, (u, v) in enumerate(inst.arcs)
                                if v in S and u not in S},
               "proved_bound_check":
                   "v0=2 <= km+1[t3 in S]-1[s in S]=4+1-0=5 (consistent)"}
        output = CERTIFICATES / "nu3-deficit2-flow.jsonl"
        with open(output, "w") as f:
            f.write(json.dumps(rec) + "\n")
        print(f"saved: {output}")
    else:
        print("\nrealization FAILED to reach deficit 2 (max", best,
              ") — hand construction wrong or a real constraint bites; "
              "investigate which.")


if __name__ == "__main__":
    main()
