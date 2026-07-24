"""S*/S** measurement apparatus (falsify-first program for S**).

Rebuilds, as durable code, the S* tester that previously ran inline
(HANDOFF SS1: "S* is FALSE - 230 of 1,200 flows"), and adds the
measurement harness for the S** proof program:

  For each flow where S* fails (no (g, P3) meets the Theorem-F windows
  on all arcs), extract the EXACT Hoffman certificates (the spade-cuts)
  for every P3, then run the unbeaten t5 rule instrumented to expose its
  winning internals (z, g, P3, P2, P1), and classify every
  window-violating arc of the winning leaf by its neutralization
  mechanism:
    upper-violator: not in P1 cap P2  (sharing)   vs  slack (no damage anyway)
    lower-violator: in P2             (sharing)   vs  slack
  plus the geometry: where the violating arcs and the winning peels sit
  relative to each violated Hoffman cut.

Everything decision-grade is fractions.Fraction; floats only inside the
MILP searches (whose outputs are exactified and re-verified).

Modes:
  python3 sstar.py corpus <seed> <n_instances> <out.jsonl>
  python3 sstar.py hard <out.jsonl>       (canonical c4d-s1-33 flows)
  python3 sstar.py controls               (positive/negative controls)
  python3 sstar.py tally <in.jsonl ...>
"""
import itertools
import json
import math
import random
import sys
from fractions import Fraction

import numpy as np
from scipy import sparse

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance, _solve_milp_highspy
from e1 import make_chain, sort_commodities, DEMANDS
from t1tree import peel_path
from t5rule import steered_round, all_paths_in_support
import gen

F = Fraction


# ------------------------------------------------------------------
# exact flow machinery
# ------------------------------------------------------------------

def exact_flow(inst, rng):
    """Random fractional flow with EXACT Fraction path weights.
    Returns (pw, x, x1, x2): pw[i] = list of weights over paths()[i]."""
    paths = inst.paths()
    A = len(inst.arcs)
    d = inst.demands
    pw = []
    x = [F(0)] * A
    xi = [[F(0)] * A for _ in range(3)]
    for i, pl in enumerate(paths):
        while True:
            u = [F(rng.random() ** 2).limit_denominator(10 ** 6) for _ in pl]
            s = sum(u)
            if s > 0:
                break
        w = [v * d[i] / s for v in u]
        pw.append(w)
        for pid, p in enumerate(pl):
            for a in p:
                x[a] += w[pid]
                xi[i][a] += w[pid]
    return pw, x, xi[0], xi[1]


def flow_from_pw(inst, pw):
    paths = inst.paths()
    A = len(inst.arcs)
    x = [F(0)] * A
    xi = [[F(0)] * A for _ in range(3)]
    for i, pl in enumerate(paths):
        for pid, p in enumerate(pl):
            for a in p:
                x[a] += pw[i][pid]
                xi[i][a] += pw[i][pid]
    return x, xi[0], xi[1]


def window_data(inst, chain, x, x1, x2):
    """Exact x', w(a), l(a), p1, p2 (floor chain, rho3 = 0)."""
    e1v, e2v, e3v = chain
    d = inst.demands
    r1, r2 = d[0] - e1v, d[1] - e2v
    A = len(inst.arcs)
    p1 = [x1[a] / d[0] for a in range(A)]
    p2 = [x2[a] / d[1] for a in range(A)]
    xp = [(e1v / d[0]) * x1[a] + (e2v / d[1]) * x2[a]
          + (x[a] - x1[a] - x2[a]) for a in range(A)]
    wU = [max(F(0), r2 * (1 - p2[a]) - r1 * p1[a]) for a in range(A)]
    wL = [max(F(0), r2 * p2[a] - r1 * (1 - p1[a])) for a in range(A)]
    return xp, wU, wL, p1, p2


# ------------------------------------------------------------------
# S* feasibility: exact Hoffman + float-LP cross-check
# ------------------------------------------------------------------

def sstar_nbounds(inst, chain, xp, wU, wL, P3):
    """Integer bounds for n_a = g_a/e2 under the S* window for path P3.
    Returns (nlo, nhi) lists, or per-arc None marker via nlo>nhi."""
    e1v, e2v, e3v = chain
    A = len(inst.arcs)
    inP3 = [False] * A
    for a in P3:
        inP3[a] = True
    nlo, nhi = [], []
    for a in range(A):
        base = xp[a] - (e3v if inP3[a] else 0)
        lo_g = max(F(0), base + wL[a] - e2v)
        up_g = base + e2v - wU[a]
        nlo.append(math.ceil(lo_g / e2v))
        nhi.append(math.floor(up_g / e2v))
    return nlo, nhi


def node_supply(inst, chain):
    """b(v) = required net outflow in e2-units for demands (e1@t1, e2@t2)."""
    e1v, e2v, _ = chain
    q = int(e1v / e2v)
    b = {}
    b[inst.source] = b.get(inst.source, 0) + q + 1
    t1, t2 = inst.terminals[0], inst.terminals[1]
    b[t1] = b.get(t1, 0) - q
    b[t2] = b.get(t2, 0) - 1
    return b


def hoffman_violations(inst, nlo, nhi, b, cap_list=64):
    """All violated Hoffman cuts: subsets S with
    b(S) > sum_{a in delta+(S)} nhi - sum_{a in delta-(S)} nlo.
    Exact integer arithmetic; returns list of (node_tuple, deficit)."""
    nodes = list(inst.nodes)
    idx = {v: i for i, v in enumerate(nodes)}
    n = len(nodes)
    arcm = [(1 << idx[u], 1 << idx[v]) for (u, v) in inst.arcs]
    bv = [b.get(v, 0) for v in nodes]
    viol = []
    for S in range(1, (1 << n) - 1):
        bS = 0
        for i in range(n):
            if S >> i & 1:
                bS += bv[i]
        cap = 0
        for a, (mu, mv) in enumerate(arcm):
            if (S & mu) and not (S & mv):
                cap += nhi[a]
            elif (S & mv) and not (S & mu):
                cap -= nlo[a]
        if bS > cap:
            viol.append((tuple(nodes[i] for i in range(n) if S >> i & 1),
                         bS - cap, S))
            if len(viol) >= cap_list:
                break
    return viol


def lp_feasible(inst, chain, nlo, nhi, b):
    """Float LP cross-check of the box-transshipment feasibility."""
    A = len(inst.arcs)
    V = list(inst.nodes)
    rows, lbs, ubs = [], [], []
    data, ri, ci = [], [], []
    for r, v in enumerate(V):
        for a, (u, w) in enumerate(inst.arcs):
            if u == v:
                ri.append(r); ci.append(a); data.append(1.0)
            if w == v:
                ri.append(r); ci.append(a); data.append(-1.0)
        lbs.append(float(b.get(v, 0)))
        ubs.append(float(b.get(v, 0)))
    Amat = sparse.csr_matrix((data, (ri, ci)), shape=(len(V), A))
    st, xv, _ = _solve_milp_highspy(
        np.zeros(A), Amat, lbs, ubs,
        np.array(nlo, dtype=float), np.array(nhi, dtype=float),
        np.zeros(A), 10.0)
    return st == "optimal"


def sstar_test(inst, chain, x, x1, x2, want_cuts=True):
    """Exact S* decision for one flow. Returns dict with per-P3 detail."""
    xp, wU, wL, p1, p2 = window_data(inst, chain, x, x1, x2)
    b = node_supply(inst, chain)
    paths3 = inst.paths()[2]
    per_p3 = []
    feasible = False
    mismatch = 0
    for pid, P3 in enumerate(paths3):
        nlo, nhi = sstar_nbounds(inst, chain, xp, wU, wL, P3)
        empty = [a for a in range(len(nlo)) if nlo[a] > nhi[a]]
        if empty:
            per_p3.append({"p3": pid, "feasible": False,
                           "empty_arcs": empty})
            continue
        viol = hoffman_violations(inst, nlo, nhi, b) if want_cuts else \
            hoffman_violations(inst, nlo, nhi, b, cap_list=1)
        feas = (len(viol) == 0)
        lpf = lp_feasible(inst, chain, nlo, nhi, b)
        if lpf != feas:
            mismatch += 1
        per_p3.append({"p3": pid, "feasible": feas,
                       "n_cuts": len(viol),
                       "min_deficit": min((d for _, d, _ in viol),
                                          default=None),
                       "cuts": [{"nodes": [str(v) for v in nt],
                                 "deficit": d, "mask": m}
                                for nt, d, m in viol[:8]]})
        feasible = feasible or feas
    return {"sstar_feasible": feasible, "n_p3": len(paths3),
            "lp_hoffman_mismatch": mismatch, "per_p3": per_p3,
            "windows": (xp, wU, wL, p1, p2), "supply": b}


# ------------------------------------------------------------------
# instrumented t5 (returns internals)
# ------------------------------------------------------------------

def t5_run_full(inst, chain, x, x1, x2, rng):
    """t5rule pipeline, float search, returning ('ok', dict) with
    z, g, P1, P2, P3 -- or ('fail', why)."""
    e1v, e2v, e3v = [float(v) for v in chain]
    d = [float(v) for v in inst.demands]
    rho1, rho2 = d[0] - e1v, d[1] - e2v
    A = len(inst.arcs)
    x_f = [float(v) for v in x]
    x1f = [float(v) for v in x1]
    x2f = [float(v) for v in x2]
    p1 = [x1f[a] / d[0] for a in range(A)]
    p2 = [x2f[a] / d[1] for a in range(A)]
    wU = [max(0.0, rho2 * (1 - p2[a]) - rho1 * p1[a]) for a in range(A)]
    wL = [max(0.0, rho2 * p2[a] - rho1 * (1 - p1[a])) for a in range(A)]
    cost = [wU[a] - wL[a] for a in range(A)]
    xpf = [0.0] * A
    for a in range(A):
        xpf[a] = (e1v / d[0]) * x1f[a] + (e2v / d[1]) * x2f[a] + \
                 (x_f[a] - x1f[a] - x2f[a])
    t1, t2, t3 = inst.terminals
    dem = {}
    for t, dd in zip(inst.terminals, (e1v, e2v, e3v)):
        dem[t] = dem.get(t, 0.0) + dd
    z = steered_round(inst, xpf, e3v, dem, cost, rng)
    if z is None:
        return ("fail", "zA")
    for p3try in range(6):
        P3 = peel_path(inst, z, t3, e3v, rng)
        if P3 is None:
            return ("fail", "P3")
        z3 = list(z)
        for a in P3:
            z3[a] -= e3v
        dem2 = {}
        for t, dd in ((t1, e1v), (t2, e2v)):
            dem2[t] = dem2.get(t, 0.0) + dd
        g = steered_round(inst, z3, e2v, dem2, cost, rng)
        if g is None:
            continue
        P2s = all_paths_in_support(inst, g, t2, e2v)
        for P2 in P2s:
            h = list(g)
            for a in P2:
                h[a] -= e2v
            if min(h) < -1e-9:
                continue
            P1s = all_paths_in_support(inst, h, t1, 1e-12)
            for P1 in P1s:
                ok_forced = all((abs(h[a] - e1v) > 1e-9) or (a in P1)
                                for a in range(A))
                if not ok_forced:
                    continue
                y = [0.0] * A
                for i, p in enumerate((P1, P2, P3)):
                    for a in p:
                        y[a] += d[i]
                if all(abs(y[a] - x_f[a]) <= d[0] + 1e-9 for a in range(A)):
                    return ("ok", {"z": z, "g": g,
                                   "P1": P1, "P2": P2, "P3": P3})
    return ("fail", "exhausted")


def exactify_grid(vals, grid):
    """Float multiples of grid -> exact Fractions (nearest multiple)."""
    return [grid * round(v / float(grid)) for v in vals]


def measure_winner(inst, chain, x, x1, x2, sres, t5res):
    """Classify the winning leaf's window violations + cut geometry."""
    e1v, e2v, e3v = chain
    d = inst.demands
    A = len(inst.arcs)
    xp, wU, wL, p1, p2 = sres["windows"]
    g = exactify_grid(t5res["g"], e2v)
    P1, P2, P3 = t5res["P1"], t5res["P2"], t5res["P3"]
    inP = [set(), set(), set()]
    for i, p in enumerate((P1, P2, P3)):
        inP[i] = set(p)
    # exact final-goodness (weak ineq) -- must hold; float check passed
    y = [F(0)] * A
    for i, p in enumerate((P1, P2, P3)):
        for a in p:
            y[a] += d[i]
    assert all(abs(y[a] - x[a]) <= d[0] for a in range(A)), \
        "winner not exactly final-good -- investigate"
    sigma = [g[a] + (e3v if a in inP[2] else 0) - xp[a] for a in range(A)]
    up_viol = [a for a in range(A) if sigma[a] > e2v - wU[a]]
    low_viol = [a for a in range(A) if sigma[a] < wL[a] - e2v]
    def cls_up(a):
        return "sharing" if not (a in inP[0] and a in inP[1]) else "slack"
    def cls_low(a):
        return "sharing" if a in inP[1] else "slack"
    # cut geometry for the winner's P3 (exact windows, same nbounds)
    nlo, nhi = sstar_nbounds(inst, chain, xp, wU, wL, P3)
    b = node_supply(inst, chain)
    empty = [a for a in range(A) if nlo[a] > nhi[a]]
    cuts = [] if empty else hoffman_violations(inst, nlo, nhi, b)
    nodes = list(inst.nodes)
    idx = {v: i for i, v in enumerate(nodes)}
    def cut_side(mask, a):
        u, v = inst.arcs[a]
        mu, mv = 1 << idx[u], 1 << idx[v]
        if (mask & mu) and not (mask & mv):
            return "out"
        if (mask & mv) and not (mask & mu):
            return "in"
        return None
    cut_geo = []
    for nt, deficit, mask in cuts[:8]:
        cg = {"deficit": deficit,
              "viol_arcs_out": [a for a in up_viol + low_viol
                                if cut_side(mask, a) == "out"],
              "viol_arcs_in": [a for a in up_viol + low_viol
                               if cut_side(mask, a) == "in"],
              "P1_cross": [a for a in P1 if cut_side(mask, a)],
              "P2_cross": [a for a in P2 if cut_side(mask, a)],
              "P3_cross": [a for a in P3 if cut_side(mask, a)]}
        cut_geo.append(cg)
    return {
        "winner_p3_window_feasible": (not empty) and len(cuts) == 0,
        "winner_p3_empty_arcs": empty,
        "winner_p3_n_cuts": len(cuts),
        "n_up_viol": len(up_viol), "n_low_viol": len(low_viol),
        "up_viol": [{"a": a, "cls": cls_up(a),
                     "S": sorted(i + 1 for i in range(3) if a in inP[i]),
                     "sigma": str(sigma[a]), "w": str(wU[a]),
                     "margin": str(sigma[a] - (e2v - wU[a]))}
                    for a in up_viol],
        "low_viol": [{"a": a, "cls": cls_low(a),
                      "S": sorted(i + 1 for i in range(3) if a in inP[i]),
                      "sigma": str(sigma[a]), "l": str(wL[a]),
                      "margin": str((wL[a] - e2v) - sigma[a])}
                     for a in low_viol],
        "cut_geometry": cut_geo,
        "P1": list(P1), "P2": list(P2), "P3": list(P3),
        "g": [str(v) for v in g],
    }


# ------------------------------------------------------------------
# drivers
# ------------------------------------------------------------------

def process_flow(inst, chain, pw, x, x1, x2, rng, rec):
    sres = sstar_test(inst, chain, x, x1, x2)
    rec["sstar_feasible"] = sres["sstar_feasible"]
    rec["lp_hoffman_mismatch"] = sres["lp_hoffman_mismatch"]
    rec["n_p3"] = sres["n_p3"]
    if not sres["sstar_feasible"]:
        rec["per_p3"] = sres["per_p3"]
        st, t5res = t5_run_full(inst, chain, x, x1, x2, rng)
        rec["t5_status"] = st
        if st == "ok":
            rec["measure"] = measure_winner(inst, chain, x, x1, x2,
                                            sres, t5res)
    return rec


def corpus_main(seed, n_inst, outfn):
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = n_infeas = n_flows = mism = 0
    while made < n_inst:
        dp = rng.choice(DEMANDS)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0:
            continue
        inst = gen.random_dag_instance(rng, rng.randint(5, 9),
                                       rng.uniform(0.3, 0.75), 3,
                                       demands=dp,
                                       name=f"ss-s{seed}-{made}")
        if inst is None:
            continue
        try:
            inst.paths(max_paths_per_commodity=25)
        except RuntimeError:
            continue
        if inst.n_routings() > 6000 or len(set(inst.terminals)) < 3:
            continue
        inst = sort_commodities(inst)
        chain = make_chain(list(inst.demands), "floor")
        made += 1
        for trial in range(3):
            pw, x, x1, x2 = exact_flow(inst, rng)
            n_flows += 1
            rec = {"inst": inst.name,
                   "demands": [str(v) for v in inst.demands],
                   "chain": [str(v) for v in chain],
                   "trial": trial,
                   "pw": [[str(w) for w in wl] for wl in pw],
                   "inst_json": inst.to_json()}
            rec = process_flow(inst, chain, pw, x, x1, x2, rng, rec)
            n_infeas += (not rec["sstar_feasible"])
            mism += rec["lp_hoffman_mismatch"]
            if not rec["sstar_feasible"]:
                out.write(json.dumps(rec) + "\n")
                out.flush()
        if made % 25 == 0:
            print(f"[{made}] flows={n_flows} sstar-infeasible={n_infeas} "
                  f"lp/hoffman-mismatch={mism}", flush=True)
    out.write(json.dumps({"event": "done", "instances": made,
                          "flows": n_flows, "sstar_infeasible": n_infeas,
                          "mismatch": mism}) + "\n")
    print(f"DONE {made} inst / {n_flows} flows: "
          f"S* infeasible on {n_infeas} ({100*n_infeas/max(1,n_flows):.1f}%), "
          f"LP/Hoffman mismatches {mism}")


def hard_main(outfn):
    """The 8 canonical c4d-s1-33 damage-optimized flows, exactified."""
    from a1adv import replay_c4d_instances
    from c4direct import lp_max_damage
    rng = random.Random(0)
    recs = [json.loads(l) for l in open("../results/c4direct.jsonl")
            if '"c4d-s1-33"' in l and '"exact"' in l]
    recs = [r for r in recs if r.get("exact")]
    insts = replay_c4d_instances({"c4d-s1-33"})
    inst = sort_commodities(insts["c4d-s1-33"])
    chain = make_chain(list(inst.demands), "floor")
    paths = inst.paths()
    out = open(outfn, "a")
    seen = set()
    n = 0
    for rec0 in recs:
        key = tuple(rec0["exact"]["x"])
        if key in seen:
            continue
        seen.add(key)
        r2 = lp_max_damage(inst, chain,
                           tuple(tuple(p) for p in rec0["routing"]),
                           rec0["arc"], rec0["side"])
        if r2 is None or r2[0] <= 1e-6:
            continue
        _, fv, f_index = r2
        # exactify path weights, renormalize per commodity
        pw = [[F(0)] * len(pl) for pl in paths]
        for (i, pid), idx2 in f_index.items():
            pw[i][pid] = F(max(fv[idx2], 0.0)).limit_denominator(10 ** 9)
        for i in range(3):
            s = sum(pw[i])
            pw[i] = [w * inst.demands[i] / s for w in pw[i]]
        x, x1, x2 = flow_from_pw(inst, pw)
        rec = {"inst": inst.name, "flow_id": n,
               "demands": [str(v) for v in inst.demands],
               "chain": [str(v) for v in chain],
               "pw": [[str(w) for w in wl] for wl in pw]}
        rec = process_flow(inst, chain, pw, x, x1, x2, rng, rec)
        out.write(json.dumps(rec) + "\n")
        print(f"hard flow {n}: sstar_feasible={rec['sstar_feasible']} "
              f"t5={rec.get('t5_status', '-')}", flush=True)
        n += 1
        if n >= 8:
            break


def controls_main():
    """(1) rho2=0 chain -> S* must ALWAYS be feasible (MS4 grid rounding).
    (2) planted zero-width windows -> tester must detect infeasibility,
        LP and Hoffman must agree on every (flow, P3)."""
    rng = random.Random(99)
    n_chain = n_chain_ok = n_plant = n_plant_infeas = mism = 0
    made = 0
    while made < 15:
        dp = rng.choice([(4, 2, 1), (6, 3, 1), (8, 4, 2), (9, 3, 1)])
        inst = gen.random_dag_instance(rng, rng.randint(5, 8),
                                       rng.uniform(0.35, 0.7), 3,
                                       demands=dp, name=f"ctl-{made}")
        if inst is None:
            continue
        try:
            inst.paths(max_paths_per_commodity=20)
        except RuntimeError:
            continue
        if len(set(inst.terminals)) < 3:
            continue
        inst = sort_commodities(inst)
        chain = make_chain(list(inst.demands), "floor")
        assert inst.demands[1] - chain[1] == 0, "control needs rho2 = 0"
        made += 1
        for _ in range(2):
            pw, x, x1, x2 = exact_flow(inst, rng)
            sres = sstar_test(inst, chain, x, x1, x2, want_cuts=False)
            n_chain += 1
            n_chain_ok += sres["sstar_feasible"]
            mism += sres["lp_hoffman_mismatch"]
            # planted control: force window width 0 by w = l = e2
            xp, wU, wL, p1, p2 = sres["windows"]
            e2v = chain[1]
            wU2 = [e2v] * len(wU)
            wL2 = [e2v] * len(wL)
            b = node_supply(inst, chain)
            plant_feas = False
            for P3 in inst.paths()[2]:
                nlo, nhi = sstar_nbounds(inst, chain, xp, wU2, wL2, P3)
                if any(nlo[a] > nhi[a] for a in range(len(nlo))):
                    continue
                viol = hoffman_violations(inst, nlo, nhi, b, cap_list=1)
                lpf = lp_feasible(inst, chain, nlo, nhi, b)
                if (len(viol) == 0) != lpf:
                    mism += 1
                if not viol:
                    plant_feas = True
                    break
            n_plant += 1
            n_plant_infeas += (not plant_feas)
    print(f"control 1 (rho2=0 chain): S* feasible {n_chain_ok}/{n_chain} "
          f"(must be {n_chain}/{n_chain})")
    print(f"control 2 (planted zero-width): infeasible detected "
          f"{n_plant_infeas}/{n_plant} (expect most)")
    print(f"LP/Hoffman mismatches: {mism} (must be 0)")
    ok = (n_chain_ok == n_chain) and (n_plant_infeas > n_plant // 2) \
        and mism == 0
    print("CONTROLS PASS" if ok else "CONTROLS FAIL")


def tally_main(files):
    n = n_ok = 0
    up_share = up_slack = low_share = low_slack = 0
    winner_feas = 0
    cutstats = []
    both = 0
    for fn in files:
        for line in open(fn):
            r = json.loads(line)
            if r.get("event") == "done" or r.get("sstar_feasible", True):
                continue
            n += 1
            if r.get("t5_status") != "ok":
                print(f"  !! t5 FAILED on {r['inst']} trial "
                      f"{r.get('trial')} -- potential S** counterexample")
                continue
            n_ok += 1
            m = r["measure"]
            winner_feas += m["winner_p3_window_feasible"]
            for v in m["up_viol"]:
                if v["cls"] == "sharing":
                    up_share += 1
                else:
                    up_slack += 1
            for v in m["low_viol"]:
                if v["cls"] == "sharing":
                    low_share += 1
                else:
                    low_slack += 1
            if m["n_up_viol"] and m["n_low_viol"]:
                both += 1
            for cg in m["cut_geometry"]:
                cutstats.append((cg["deficit"], len(cg["viol_arcs_out"]),
                                 len(cg["viol_arcs_in"]),
                                 len(cg["P2_cross"]), len(cg["P1_cross"])))
    print(f"S*-infeasible flows: {n}; t5 ok on {n_ok} "
          f"(failures above, if any)")
    print(f"winner's P3 window-system feasible anyway: {winner_feas}/{n_ok}")
    print(f"upper violations: {up_share} neutralized by sharing "
          f"(not P1capP2), {up_slack} by slack only")
    print(f"lower violations: {low_share} neutralized by sharing "
          f"(in P2), {low_slack} by slack only")
    print(f"flows with BOTH up and low violations: {both}")
    if cutstats:
        import statistics
        print(f"winner-P3 violated cuts: {len(cutstats)}; deficits: "
              f"max {max(c[0] for c in cutstats)}, "
              f"mean {statistics.mean(c[0] for c in cutstats):.2f}")


def main():
    mode = sys.argv[1]
    if mode == "corpus":
        corpus_main(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif mode == "hard":
        hard_main(sys.argv[2])
    elif mode == "controls":
        controls_main()
    elif mode == "tally":
        tally_main(sys.argv[2:])
    else:
        raise SystemExit(f"unknown mode {mode}")


if __name__ == "__main__":
    main()
