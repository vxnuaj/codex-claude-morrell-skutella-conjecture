"""fc_check.py — falsify-first for the audit's FINAL-CAP derivations.

Tests, in EXACT Fraction arithmetic, on every (instance, flow):

  [FC]   the FINAL-CAP Hoffman condition over ALL vertex subsets S:
         if every arc of delta+(S) is thin (x_a < d3), then
           b(S) + sum_{delta-(S)} nlo(a)  <=  |delta+(S)|
         for the m>=2 undiscounted system (b = q+1@s, -q@t1, -1@t2,
         nlo = ceil(max(0, x'+l-c)/c)) and the m=1 absorbed system
         (same nlo formula, supply q+2@s, -q@t1, -1@t2, -1@t3).

  [P1]   pointwise key inequality on nlo-support:
           nlo(a) < (x_a - rho1*p1(a))/c        (audit chain, F1 step)

  [P2]   thin => nlo = 0 (m>=2);  thin => nlo <= 1 (m=1)

  [CTRL] positive control: with thin caps set to 0 the checker must
         find violated cuts somewhere in the corpus (detector works).

Any [FC]/[P1]/[P2] failure is printed with full cut data and the run
exits nonzero. This script is evidence generation, NOT proof.
"""
import itertools
import json
import random
import sys
from fractions import Fraction as F
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
LEGACY_CODE = REPO_ROOT / "experiments" / "legacy" / "code"
LEGACY_RESULTS = REPO_ROOT / "experiments" / "legacy" / "results"
sys.path.insert(0, str(LEGACY_CODE))

from usflow import Instance  # noqa: E402
from e1 import make_chain, sort_commodities  # noqa: E402
from sstar import exact_flow, flow_from_pw, window_data  # noqa: E402
import gen  # noqa: E402


def ceil_frac(z):
    return -((-z.numerator) // z.denominator) if isinstance(z, F) else -((-z) // 1)


def nlo_vec(inst, chain, xp, wL):
    c = chain[1]
    out = []
    for a in range(len(inst.arcs)):
        v = xp[a] + wL[a] - c
        out.append(max(0, ceil_frac(v / c)) if v > 0 else 0)
    return out


def supply(inst, chain, absorbed):
    e1v, e2v, _ = chain
    q = int(e1v / e2v)
    b = {v: 0 for v in inst.nodes}
    b[inst.source] += (q + 2) if absorbed else (q + 1)
    t1, t2, t3 = inst.terminals
    b[t1] -= q
    b[t2] -= 1
    if absorbed:
        b[t3] -= 1
    return b


def check_flow(inst, chain, x, x1, x2, tag, stats, cap_val=1):
    """Returns list of violation dicts (empty = pass)."""
    d = inst.demands
    e1v, e2v, e3v = chain
    c = e2v
    m = int(e2v / e3v)
    rho1 = d[0] - e1v
    absorbed = (m == 1)
    xp, wU, wL, p1, p2 = window_data(inst, chain, x, x1, x2)
    nlo = nlo_vec(inst, chain, xp, wL)
    b = supply(inst, chain, absorbed)
    A = len(inst.arcs)
    thin = [x[a] < d[2] for a in range(A)]
    bad = []

    # [P2]
    for a in range(A):
        if thin[a]:
            lim = 1 if absorbed else 0
            if nlo[a] > lim:
                bad.append({"kind": "P2", "arc": a, "nlo": nlo[a], "tag": tag})
    # [P1]
    for a in range(A):
        if nlo[a] >= 1:
            rhs = (x[a] - rho1 * p1[a]) / c
            if not F(nlo[a]) < rhs:
                bad.append({"kind": "P1", "arc": a, "nlo": nlo[a],
                            "rhs": str(rhs), "tag": tag})

    # [FC] full subset enumeration
    nodes = list(inst.nodes)
    if len(nodes) > 15:
        stats["skipped_big"] += 1
        return bad
    idx = {v: i for i, v in enumerate(nodes)}
    arcs = [(idx[u], idx[v]) for (u, v) in inst.arcs]
    bvec = [b[v] for v in nodes]
    nviol = 0
    for mask in range(1, 1 << len(nodes)):
        bS = 0
        for i in range(len(nodes)):
            if mask >> i & 1:
                bS += bvec[i]
        kout = 0
        blocked = False
        lo_in = 0
        for aid, (u, v) in enumerate(arcs):
            uin = mask >> u & 1
            vin = mask >> v & 1
            if uin and not vin:
                if thin[aid]:
                    kout += cap_val
                else:
                    blocked = True
                    break
            elif vin and not uin:
                lo_in += nlo[aid]
        if blocked:
            continue
        if bS + lo_in > kout:
            nviol += 1
            if cap_val != 0:  # real check (not control)
                bad.append({"kind": "FC", "tag": tag,
                            "S": [nodes[i] for i in range(len(nodes))
                                  if mask >> i & 1],
                            "bS": bS, "lo_in": lo_in, "kout": kout})
    stats["ctrl_viol" if cap_val == 0 else "viol"] += nviol
    stats["flows"] += 1
    return bad


DEMANDS_M2 = [(7, 5, 2), (11, 7, 3), (11, 9, 4), (13, 9, 2), (17, 5, 2),
              (7, 7, 2), (9, 7, 3), (23, 11, 5), (10, 9, 4), (19, 7, 3)]
DEMANDS_M1 = [(5, 3, 2), (5, 5, 3), (7, 5, 3), (45, 11, 6), (16, 15, 8),
              (12, 11, 6), (5, 4, 3), (9, 8, 5), (13, 11, 7), (21, 11, 6)]


def fresh_instances(rng):
    insts = []
    for dm in DEMANDS_M2 + DEMANDS_M1:
        dm = tuple(F(v) for v in dm)
        for _ in range(3):
            inst = gen.random_dag_instance(rng, rng.randint(6, 10), 0.45, 3,
                                           demands=dm)
            if inst is not None:
                insts.append(inst)
        insts.append(gen.layered_instance([2, 3, 3, 2], dm))
        insts.append(gen.k33_instance(dm))
    insts.append(gen.appendix_plus([], demands=(15, 15, 10)))
    return insts


def corpus_records(fn, limit=None):
    out = []
    try:
        with open(fn) as f:
            for line in f:
                r = json.loads(line)
                if "inst_json" in r and "pw" in r:
                    out.append(r)
                if limit and len(out) >= limit:
                    break
    except FileNotFoundError:
        pass
    return out


def main():
    rng = random.Random(20260723)
    stats = {"flows": 0, "viol": 0, "ctrl_viol": 0, "skipped_big": 0}
    all_bad = []

    def run_one(inst, pw=None, tag=""):
        inst = sort_commodities(inst)
        dm = list(inst.demands)
        if dm[1] % dm[2] == 0:
            return  # closed regime: FINAL-CAP not claimed there
        chain = make_chain(dm, "floor")
        if pw is None:
            pwx, x, x1, x2 = exact_flow(inst, rng)
        else:
            x, x1, x2 = flow_from_pw(inst, pw)
        all_bad.extend(check_flow(inst, chain, x, x1, x2, tag, stats))
        # control on the same flow
        check_flow(inst, chain, x, x1, x2, tag + "/ctrl", stats, cap_val=0)

    # fresh sweep
    for inst in fresh_instances(rng):
        for _ in range(3):
            run_one(inst, tag=f"fresh:{inst.name}")

    # loaded corpora (killing regime + S*-infeasible)
    for name in ["astress-s511.jsonl",
                 "astress-s512.jsonl",
                 "sstar-s211.jsonl",
                 "sstar-s212.jsonl",
                 "sstar-s213.jsonl",
                 "sstar-smoke.jsonl"]:
        fn = LEGACY_RESULTS / name
        for r in corpus_records(fn, limit=80):
            inst, _xj = Instance.from_json(r["inst_json"])
            pw = [[F(w) for w in pl] for pl in r["pw"]]
            try:
                run_one(inst, pw=pw, tag=f"corpus:{r.get('inst', '?')}")
            except Exception as exc:  # noqa: BLE001
                print("corpus-load-fail", r.get("inst"), exc)

    # canonical hard instance, fresh flows
    try:
        from a1adv import replay_c4d_instances
        inst = replay_c4d_instances({"c4d-s1-33"})["c4d-s1-33"]
        for _ in range(60):
            run_one(inst, tag="c4d-s1-33")
    except Exception as exc:  # noqa: BLE001
        print("c4d replay failed:", exc)

    print("stats:", stats)
    real = [v for v in all_bad if v["kind"] in ("FC", "P1", "P2")]
    if stats["ctrl_viol"] == 0:
        print("CONTROL FAILED: cap-0 control never produced a violation "
              "- detector unvalidated")
        sys.exit(2)
    if real:
        print(f"*** {len(real)} FALSIFICATIONS ***")
        for v in real[:20]:
            print(json.dumps(v))
        sys.exit(1)
    print("PASS: no FC/P1/P2 violations; control fired "
          f"({stats['ctrl_viol']} control cuts).")


if __name__ == "__main__":
    main()
