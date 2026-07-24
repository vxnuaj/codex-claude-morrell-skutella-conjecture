"""Core library for the Morell-Skutella Conjecture 1 investigation.

Conjecture 1 (Morell & Skutella): for every fractional flow x on a finite
single-source DAG with terminals t_1..t_k and demands d_1..d_k, there is an
unsplittable flow y (one s-t_i path per commodity) with
    x_a - d_max <= y_a <= x_a + d_max   for every arc a.

This module provides:
  * Instance representation (DAG, source, terminals, demands) with support
    for parallel arcs and repeated terminal vertices.
  * Exhaustive path enumeration and EXACT (fractions.Fraction) verification
    of whether a given fractional flow admits a routing within the two-sided
    bounds -- the certificate-grade checker.
  * A float MILP "adversary" (scipy HiGHS) that searches over all fractional
    flows (optionally also over demand vectors) for one defeating every
    routing, via cutting planes over routings.  Outcomes:
      - t* <= 0: certifies (numerically) Conjecture 1 holds on the instance
        for ALL fractional flows;
      - t* > 0 : candidate counterexample, which is then rationalized and
        re-verified exactly by exhaustive enumeration.
"""

from __future__ import annotations

import itertools
import json
from dataclasses import dataclass, field
from fractions import Fraction
from typing import Optional, Sequence

import numpy as np
from scipy import sparse
from scipy.optimize import milp, LinearConstraint, Bounds

try:
    import highspy
    _HAVE_HIGHSPY = True
except ImportError:  # pragma: no cover
    _HAVE_HIGHSPY = False


def _solve_milp_highspy(c, A_csr, row_lb, row_ub, col_lb, col_ub,
                        integrality, time_limit,
                        objective_bound=None, objective_target=None):
    """Direct HiGHS MILP solve with explicit tolerances (works around the
    scipy/HiGHS 'Solve error at tolerance boundary' failure mode).

    Optional sign-based early termination (rigor-preserving):
      objective_bound  B: stop once the DUAL bound of the minimization
        reaches >= B.  Since the dual bound is a valid lower bound on the
        optimum of min c'x, stopping proves  opt >= B  -- for our use
        (c = -t) this proves t* <= -B without solving to optimality.
      objective_target T: stop at the first incumbent with c'x <= T
        (a feasible solution witnessing t >= -T); the incumbent is returned.
    Returns (status, x): status in {'optimal','bound','target','fail'};
    x is None for 'bound'/'fail'."""
    h = highspy.Highs()
    h.setOptionValue("output_flag", False)
    h.setOptionValue("time_limit", float(time_limit))
    h.setOptionValue("primal_feasibility_tolerance", 1e-6)
    h.setOptionValue("mip_feasibility_tolerance", 1e-6)
    h.setOptionValue("mip_rel_gap", 1e-6)
    if objective_bound is not None:
        h.setOptionValue("objective_bound", float(objective_bound))
    if objective_target is not None:
        h.setOptionValue("objective_target", float(objective_target))
    lp = highspy.HighsLp()
    n = len(c)
    lp.num_col_ = n
    lp.num_row_ = A_csr.shape[0]
    lp.col_cost_ = np.asarray(c, dtype=float)
    lp.col_lower_ = np.asarray(col_lb, dtype=float)
    lp.col_upper_ = np.asarray(col_ub, dtype=float)
    lp.row_lower_ = np.asarray(row_lb, dtype=float)
    lp.row_upper_ = np.asarray(row_ub, dtype=float)
    A_csc = A_csr.tocsc()
    lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
    lp.a_matrix_.start_ = A_csc.indptr.astype(np.int32)
    lp.a_matrix_.index_ = A_csc.indices.astype(np.int32)
    lp.a_matrix_.value_ = A_csc.data.astype(float)
    lp.integrality_ = [highspy.HighsVarType.kInteger if ig else
                       highspy.HighsVarType.kContinuous for ig in integrality]
    h.passModel(lp)
    h.run()
    status = h.getModelStatus()
    if status == highspy.HighsModelStatus.kOptimal:
        return "optimal", np.array(h.getSolution().col_value), None
    if status == highspy.HighsModelStatus.kObjectiveBound:
        return "bound", None, None
    if status == highspy.HighsModelStatus.kObjectiveTarget:
        return "target", np.array(h.getSolution().col_value), None
    if status == highspy.HighsModelStatus.kInfeasible:
        return "infeasible", None, None
    if status == highspy.HighsModelStatus.kTimeLimit:
        # salvage: the dual bound at timeout is still a valid lower bound
        # on min c'x (hence -dual_bound upper-bounds t* for c = -t), and a
        # feasible incumbent, if any, is still a genuine solution.
        info = h.getInfo()
        xv = None
        if int(info.primal_solution_status) == 2:  # kSolutionStatusFeasible
            xv = np.array(h.getSolution().col_value)
        return "timeout", xv, float(info.mip_dual_bound)
    return "fail", None, None


# --------------------------------------------------------------------------
# Instance
# --------------------------------------------------------------------------

@dataclass
class Instance:
    """Single-source unsplittable-flow instance on a DAG.

    arcs: list of (u, v) pairs; parallel arcs allowed (distinguished by index).
    terminals: list of vertices (repeats allowed); demands: same length.
    """
    nodes: list
    arcs: list                      # list[(u, v)]
    source: object
    terminals: list
    demands: list                   # list[Fraction | int]
    name: str = "instance"
    _paths: Optional[list] = field(default=None, repr=False)

    def __post_init__(self):
        self.demands = [Fraction(d) for d in self.demands]
        assert all(d > 0 for d in self.demands), "demands must be positive"
        self._check_dag()

    # -- basic structure ----------------------------------------------------
    def _check_dag(self):
        order = self.topo_order()
        pos = {v: i for i, v in enumerate(order)}
        for (u, v) in self.arcs:
            assert pos[u] < pos[v], f"arc {(u, v)} violates acyclicity"

    def topo_order(self):
        indeg = {v: 0 for v in self.nodes}
        for (_, v) in self.arcs:
            indeg[v] += 1
        stack = [v for v in self.nodes if indeg[v] == 0]
        order = []
        out = {v: [] for v in self.nodes}
        for (u, v) in self.arcs:
            out[u].append(v)
        while stack:
            v = stack.pop()
            order.append(v)
            for w in out[v]:
                indeg[w] -= 1
                if indeg[w] == 0:
                    stack.append(w)
        assert len(order) == len(self.nodes), "graph has a directed cycle"
        return order

    @property
    def k(self):
        return len(self.terminals)

    @property
    def dmax(self):
        return max(self.demands)

    @property
    def total_demand(self):
        return sum(self.demands)

    # -- path enumeration ----------------------------------------------------
    def paths(self, max_paths_per_commodity=None):
        """List (per commodity) of all s->t_i paths, each a tuple of arc ids."""
        if self._paths is not None:
            return self._paths
        out = {v: [] for v in self.nodes}
        for idx, (u, v) in enumerate(self.arcs):
            out[u].append((idx, v))
        all_paths = []
        for i, t in enumerate(self.terminals):
            found = []
            stack = [(self.source, ())]
            while stack:
                v, pref = stack.pop()
                if v == t:
                    found.append(pref)
                    if max_paths_per_commodity and len(found) > max_paths_per_commodity:
                        raise RuntimeError(
                            f"commodity {i}: >{max_paths_per_commodity} paths")
                    # note: t may still have outgoing arcs, but an s-t_i path
                    # ends at t_i; continuing past t is a different walk that
                    # never returns to t (DAG), so stop here.
                    continue
                for (idx, w) in out[v]:
                    stack.append((w, pref + (idx,)))
            if not found:
                raise RuntimeError(f"terminal {t} unreachable from source")
            all_paths.append(found)
        self._paths = all_paths
        return all_paths

    def n_routings(self):
        n = 1
        for pl in self.paths():
            n *= len(pl)
        return n

    # -- serialization --------------------------------------------------------
    def to_json(self, x=None):
        d = {
            "name": self.name,
            "nodes": [str(v) for v in self.nodes],
            "arcs": [[str(u), str(v)] for (u, v) in self.arcs],
            "source": str(self.source),
            "terminals": [str(t) for t in self.terminals],
            "demands": [str(dd) for dd in self.demands],
        }
        if x is not None:
            d["x"] = [str(Fraction(xx)) for xx in x]
        return json.dumps(d, indent=1)

    @staticmethod
    def from_json(s):
        d = json.loads(s)
        inst = Instance(
            nodes=d["nodes"],
            arcs=[tuple(a) for a in d["arcs"]],
            source=d["source"],
            terminals=d["terminals"],
            demands=[Fraction(x) for x in d["demands"]],
            name=d.get("name", "instance"),
        )
        x = [Fraction(v) for v in d["x"]] if "x" in d else None
        return inst, x


# --------------------------------------------------------------------------
# Exact verification (Fraction arithmetic throughout)
# --------------------------------------------------------------------------

def routing_loads(inst: Instance, routing: Sequence[tuple]):
    """Aggregate unsplittable loads y for a routing (one path-tuple per i)."""
    y = [Fraction(0)] * len(inst.arcs)
    for i, path in enumerate(routing):
        for a in path:
            y[a] += inst.demands[i]
    return y


def check_flow_conservation(inst: Instance, x: Sequence[Fraction]) -> bool:
    """Exact check that x is a feasible fractional flow (aggregate form).

    NOTE: on a single-source DAG, aggregate conservation with the correct
    demands at terminals is equivalent to the existence of a commodity
    decomposition (flow decomposition + greedy commodity assignment works
    because every unit of flow ends at some terminal).  We additionally
    require x >= 0.
    """
    if any(xx < 0 for xx in x):
        return False
    excess = {v: Fraction(0) for v in inst.nodes}
    for idx, (u, v) in enumerate(inst.arcs):
        excess[u] -= x[idx]
        excess[v] += x[idx]
    target = {v: Fraction(0) for v in inst.nodes}
    target[inst.source] -= inst.total_demand
    for t, d in zip(inst.terminals, inst.demands):
        target[t] += d
    return excess == target


def min_max_violation(inst: Instance, x, max_routings=2_000_000,
                      return_routing=False):
    """Exact min over ALL routings of the max two-sided-bound violation.

    violation(r) = max_a max(y_a - x_a - dmax, x_a - y_a - dmax).
    Conjecture 1 holds for (inst, x) iff the returned value is <= 0.
    """
    x = [Fraction(v) for v in x]
    dmax = inst.dmax
    paths = inst.paths()
    if inst.n_routings() > max_routings:
        raise RuntimeError(f"too many routings: {inst.n_routings()}")
    best = None
    best_r = None
    for routing in itertools.product(*paths):
        y = routing_loads(inst, routing)
        viol = max(max(yy - xx - dmax, xx - yy - dmax)
                   for yy, xx in zip(y, x))
        if best is None or viol < best:
            best, best_r = viol, routing
            if best <= 0 and not return_routing:
                # early exit: a satisfying routing exists
                break
    return (best, best_r) if return_routing else best


# --------------------------------------------------------------------------
# MILP adversary (float, HiGHS) with routing cutting planes
# --------------------------------------------------------------------------

def _routing_arc_sets(inst, routing):
    """For each arc: set of commodities using it under `routing`."""
    S = [[] for _ in inst.arcs]
    for i, path in enumerate(routing):
        for a in path:
            S[a].append(i)
    return S


class Adversary:
    """Searches for x (and optionally demands) defeating every routing.

    variable_demands=False: demands fixed (from inst).  dmax = max demand.
    variable_demands=True : demands are variables in [dmin_frac, 1] with
        demand of commodity `fixed_max_i` pinned to 1 (so dmax = 1).

    Solves  max t  s.t.  for every routing r in the working set R', some arc
    violates one of the two bounds by >= t; grows R' by exact best-response
    enumeration until convergence.  Positive certified t => candidate
    counterexample (must then be verified exactly).
    """

    def __init__(self, inst: Instance, variable_demands=False, fixed_max_i=0,
                 dmin_frac=0.05):
        self.inst = inst
        self.paths = inst.paths()
        self.k = inst.k
        self.var_d = variable_demands
        self.fixed_max_i = fixed_max_i
        self.dmin_frac = dmin_frac
        # variable layout: f vars, then d vars (if var_d), then t, then z's
        self.f_index = {}
        n = 0
        for i, pl in enumerate(self.paths):
            for p_id in range(len(pl)):
                self.f_index[(i, p_id)] = n
                n += 1
        self.nf = n
        if self.var_d:
            self.d_off = n
            n += self.k
        self.t_idx = n
        n += 1
        self.n_static = n
        if self.var_d:
            self.dmax_val = 1.0
            self.demand_ub = float(self.k)  # x_a <= k, y_a <= k
        else:
            self.dmax_val = float(inst.dmax)
            self.demand_ub = float(inst.total_demand)
        self.M = 2 * self.demand_ub + 2 * self.dmax_val + 2
        # arc -> commodities that can possibly use it (for pruning / caps)
        self.arc_commods = [set() for _ in inst.arcs]
        for i, pl in enumerate(self.paths):
            for p in pl:
                for a in p:
                    self.arc_commods[a].add(i)

    # -- helpers -------------------------------------------------------------
    def x_expr(self, a):
        """(cols, coefs) of x_a in terms of f variables."""
        cols = []
        for i, pl in enumerate(self.paths):
            for p_id, p in enumerate(pl):
                if a in p:
                    cols.append(self.f_index[(i, p_id)])
        return cols

    def cap(self, a):
        """Upper bound on x_a."""
        if self.var_d:
            return float(len(self.arc_commods[a]))
        return float(sum(self.inst.demands[i] for i in self.arc_commods[a]))

    def y_val_or_expr(self, S_a):
        """Load y_a for commodity set S_a: float if fixed demands, else
        (cols, coefs) over d variables."""
        if not self.var_d:
            return float(sum(self.inst.demands[i] for i in S_a))
        return [self.d_off + i for i in S_a]

    def routing_options(self, routing):
        """Violation options (a, side, S_a) that can have positive value."""
        S = _routing_arc_sets(self.inst, routing)
        opts = []
        for a in range(len(self.inst.arcs)):
            if self.var_d:
                y_hi = float(len(S[a]))           # max possible y_a
                y_lo = 1.0 if self.fixed_max_i in S[a] else 0.0
            else:
                y_hi = y_lo = float(sum(self.inst.demands[i] for i in S[a]))
            # '+' option value y_a - x_a - dmax <= y_hi - dmax (x_a >= 0)
            if y_hi > self.dmax_val + 1e-12:
                opts.append((a, +1, S[a]))
            # '-' option value x_a - y_a - dmax <= cap(a) - y_lo - dmax
            if self.cap(a) - y_lo > self.dmax_val + 1e-12:
                opts.append((a, -1, S[a]))
        return opts

    # -- MILP build & solve ----------------------------------------------------
    def solve(self, routings, time_limit=120.0, mip_rel_gap=1e-6,
              tol=1e-7, lp_screen=True, sign_stop=True):
        """max t s.t. every routing in `routings` violates by >= t.

        Rigor-preserving accelerations (defaults on):
          lp_screen: first solve the LP relaxation; its optimum upper-bounds
            the MILP optimum, so t_LP <= tol already certifies t* <= tol.
          sign_stop: terminate the MILP as soon as either (a) the dual bound
            proves t* <= tol (valid upper bound => 'holds'), or (b) an
            incumbent with t >= 1e-5 exists (enough to run best-response).
        """
        rows_A, rows_lb, rows_ub = [], [], []
        n = self.n_static
        z_cols_per_routing = []
        all_opts = []
        for r_id, routing in enumerate(routings):
            opts = self.routing_options(routing)
            if not opts:
                # this routing can never violate positively for any x:
                # instance is SAFE outright
                return {"status": "safe_routing", "routing": routing}
            z_cols = list(range(n, n + len(opts)))
            n += len(opts)
            z_cols_per_routing.append(z_cols)
            all_opts.append(opts)

        nvar = n
        A_rows = []

        def add_row(cols, coefs, lb, ub):
            A_rows.append((cols, coefs, lb, ub))

        # demand / path-flow coupling: sum_p f_{i,p} = d_i
        for i, pl in enumerate(self.paths):
            cols = [self.f_index[(i, p)] for p in range(len(pl))]
            coefs = [1.0] * len(cols)
            if self.var_d:
                cols = cols + [self.d_off + i]
                coefs = coefs + [-1.0]
                add_row(cols, coefs, 0.0, 0.0)
            else:
                d = float(self.inst.demands[i])
                add_row(cols, coefs, d, d)

        # violation-option indicator constraints
        for r_id, routing in enumerate(routings):
            opts = all_opts[r_id]
            z_cols = z_cols_per_routing[r_id]
            for (a, side, S_a), zc in zip(opts, z_cols):
                xc = self.x_expr(a)
                # value = side*(y_a - x_a) - dmax  (side=+1: y-x-dmax;
                # side=-1: x-y-dmax).  Enforce value >= t - M(1-z), i.e.
                #   t + M z + side*x_a - side*y_a <= M - dmax
                # Arc-specific M: with z=0 the constraint must be vacuous:
                #   t <= demand_ub and side*(x_a - y_a) <= cap(a) (side=+1,
                #   y>=0) resp. <= y_hi (side=-1, x>=0), so
                #   M = demand_ub + dmax + (cap(a) | y_hi) + 1 suffices.
                if self.var_d:
                    y_hi = float(len(S_a))
                else:
                    y_hi = float(sum(self.inst.demands[i] for i in S_a))
                slack = self.cap(a) if side > 0 else y_hi
                M = self.demand_ub + self.dmax_val + slack + 1.0
                cols = {}
                for c in xc:
                    cols[c] = cols.get(c, 0.0) + float(side)
                yv = self.y_val_or_expr(S_a)
                rhs = M - self.dmax_val
                if self.var_d:
                    for c in yv:
                        cols[c] = cols.get(c, 0.0) - float(side)
                else:
                    rhs += float(side) * yv  # move constant y to RHS
                cols[self.t_idx] = cols.get(self.t_idx, 0.0) + 1.0
                cols[zc] = cols.get(zc, 0.0) + M
                cc = sorted(cols)
                add_row(cc, [cols[c] for c in cc], -np.inf, rhs)
            # exactly one option active
            add_row(z_cols, [1.0] * len(z_cols), 1.0, 1.0)

        # assemble sparse matrix
        data, ri, ci, lbs, ubs = [], [], [], [], []
        for r, (cols, coefs, lb, ub) in enumerate(A_rows):
            for c, co in zip(cols, coefs):
                ri.append(r)
                ci.append(c)
                data.append(co)
            lbs.append(lb)
            ubs.append(ub)
        A = sparse.csr_matrix((data, (ri, ci)), shape=(len(A_rows), nvar))

        lb = np.zeros(nvar)
        ub = np.full(nvar, np.inf)
        # f bounds
        ub[: self.nf] = self.demand_ub
        if self.var_d:
            for i in range(self.k):
                lb[self.d_off + i] = self.dmin_frac
                ub[self.d_off + i] = 1.0
            lb[self.d_off + self.fixed_max_i] = 1.0
            ub[self.d_off + self.fixed_max_i] = 1.0
        lb[self.t_idx] = -(self.demand_ub + 2 * self.dmax_val + 1)
        ub[self.t_idx] = self.demand_ub
        # z binary
        integrality = np.zeros(nvar)
        for zcs in z_cols_per_routing:
            for zc in zcs:
                integrality[zc] = 1
                ub[zc] = 1.0

        c = np.zeros(nvar)
        c[self.t_idx] = -1.0  # maximize t

        xv = None
        if _HAVE_HIGHSPY:
            if lp_screen:
                st, xl, _db = _solve_milp_highspy(
                    c, A, lbs, ubs, lb, ub, np.zeros(nvar), time_limit,
                    objective_bound=(-tol if sign_stop else None))
                if st == "bound" or (st == "optimal" and
                                     xl[self.t_idx] <= tol):
                    # LP relaxation optimum upper-bounds the MILP optimum
                    return {"status": "ok", "lp_screen": True,
                            "t": float(xl[self.t_idx]) if xl is not None
                            else tol, "f": {}, "d": [float(dd) for dd in
                                                     self.inst.demands]
                            if not self.var_d else None}
            # target-stop only on SUBSTANTIAL violations (2% of dmax):
            # weak incumbents would otherwise trigger extra cutting rounds
            st, xv, dual_bound = _solve_milp_highspy(
                c, A, lbs, ubs, lb, ub, integrality, time_limit,
                objective_bound=(-tol if sign_stop else None),
                objective_target=(-0.02 * self.dmax_val
                                  if sign_stop else None))
            if st == "bound":
                # dual bound proved t* <= tol without full optimization
                return {"status": "ok", "bound_stop": True, "t": tol,
                        "f": {}, "d": [float(dd) for dd in
                                       self.inst.demands]
                        if not self.var_d else None}
            if st == "timeout":
                # -dual_bound is a valid upper bound on t* even at timeout
                if dual_bound is not None and -dual_bound <= tol:
                    return {"status": "ok", "bound_stop": True, "t": tol,
                            "f": {}, "d": [float(dd) for dd in
                                           self.inst.demands]
                            if not self.var_d else None}
                # a good incumbent is still usable for best-response
                if xv is not None and xv[self.t_idx] > 0.02 * self.dmax_val:
                    pass  # fall through to normal extraction below
                else:
                    return {"status": "solver_timeout",
                            "message": "time limit; dual bound "
                                       f"{-dual_bound if dual_bound is not None else float('nan'):.4g}"}
            if st == "fail":
                xv = None
        if xv is None:
            res = milp(c=c, constraints=LinearConstraint(A, lbs, ubs),
                       bounds=Bounds(lb, ub), integrality=integrality,
                       options={"time_limit": time_limit,
                                "mip_rel_gap": mip_rel_gap})
            if res.status != 0 or res.x is None:
                # HiGHS presolve occasionally errors; retry without
                res = milp(c=c, constraints=LinearConstraint(A, lbs, ubs),
                           bounds=Bounds(lb, ub), integrality=integrality,
                           options={"time_limit": time_limit,
                                    "presolve": False,
                                    "mip_rel_gap": mip_rel_gap})
            if res.status != 0 or res.x is None:
                return {"status": "solver_" + str(res.status),
                        "message": res.message}
            xv = res.x
        f = {key: xv[idx] for key, idx in self.f_index.items()}
        d = ([xv[self.d_off + i] for i in range(self.k)]
             if self.var_d else [float(dd) for dd in self.inst.demands])
        return {"status": "ok", "t": xv[self.t_idx], "f": f, "d": d}

    # -- exact best response ---------------------------------------------------
    def _path_mats(self):
        """Per-commodity 0/1 matrices (n_paths_i x n_arcs)."""
        if not hasattr(self, "_pmats"):
            A = len(self.inst.arcs)
            mats = []
            for pl in self.paths:
                m = np.zeros((len(pl), A))
                for pid, p in enumerate(pl):
                    for a in p:
                        m[pid, a] += 1.0
                mats.append(m)
            self._pmats = mats
        return self._pmats

    def best_response(self, x_float, demands_float, block=200_000):
        """Enumerate ALL routings (vectorized); return
        (min max-violation, argmin routing)."""
        mats = self._path_mats()
        A = len(self.inst.arcs)
        dmax = self.dmax_val  # equals max demand (or 1.0 in var-d mode);
        # kept as an attribute so positive-control tests can override it
        x = np.asarray(x_float)
        # cross-sum of demand-weighted path loads
        Y = np.zeros((1, A))
        for i, m in enumerate(mats):
            mi = demands_float[i] * m
            Y = (Y[:, None, :] + mi[None, :, :]).reshape(-1, A)
        viol = np.maximum(Y - x - dmax, x - Y - dmax).max(axis=1)
        j = int(np.argmin(viol))
        # decode flat index -> per-commodity path ids (last commodity varies
        # fastest by construction of the cross-sum)
        sizes = [m.shape[0] for m in mats]
        ids = []
        for sz in reversed(sizes):
            ids.append(j % sz)
            j //= sz
        ids.reverse()
        routing = tuple(self.paths[i][pid] for i, pid in enumerate(ids))
        return float(viol.min()), routing

    # -- cutting-plane driver ----------------------------------------------------
    def run(self, max_iters=60, time_limit=120.0, seed_routings=None,
            verbose=False, tol=1e-7, wall_budget=None,
            lp_screen=True, sign_stop=True):
        """Returns dict with outcome:
          status 'holds'   : max_x min_r violation <= tol  (numeric certificate)
          status 'candidate': x found with exact-enumeration min violation > 0
                             is NOT yet established -- caller must verify
                             exactly (float says > 0).
          status 'inconclusive' / solver issues otherwise.
        """
        inst = self.inst
        routings = list(seed_routings) if seed_routings else []
        if not routings:
            # seed: greedy shortest paths (first path of each commodity)
            routings.append(tuple(pl[0] for pl in self.paths))
        history = []
        import time as _time
        t_start = _time.time()
        for it in range(max_iters):
            if wall_budget is not None and _time.time() - t_start > wall_budget:
                return {"status": "inconclusive", "reason": "wall_budget",
                        "history": history, "iters": it}
            sol = self.solve(routings, time_limit=time_limit, tol=tol,
                             lp_screen=lp_screen, sign_stop=sign_stop)
            if sol["status"] == "safe_routing":
                return {"status": "holds", "reason": "safe_routing",
                        "routing": sol["routing"], "iters": it,
                        "history": history}
            if sol["status"] != "ok":
                return {"status": "inconclusive", "reason": sol, "iters": it,
                        "history": history}
            t = sol["t"]
            history.append(t)
            if t <= tol:
                return {"status": "holds", "t": t, "iters": it,
                        "n_routings_used": len(routings), "history": history}
            # rebuild x from f
            x = [0.0] * len(inst.arcs)
            for (i, p_id), v in sol["f"].items():
                for a in self.paths[i][p_id]:
                    x[a] += v
            br_viol, br_routing = self.best_response(x, sol["d"])
            if verbose:
                print(f"  iter {it}: t={t:.6f}  best-response viol={br_viol:.6f}"
                      f"  |R'|={len(routings)}")
            if br_viol > tol:
                return {"status": "candidate", "t": t, "br_viol": br_viol,
                        "f": sol["f"], "d": sol["d"], "x": x, "iters": it,
                        "history": history}
            if br_routing in routings:
                # numerical stall: MILP believes t>tol but exact BR <= tol
                return {"status": "inconclusive", "reason": "stall",
                        "t": t, "br_viol": br_viol, "iters": it,
                        "history": history}
            routings.append(br_routing)
        return {"status": "inconclusive", "reason": "max_iters",
                "history": history}


# --------------------------------------------------------------------------
# Rationalize a float candidate and verify exactly
# --------------------------------------------------------------------------

def rationalize_and_verify(inst: Instance, f_float: dict, d_float=None,
                           max_den=10**6):
    """Turn float path-flows into exact Fractions (rescaled to meet demands),
    then run the exact exhaustive check.  If d_float given, builds a NEW
    instance with rationalized demands.  Returns (inst', x, min_viol)."""
    paths = inst.paths()
    if d_float is not None:
        demands = [Fraction(d).limit_denominator(1000) for d in d_float]
        inst = Instance(inst.nodes, inst.arcs, inst.source, inst.terminals,
                        demands, name=inst.name + "-vard")
        inst._paths = paths
    f = {}
    for i, pl in enumerate(paths):
        vals = [Fraction(max(f_float.get((i, p), 0.0), 0.0)
                         ).limit_denominator(max_den) for p in range(len(pl))]
        tot = sum(vals)
        if tot == 0:
            vals[0], tot = inst.demands[i], inst.demands[i]
        scale = inst.demands[i] / tot
        for p in range(len(pl)):
            f[(i, p)] = vals[p] * scale
    x = [Fraction(0)] * len(inst.arcs)
    for (i, p_id), v in f.items():
        for a in paths[i][p_id]:
            x[a] += v
    assert check_flow_conservation(inst, x)
    viol = min_max_violation(inst, x)
    return inst, x, viol
