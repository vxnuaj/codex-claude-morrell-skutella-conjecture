"""Experiment E1: adversarial falsification of hypothesis H-k3.

H-k3: for every k=3 instance (d1 >= d2 >= d3, d3 does not divide d2) and
every fractional flow x (with commodity decomposition x^i), some routing
that satisfies the divisible bounds
    |y^e_a - x'_a| <= e1        (demands e, rounded flow x')
also satisfies the final bounds
    |y^d_a - x_a| <= d1         (original demands d, budget d_max = d1).

H-k3 implies Conjecture 1 for k=3 (MS Theorem 4 makes the divisible-good
set nonempty).  This experiment tries to REFUTE H-k3: a cutting-plane MILP
searches for a commodity decomposition f (hence x and x') such that every
divisible-good routing violates the final bounds.

Epistemics:
  * MILP candidates are ONLY candidates; the gatekeeper is an exact
    rational-arithmetic verifier that recomputes x, x', the divisible-good
    set (weak inequalities, exactly), and the min final violation over it.
    A refutation is claimed only on exact verification.
  * The MILP's divisible-ESCAPE option uses a small margin kappa (an
    escape must clear e1 by > kappa), which can only under-approximate
    escapes; this makes candidates conservative and never manufactures
    false refutations (the exact check decides anyway).
  * Survival of H-k3 on an instance is evidence, NOT a certificate (the
    search is float and margin-limited).
  * Positive control (--control FRAC): shrink the final budget to
    FRAC*d1 < d1.  For small FRAC the shrunken hypothesis MUST fail on
    many instances; the pipeline must detect and exactly verify those
    failures.  Run this before trusting real (FRAC=1) survivals.

Chains tested per instance:
  'floor': e3=d3, e2=floor(d2/d3)*d3, e1=floor(d1/e2)*e2      (Cor. D)
  'qopt' : q in {q0, q0+1} minimizing R(q) (Cor. D')

Usage:
  python3 e1.py <seed> <n_instances> <out.jsonl> [--control FRAC] [--workers N]
"""
import itertools
import json
import os
import random
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction

import numpy as np
from scipy import sparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from usflow import Instance, _solve_milp_highspy, check_flow_conservation
import gen

F = Fraction
KAPPA = 1e-7
TOL = 1e-7

DEMANDS = [(4, 3, 2), (5, 3, 2), (5, 4, 3), (7, 5, 3), (7, 4, 3),
           (5, 5, 3), (3, 3, 2), (7, 5, 2), (8, 5, 3), (9, 7, 5),
           (7, 6, 4), (11, 7, 5), (2, 2, 3)[::-1],
           (F(9, 2), F(7, 2), F(5, 2)), (F(11, 3), F(7, 3), F(5, 3))]


def make_chain(d, kind):
    """d sorted desc (Fractions). Returns (e1, e2, e3) as Fractions."""
    d1, d2, d3 = d
    if kind == "floor":
        e3 = d3
        e2 = (d2 / d3).__floor__() * d3
        e1v = (d1 / e2).__floor__() * e2
        return (e1v, e2, e3)
    # qopt
    q0 = (d2 / d3).__floor__()
    best = None
    for q in (q0, q0 + 1):
        e3 = min(d3, d2 / q)
        e2 = q * e3
        e1v = (d1 / e2).__floor__() * e2
        R = (d2 - e2) + (d3 - e3)
        if best is None or R < best[0]:
            best = (R, (e1v, e2, e3))
    return best[1]


def sort_commodities(inst):
    """Reorder commodities by demand desc; returns new Instance."""
    order = sorted(range(inst.k), key=lambda i: -inst.demands[i])
    return Instance(inst.nodes, inst.arcs, inst.source,
                    [inst.terminals[i] for i in order],
                    [inst.demands[i] for i in order], name=inst.name)


class E1Adversary:
    """Cutting-plane MILP: find f s.t. every divisible-good routing
    violates the final bounds by >= t > 0."""

    def __init__(self, inst, chain, final_frac=1.0):
        self.inst = inst
        self.paths = inst.paths()
        self.e = [float(v) for v in chain]
        self.eF = list(chain)
        self.d = [float(v) for v in inst.demands]
        self.d1 = float(inst.demands[0])
        self.final_budget = final_frac * self.d1
        self.e1 = self.e[0]
        # f variable layout
        self.f_index = {}
        n = 0
        for i, pl in enumerate(self.paths):
            for pid in range(len(pl)):
                self.f_index[(i, pid)] = n
                n += 1
        self.nf = n
        self.t_idx = n
        self.n_static = n + 1
        # per-arc usable commodities and caps
        A = len(inst.arcs)
        self.arc_comm = [set() for _ in range(A)]
        for i, pl in enumerate(self.paths):
            for p in pl:
                for a in p:
                    self.arc_comm[a].add(i)
        self.cap_d = [sum(self.d[i] for i in self.arc_comm[a])
                      for a in range(A)]
        self.cap_e = [sum(self.e[i] for i in self.arc_comm[a])
                      for a in range(A)]
        # per-commodity path-arc mats for vectorized checks
        self._mats = []
        for pl in self.paths:
            m = np.zeros((len(pl), A))
            for pid, p in enumerate(pl):
                for a in p:
                    m[pid, a] += 1.0
            self._mats.append(m)

    def x_cols(self, a, weights):
        """(cols, coefs) of weighted load at arc a: sum_i w_i * f-load."""
        cols, coefs = [], []
        for i, pl in enumerate(self.paths):
            for pid, p in enumerate(pl):
                if a in p:
                    cols.append(self.f_index[(i, pid)])
                    coefs.append(weights[i])
        return cols, coefs

    def loads(self, routing, dem):
        A = len(self.inst.arcs)
        y = [0.0] * A
        for i, p in enumerate(routing):
            for a in p:
                y[a] += dem[i]
        return y

    def solve(self, routings, time_limit=30.0):
        A = len(self.inst.arcs)
        rows, lbs, ubs = [], [], []
        # demand rows
        for i, pl in enumerate(self.paths):
            cols = [self.f_index[(i, pid)] for pid in range(len(pl))]
            rows.append((cols, [1.0] * len(cols)))
            lbs.append(self.d[i])
            ubs.append(self.d[i])
        n = self.n_static
        zgroups = []
        opt_data = []
        wx = [1.0, 1.0, 1.0]                       # x weights
        we = [self.e[i] / self.d[i] for i in range(3)]   # x' weights
        for routing in routings:
            ye = self.loads(routing, self.e)
            yd = self.loads(routing, self.d)
            opts = []
            for a in range(A):
                # divisible-escape options (margin KAPPA)
                if ye[a] - 0.0 > self.e1 + KAPPA:            # side +
                    opts.append(("div", a, +1, ye[a]))
                if self.cap_e[a] - ye[a] > self.e1 + KAPPA:  # side -
                    opts.append(("div", a, -1, ye[a]))
                # final-violation options
                if yd[a] > self.final_budget + TOL:
                    opts.append(("fin", a, +1, yd[a]))
                if self.cap_d[a] - yd[a] > self.final_budget + TOL:
                    opts.append(("fin", a, -1, yd[a]))
            if not opts:
                return {"status": "hk3_safe_routing", "routing": routing}
            zcols = list(range(n, n + len(opts)))
            n += len(opts)
            zgroups.append(zcols)
            opt_data.append(opts)
        ntot = n
        for routing, opts, zcols in zip(routings, opt_data, zgroups):
            for (kind, a, s, yval), zc in zip(opts, zcols):
                if kind == "div":
                    # s*(ye_a - x'_a) >= e1 + KAPPA - M(1-z)
                    # => s*x'_a + M z <= s*ye_a - e1 - KAPPA + M
                    cols, coefs = self.x_cols(a, we)
                    M = self.cap_e[a] + abs(yval) + self.e1 + 2
                    rows.append((cols + [zc],
                                 [s * c for c in coefs] + [M]))
                    lbs.append(-np.inf)
                    ubs.append(s * yval - self.e1 - KAPPA + M)
                else:
                    # s*(yd_a - x_a) - budget >= t - M(1-z)
                    # => t + M z + s*x_a <= M - budget + s*yd_a
                    cols, coefs = self.x_cols(a, wx)
                    M = self.cap_d[a] + abs(yval) + \
                        self.final_budget + sum(self.d) + 2
                    rows.append((cols + [self.t_idx, zc],
                                 [s * c for c in coefs] + [1.0, M]))
                    lbs.append(-np.inf)
                    ubs.append(M - self.final_budget + s * yval)
            rows.append((zcols, [1.0] * len(zcols)))
            lbs.append(1.0)
            ubs.append(1.0)
        c = np.zeros(ntot)
        c[self.t_idx] = -1.0
        data, ri, ci = [], [], []
        for r, (cols, coefs) in enumerate(rows):
            for col, co in zip(cols, coefs):
                ri.append(r)
                ci.append(col)
                data.append(co)
        Amat = sparse.csr_matrix((data, (ri, ci)),
                                 shape=(len(rows), ntot))
        lb = np.zeros(ntot)
        ub = np.ones(ntot)
        ub[: self.nf] = sum(self.d)
        lb[self.t_idx] = -(sum(self.d) + 2 * self.d1 + 2)
        ub[self.t_idx] = sum(self.d)
        integrality = np.zeros(ntot)
        integrality[self.n_static:] = 1
        st, xv, db = _solve_milp_highspy(
            c, Amat, lbs, ubs, lb, ub, integrality, time_limit,
            objective_bound=-TOL)
        if st in ("bound", "infeasible"):
            # always feasible by construction (t at lower bound; see
            # bigadv.x_lp for the argument) => cutoff-pruning => t* <= TOL
            return {"status": "ok", "t": TOL, "f": None}
        if st == "timeout":
            if db is not None and -db <= TOL:
                return {"status": "ok", "t": TOL, "f": None}
            return {"status": "solver_timeout"}
        if st not in ("optimal", "target") or xv is None:
            return {"status": "solver_fail"}
        f = {key: xv[idx] for key, idx in self.f_index.items()}
        return {"status": "ok", "t": float(xv[self.t_idx]), "f": f}

    def best_response(self, f):
        """Exact-in-structure (float) BR: min final-violation over the
        WEAK divisible-good set. Returns (V, routing) or (None, None) if
        the divisible-good set is empty (numerically)."""
        A = len(self.inst.arcs)
        x = np.zeros(A)
        xp = np.zeros(A)
        for (i, pid), v in f.items():
            for a in self.paths[i][pid]:
                x[a] += v
                xp[a] += v * self.e[i] / self.d[i]
        Ye = np.zeros((1, A))
        Yd = np.zeros((1, A))
        for i, m in enumerate(self._mats):
            Ye = (Ye[:, None, :] + (self.e[i] * m)[None, :, :]).reshape(-1, A)
            Yd = (Yd[:, None, :] + (self.d[i] * m)[None, :, :]).reshape(-1, A)
        div_dev = np.abs(Ye - xp).max(axis=1)
        good = div_dev <= self.e1 + 1e-9
        if not good.any():
            return None, None, x
        viol = np.maximum(Yd - x - self.final_budget,
                          x - Yd - self.final_budget).max(axis=1)
        viol[~good] = np.inf
        j = int(np.argmin(viol))
        sizes = [m.shape[0] for m in self._mats]
        ids = []
        jj = j
        for sz in reversed(sizes):
            ids.append(jj % sz)
            jj //= sz
        ids.reverse()
        routing = tuple(self.paths[i][pid] for i, pid in enumerate(ids))
        return float(viol[j]), routing, x

    def run(self, max_iters=60, time_limit=25.0, wall=240.0):
        t0 = time.time()
        routings = [tuple(pl[0] for pl in self.paths)]
        for it in range(max_iters):
            if time.time() - t0 > wall:
                return {"status": "inconclusive", "why": "wall"}
            sol = self.solve(routings, time_limit=time_limit)
            if sol["status"] == "hk3_safe_routing":
                return {"status": "survives", "why": "safe_routing"}
            if sol["status"] != "ok":
                return {"status": "inconclusive", "why": sol["status"]}
            if sol["t"] <= TOL:
                return {"status": "survives", "t": sol["t"], "iters": it}
            V, br, x = self.best_response(sol["f"])
            if V is None:
                # divisible-good set numerically empty: MS4 says it cannot
                # truly be empty; treat as candidate for exact scrutiny
                return {"status": "candidate", "f": sol["f"], "t": sol["t"],
                        "note": "dg_empty_float"}
            if V > TOL:
                return {"status": "candidate", "f": sol["f"], "t": sol["t"],
                        "V": V}
            if br in routings:
                return {"status": "inconclusive", "why": "stall"}
            routings.append(br)
        return {"status": "inconclusive", "why": "iters"}


def exact_verify(inst, chain, f_float, final_frac):
    """Exact rational verification of an H-k3 refutation candidate.
    Returns dict with verdict."""
    paths = inst.paths()
    d = inst.demands
    e = list(chain)
    # rationalize f, rescale to demands exactly
    f = {}
    for i, pl in enumerate(paths):
        vals = [F(max(f_float.get((i, pid), 0.0), 0.0)
                  ).limit_denominator(10**7) for pid in range(len(pl))]
        tot = sum(vals)
        if tot == 0:
            vals[0], tot = d[i], d[i]
        for pid in range(len(pl)):
            f[(i, pid)] = vals[pid] * d[i] / tot
    A = len(inst.arcs)
    x = [F(0)] * A
    xp = [F(0)] * A
    for (i, pid), v in f.items():
        for a in paths[i][pid]:
            x[a] += v
            xp[a] += v * e[i] / d[i]
    assert check_flow_conservation(inst, x)
    budget = F(final_frac).limit_denominator(10**6) * d[0]
    e1v = e[0]
    n_dg = 0
    minviol = None
    witness = None
    for routing in itertools.product(*paths):
        ye = [F(0)] * A
        yd = [F(0)] * A
        for i, p in enumerate(routing):
            for a in p:
                ye[a] += e[i]
                yd[a] += d[i]
        if all(abs(ye[a] - xp[a]) <= e1v for a in range(A)):   # weak, exact
            n_dg += 1
            v = max(max(yd[a] - x[a] - budget, x[a] - yd[a] - budget)
                    for a in range(A))
            if minviol is None or v < minviol:
                minviol, witness = v, routing
            if v <= 0:
                return {"refuted": False, "n_dg": n_dg,
                        "minviol": str(v)}
    return {"refuted": (n_dg > 0 and minviol > 0), "n_dg": n_dg,
            "minviol": str(minviol) if minviol is not None else None,
            "x": [str(v) for v in x]}


def worker(payload):
    inst_json, chain_kind, final_frac = payload
    inst, _ = Instance.from_json(inst_json)
    inst = sort_commodities(inst)
    chain = make_chain(list(inst.demands), chain_kind)
    adv = E1Adversary(inst, chain, final_frac)
    t0 = time.time()
    res = adv.run()
    log = {"inst": inst.name, "demands": [str(x) for x in inst.demands],
           "chain": chain_kind, "final_frac": final_frac,
           "e": [str(v) for v in chain],
           "status": res["status"], "why": res.get("why"),
           "secs": round(time.time() - t0, 2)}
    if res["status"] == "candidate":
        chk = exact_verify(inst, chain, res["f"], final_frac)
        log["exact"] = chk
        if chk.get("refuted"):
            log["REFUTED"] = True
            log["inst_json"] = inst.to_json()
    return log


def main():
    seed = int(sys.argv[1])
    n_inst = int(sys.argv[2])
    outfn = sys.argv[3]
    final_frac = 1.0
    if "--control" in sys.argv:
        final_frac = float(sys.argv[sys.argv.index("--control") + 1])
    workers = 8
    if "--workers" in sys.argv:
        workers = int(sys.argv[sys.argv.index("--workers") + 1])
    rng = random.Random(seed)
    payloads = []
    made = 0
    while made < n_inst:
        dp = rng.choice(DEMANDS)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0:
            continue    # Theorem B territory; not the open regime
        inst = gen.random_dag_instance(rng, rng.randint(5, 10),
                                       rng.uniform(0.3, 0.75), 3,
                                       demands=dp,
                                       name=f"e1-s{seed}-{made}")
        if inst is None:
            continue
        try:
            inst.paths(max_paths_per_commodity=40)
        except RuntimeError:
            continue
        if inst.n_routings() > 25000:
            continue
        made += 1
        for chain_kind in ("floor", "qopt"):
            payloads.append((inst.to_json(), chain_kind, final_frac))
    print(f"E1: {len(payloads)} runs ({made} instances x 2 chains), "
          f"final_frac={final_frac}", flush=True)
    counts = {}
    refs = 0
    with open(outfn, "a") as fh, \
            ProcessPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(worker, p) for p in payloads]
        done = 0
        for fut in as_completed(futs):
            try:
                lg = fut.result()
            except Exception as exn:
                lg = {"status": "worker_error", "err": str(exn)[:200]}
            fh.write(json.dumps(lg) + "\n")
            fh.flush()
            counts[lg["status"]] = counts.get(lg["status"], 0) + 1
            if lg.get("REFUTED"):
                refs += 1
                print(f"*** H-k3 REFUTED (exact): {lg['inst']} "
                      f"chain={lg['chain']} minviol={lg['exact']['minviol']}",
                      flush=True)
            done += 1
            if done % 50 == 0:
                print(f"[{done}/{len(payloads)}] {counts} exact-refs={refs}",
                      flush=True)
    print("E1 DONE", counts, "exact_refutations:", refs, flush=True)


if __name__ == "__main__":
    main()
