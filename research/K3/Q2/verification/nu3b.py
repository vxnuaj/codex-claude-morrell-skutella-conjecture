"""nu3b.py — two follow-ups to the nu3 deficit-2 realization.

(1) PC2 decision on the nu3 ferry instance, EXACTLY: enumerate every
    s->t3 path pi; for each, exhaustive Hoffman over all cuts for the
    nu-system {div(nu)=b(2@s,-1@t1,-1@t2), nu >= (n~lo - 1_pi)+,
    nu <= 1-1_pi thin, nu <= 1 mid, inf fat}. PC2 holds on the
    instance iff some pi clears every cut. (Expect: YES via the
    weaving pi — multi-relief.)

(2) Historical floating-point deficit-3 hunt in the ordered nu-model
    (nu2.py with the violation
    count shifted to +3): does any configuration reach v0 = 3 at
    these sizes? This was a discovery gate for the "deficit <= 2"
    replacement lemma. Exact certification now lives in
    deficit_cluster_exact.py; this float hunt cannot establish an
    unbounded family.
"""
import importlib.util
import itertools
import pathlib
import sys
from fractions import Fraction as F

REPO_ROOT = pathlib.Path(__file__).resolve().parents[4]
LEGACY_CODE = REPO_ROOT / "experiments" / "legacy" / "code"
AUDIT_VERIFICATION = (
    REPO_ROOT / "audits" / "2026-07-23" / "verification"
)
VERIFICATION_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(LEGACY_CODE))
sys.path.insert(0, str(AUDIT_VERIFICATION))
sys.path.insert(0, str(VERIFICATION_DIR))

from e1 import make_chain            # noqa: E402
from sstar import window_data        # noqa: E402
from fc_check import nlo_vec         # noqa: E402
from nu3 import build                # noqa: E402


def all_paths(inst, src, dst):
    out = {v: [] for v in inst.nodes}
    for a, (u, v) in enumerate(inst.arcs):
        out[u].append((a, v))
    res = []

    def rec(v, acc):
        if v == dst:
            res.append(list(acc))
            return
        for a, w in out[v]:
            rec(w, acc + [a])
    rec(src, [])
    return res


def pc2_decide():
    inst, x1, x2, x3 = build()
    d1, d2, d3 = inst.demands
    A = len(inst.arcs)
    x = [x1[a] + x2[a] + x3[a] for a in range(A)]
    chain = make_chain([d1, d2, d3], "floor")
    xp, wU, wL, p1, p2 = window_data(inst, chain, x, x1, x2)
    nlo = nlo_vec(inst, chain, xp, wL)
    nodes = list(inst.nodes)
    idx = {v: i for i, v in enumerate(nodes)}
    arcs = [(idx[p], idx[q]) for (p, q) in inst.arcs]
    b = {v: 0 for v in inst.nodes}
    b["s"], b["t1"], b["t2"] = 2, -1, -1

    good = []
    paths = all_paths(inst, "s", "t3")
    for pi in paths:
        pset = set(pi)
        lo = [max(0, nlo[a] - (1 if a in pset else 0)) for a in range(A)]
        cap = []
        for a in range(A):
            if x[a] < d3:
                cap.append(1 - (1 if a in pset else 0))
            elif x[a] < d2:
                cap.append(1)
            else:
                cap.append(None)
        ok = True
        for mask in range(1, (1 << len(nodes)) - 1):
            bS = sum(b[v] for v in nodes if mask >> idx[v] & 1)
            lo_in, capsum, blocked = 0, 0, False
            for aid, (p, q) in enumerate(arcs):
                pin, qin = mask >> p & 1, mask >> q & 1
                if pin and not qin:
                    if cap[aid] is None:
                        blocked = True
                        break
                    capsum += cap[aid]
                elif qin and not pin:
                    lo_in += lo[aid]
            if not blocked and bS + lo_in > capsum:
                ok = False
                break
        if ok:
            good.append(pi)
    print(f"(1) PC2 on nu3-ferry: {len(paths)} s->t3 paths, "
          f"{len(good)} clear ALL cuts "
          f"-> PC2 {'HOLDS' if good else 'FAILS'} on this instance")
    if good:
        inst2 = inst
        arcs_named = [f"{u}->{v}" for (u, v) in inst2.arcs]
        print("    a relieving pi:", [arcs_named[a] for a in good[0]])
    return bool(good)


def deficit3_hunt():
    spec = importlib.util.spec_from_file_location(
        "nu2", pathlib.Path(__file__).parent / "nu2.py")
    nu2 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(nu2)
    hits = 0
    tried = 0
    for (d1, d2, d3) in [(9, 8, 5), (7, 6, 4), (12, 11, 11), (9, 9, 5),
                         (7, 7, 4), (5, 5, 3)]:
        for sin in (False, True):
            for tin in itertools.product((True, False), repeat=3):
                bb = 2 * (1 if sin else 0) - (1 if tin[0] else 0) \
                    - (1 if tin[1] else 0)
                for nthin in range(0, 3):
                    for nmid in range(0, 5):
                        K_ex = nthin + nmid
                        if K_ex == 0:
                            continue
                        St = K_ex + 3 - bb          # deficit THREE
                        if St <= 0 or St > 12:
                            continue
                        for tm in nu2.msum([1, 2, 3], St, 5):
                            for nf in (0, 1):
                                ins = [('I', t) for t in tm] \
                                    + [('I', 0)] * nf
                                exs = [('O', 'thin')] * nthin \
                                    + [('O', 'mid')] * nmid
                                K = len(ins) + K_ex
                                if K > 9:
                                    continue
                                for pos in itertools.combinations(
                                        range(K), K_ex):
                                    if (not sin) and 0 in pos:
                                        continue
                                    if sin and 0 not in pos:
                                        continue
                                    seq = []
                                    ii = oi = 0
                                    for p in range(K):
                                        if p in pos:
                                            seq.append(exs[oi]); oi += 1
                                        else:
                                            seq.append(ins[ii]); ii += 1
                                    for br in itertools.product(
                                            'AB', repeat=len(tm)):
                                        tried += 1
                                        r = nu2.solve(float(d1), float(d2),
                                                      float(d3), seq, br,
                                                      sin, tin)
                                        if r is not None:
                                            hits += 1
                                            if hits <= 5:
                                                print("    DEFICIT-3 hit:",
                                                      (d1, d2, d3), sin,
                                                      tin, seq, br)
    print(f"(2) deficit-3 OM hunt: {tried} LPs, hits: {hits}"
          + ("  -> deficit<=2 SUPPORTED at these sizes (evidence)"
             if hits == 0 else
             "  -> float candidates against deficit<=2; "
             "run deficit_cluster_exact.py for the exact certificate"))


if __name__ == "__main__":
    pc2_decide()
    deficit3_hunt()
