"""Cutting-plane adversary for the open Q2-09 theorem.

For a fixed DAG and demand triple, this program chooses exact-path
commodity weights adversarially.  It maximizes a common strict margin
by which every currently known Q2 path triple fails.  A Q2 MILP oracle
then either returns another feasible path triple, which is added as a
cut, or produces a numerical counterexample candidate.

The nonlinear term

    ell = max(rho2 * p2 - rho1 * (1 - p1), 0)

satisfies the exact identity

    x' + ell = max(x', total - rho1).

Thus every lower-window failure is one of two linear failures; no
piecewise-linear graph variables are needed.  Any candidate is
rationalized, all commodity-flow equations are checked in ``Fraction``
arithmetic, and all path triples are enumerated when the routing product
is within the configured exact limit.

The search is evidence only unless the exact exhaustive branch reports
``exact-counterexample``.
"""

from __future__ import annotations

import argparse
import itertools
import random
from dataclasses import dataclass
from fractions import Fraction as F

import numpy as np
from scipy import sparse

import pc2_falsifier as q2
from usflow import Instance, _solve_milp_highspy


@dataclass(frozen=True)
class FloatQ2Data:
    total: tuple[float, ...]
    commodity: tuple[tuple[float, ...], ...]
    chain: tuple[F, F, F]
    xp: tuple[float, ...]
    ell: tuple[float, ...]
    lower: tuple[int, ...] = ()


def flow_from_solution(
    inst: Instance,
    f_index: dict[tuple[int, int], int],
    solution: np.ndarray,
) -> tuple[list[list[float]], list[list[float]]]:
    """Return per-path weights and per-arc commodity flows."""
    paths = inst.paths()
    weights: list[list[float]] = []
    commodity = [[0.0] * len(inst.arcs) for _ in range(3)]
    for i, path_list in enumerate(paths):
        row = [
            max(float(solution[f_index[(i, path_id)]]), 0.0)
            for path_id in range(len(path_list))
        ]
        weights.append(row)
        for path_id, path in enumerate(path_list):
            for arc in path:
                commodity[i][arc] += row[path_id]
    return weights, commodity


def float_q2_data(
    inst: Instance, commodity: list[list[float]]
) -> FloatQ2Data:
    """Compute the Q2 expressions without rounding to lower counts."""
    d1, d2, d3 = (float(value) for value in inst.demands)
    rho1, rho2 = d1 - d3, d2 - d3
    total = tuple(
        sum(commodity[i][arc] for i in range(3))
        for arc in range(len(inst.arcs))
    )
    xp = tuple(
        d3 * commodity[0][arc] / d1
        + d3 * commodity[1][arc] / d2
        + commodity[2][arc]
        for arc in range(len(inst.arcs))
    )
    ell = tuple(
        max(
            rho2 * commodity[1][arc] / d2
            - rho1 * (1.0 - commodity[0][arc] / d1),
            0.0,
        )
        for arc in range(len(inst.arcs))
    )
    return FloatQ2Data(
        total=total,
        commodity=tuple(tuple(row) for row in commodity),
        chain=(F(inst.demands[2]),) * 3,
        xp=xp,
        ell=ell,
    )


def max_failure(
    inst: Instance,
    data: FloatQ2Data,
    routing: tuple[tuple[int, ...], ...],
) -> float:
    """Largest literal Q2 failure value for one path triple."""
    c = float(inst.demands[2])
    d2, d3 = float(inst.demands[1]), float(inst.demands[2])
    failures: list[float] = []
    for arc in range(len(inst.arcs)):
        p1, p2, p3 = (routing[i][arc] for i in range(3))
        failures.append(
            data.xp[arc] + data.ell[arc]
            - c * (p1 + p2 + p3 + 1)
        )
        if p1 and p2:
            failures.append(d2 - data.total[arc])
        if p3 and (p1 or p2):
            failures.append(d3 - data.total[arc])
    return max(failures)


class Q2Adversary:
    """Max-margin adversary with a Q2 best-response oracle."""

    def __init__(self, inst: Instance):
        self.inst = inst
        self.paths = inst.paths()
        self.arc_count = len(inst.arcs)
        self.f_index: dict[tuple[int, int], int] = {}
        column = 0
        for commodity, path_list in enumerate(self.paths):
            for path_id in range(len(path_list)):
                self.f_index[(commodity, path_id)] = column
                column += 1
        self.flow_columns = column
        self.margin_column = column
        column += 1
        self.static_columns = column

        self.arc_flow_columns: list[list[list[int]]] = [
            [[] for _ in range(self.arc_count)] for _ in range(3)
        ]
        self.path_vectors: list[np.ndarray] = []
        for commodity, path_list in enumerate(self.paths):
            vectors = np.zeros(
                (len(path_list), self.arc_count), dtype=np.int8
            )
            for path_id, path in enumerate(path_list):
                flow_column = self.f_index[(commodity, path_id)]
                for arc in path:
                    self.arc_flow_columns[commodity][arc].append(flow_column)
                    vectors[path_id, arc] = 1
            self.path_vectors.append(vectors)
        self.arc_can = [
            [
                bool(self.arc_flow_columns[commodity][arc])
                for arc in range(self.arc_count)
            ]
            for commodity in range(3)
        ]
        self.arc_must = [
            [
                len(self.arc_flow_columns[commodity][arc])
                == len(self.paths[commodity])
                for arc in range(self.arc_count)
            ]
            for commodity in range(3)
        ]

    def _add_arc_flow(
        self,
        coefficients: dict[int, float],
        commodity: int,
        arc: int,
        scale: float,
    ) -> None:
        for column in self.arc_flow_columns[commodity][arc]:
            coefficients[column] = coefficients.get(column, 0.0) + scale

    def routing_options(
        self, routing: tuple[tuple[int, ...], ...]
    ) -> list[tuple[str, int]]:
        """Every strict inequality that can make this routing fail."""
        c = float(self.inst.demands[2])
        rho1 = float(self.inst.demands[0]) - c
        options: list[tuple[str, int]] = []
        for arc in range(self.arc_count):
            p1, p2, p3 = (routing[i][arc] for i in range(3))
            multiplicity = p1 + p2 + p3
            xp_max = c * sum(
                int(self.arc_can[commodity][arc])
                for commodity in range(3)
            )
            total_max = sum(
                float(self.inst.demands[commodity])
                for commodity in range(3)
                if self.arc_can[commodity][arc]
            )
            if xp_max - c * (multiplicity + 1) > 0:
                options.append(("lower_xp", arc))
            if total_max - rho1 - c * (multiplicity + 1) > 0:
                options.append(("lower_total", arc))

            total_min = sum(
                float(self.inst.demands[commodity])
                for commodity in range(3)
                if self.arc_must[commodity][arc]
            )
            if (
                p1
                and p2
                and float(self.inst.demands[1]) - total_min > 0
            ):
                options.append(("share12", arc))
            if (
                p3
                and (p1 or p2)
                and float(self.inst.demands[2]) - total_min > 0
            ):
                options.append(("share3", arc))
        return options

    def failure_bounds(self, kind: str, arc: int, multiplicity: int) -> tuple[
        float, float
    ]:
        """Exact elementary range bounds for one failure expression."""
        c = float(self.inst.demands[2])
        rho1 = float(self.inst.demands[0]) - c
        xp_min = c * sum(
            int(self.arc_must[commodity][arc])
            for commodity in range(3)
        )
        xp_max = c * sum(
            int(self.arc_can[commodity][arc])
            for commodity in range(3)
        )
        total_min = sum(
            float(self.inst.demands[commodity])
            for commodity in range(3)
            if self.arc_must[commodity][arc]
        )
        total_max = sum(
            float(self.inst.demands[commodity])
            for commodity in range(3)
            if self.arc_can[commodity][arc]
        )
        if kind == "lower_xp":
            shift = c * (multiplicity + 1)
            return xp_min - shift, xp_max - shift
        if kind == "lower_total":
            shift = rho1 + c * (multiplicity + 1)
            return total_min - shift, total_max - shift
        if kind == "share12":
            d2 = float(self.inst.demands[1])
            return d2 - total_max, d2 - total_min
        if kind == "share3":
            d3 = float(self.inst.demands[2])
            return d3 - total_max, d3 - total_min
        raise AssertionError(kind)

    def solve(
        self,
        routings: list[tuple[tuple[int, ...], ...]],
        time_limit: float,
        tolerance: float,
    ) -> dict:
        d1, d2, d3 = (float(value) for value in self.inst.demands)
        rho1, rho2 = d1 - d3, d2 - d3
        margin_upper = 2.0 * d3 + rho2
        margin_lower = -(
            4.0 * d3 + rho1 + sum(float(value) for value in self.inst.demands)
        )
        column_count = self.static_columns
        option_columns: list[list[int]] = []
        option_lists: list[list[tuple[str, int]]] = []
        for routing in routings:
            options = self.routing_options(routing)
            if not options:
                return {
                    "status": "safe-routing",
                    "routing": routing,
                }
            columns = list(range(column_count, column_count + len(options)))
            column_count += len(options)
            option_lists.append(options)
            option_columns.append(columns)

        rows: list[tuple[dict[int, float], float, float]] = []

        def add(
            coefficients: dict[int, float], lower: float, upper: float
        ) -> None:
            rows.append((coefficients, lower, upper))

        # Each commodity's path weights sum to its demand.
        for commodity, path_list in enumerate(self.paths):
            coefficients = {
                self.f_index[(commodity, path_id)]: 1.0
                for path_id in range(len(path_list))
            }
            demand = float(self.inst.demands[commodity])
            add(coefficients, demand, demand)

        # Every retained routing chooses one strict failure.
        for routing, options, z_columns in zip(
            routings, option_lists, option_columns, strict=True
        ):
            for (kind, arc), z_column in zip(
                options, z_columns, strict=True
            ):
                multiplicity = sum(routing[i][arc] for i in range(3))
                failure_min, failure_max = self.failure_bounds(
                    kind, arc, multiplicity
                )
                if failure_max <= 0:
                    raise AssertionError(
                        f"nonpositive option survived pruning: {kind}, {arc}"
                    )
                option_m = margin_upper - failure_min + 1e-8
                coefficients: dict[int, float] = {
                    self.margin_column: -1.0,
                    z_column: -option_m,
                }
                constant = 0.0
                if kind == "lower_xp":
                    p1, p2, p3 = (routing[i][arc] for i in range(3))
                    self._add_arc_flow(coefficients, 0, arc, d3 / d1)
                    self._add_arc_flow(coefficients, 1, arc, d3 / d2)
                    self._add_arc_flow(coefficients, 2, arc, 1.0)
                    constant = -d3 * (p1 + p2 + p3 + 1)
                elif kind == "lower_total":
                    p1, p2, p3 = (routing[i][arc] for i in range(3))
                    for commodity in range(3):
                        self._add_arc_flow(
                            coefficients, commodity, arc, 1.0
                        )
                    constant = (
                        -rho1 - d3 * (p1 + p2 + p3 + 1)
                    )
                elif kind == "share12":
                    for commodity in range(3):
                        self._add_arc_flow(
                            coefficients, commodity, arc, -1.0
                        )
                    constant = d2
                elif kind == "share3":
                    for commodity in range(3):
                        self._add_arc_flow(
                            coefficients, commodity, arc, -1.0
                        )
                    constant = d3
                else:
                    raise AssertionError(kind)

                # expression+constant >= margin-M(1-z).
                add(
                    coefficients,
                    -option_m - constant,
                    np.inf,
                )
            add(
                {column: 1.0 for column in z_columns},
                1.0,
                1.0,
            )

        row_indices: list[int] = []
        column_indices: list[int] = []
        values: list[float] = []
        row_lower: list[float] = []
        row_upper: list[float] = []
        for row, (coefficients, lower, upper) in enumerate(rows):
            for column, value in coefficients.items():
                row_indices.append(row)
                column_indices.append(column)
                values.append(value)
            row_lower.append(lower)
            row_upper.append(upper)
        matrix = sparse.csr_matrix(
            (values, (row_indices, column_indices)),
            shape=(len(rows), column_count),
        )

        lower = np.zeros(column_count)
        upper = np.full(column_count, np.inf)
        for commodity, path_list in enumerate(self.paths):
            demand = float(self.inst.demands[commodity])
            for path_id in range(len(path_list)):
                upper[self.f_index[(commodity, path_id)]] = demand
        lower[self.margin_column] = margin_lower
        upper[self.margin_column] = margin_upper
        for columns in option_columns:
            upper[columns] = 1.0

        integrality = np.zeros(column_count, dtype=int)
        for columns in option_columns:
            integrality[columns] = 1

        objective = np.zeros(column_count)
        objective[self.margin_column] = -1.0

        # The LP relaxation is an upper bound on the adversary's margin.
        # If even that relaxation cannot obtain a positive margin, this
        # fixed graph is numerically safe and no branch-and-bound is needed.
        lp_status, lp_solution, lp_dual_bound = _solve_milp_highspy(
            objective,
            matrix,
            np.asarray(row_lower),
            np.asarray(row_upper),
            lower,
            upper,
            np.zeros(column_count, dtype=int),
            time_limit,
            objective_bound=-tolerance,
        )
        if lp_status in {"bound", "infeasible"}:
            return {
                "status": "upper-bounded",
                "margin_upper": tolerance,
                "lp_screen": True,
            }
        if (
            lp_status == "optimal"
            and lp_solution is not None
            and float(lp_solution[self.margin_column]) <= tolerance
        ):
            return {
                "status": "upper-bounded",
                "margin_upper": float(lp_solution[self.margin_column]),
                "lp_screen": True,
            }

        # A positive LP-relaxation solution still supplies a genuine
        # fractional flow.  Recompute ell from that flow (discarding the
        # relaxed ell/branch columns) and add its actual Q2 best response
        # before paying for branch-and-bound.
        if lp_solution is not None:
            lp_weights, lp_commodity = flow_from_solution(
                self.inst, self.f_index, lp_solution
            )
            lp_data = float_q2_data(self.inst, lp_commodity)
            lp_violation, lp_witness = self.best_response(lp_data)
            if lp_witness not in routings:
                return {
                    "status": "lp-routing",
                    "margin": float(lp_solution[self.margin_column]),
                    "violation": lp_violation,
                    "witness": lp_witness,
                    "weights": lp_weights,
                }

        status, solution, dual_bound = _solve_milp_highspy(
            objective,
            matrix,
            np.asarray(row_lower),
            np.asarray(row_upper),
            lower,
            upper,
            integrality,
            time_limit,
            objective_bound=-tolerance,
            objective_target=-max(
                0.02 * float(self.inst.demands[2]), 1e-4
            ),
        )
        if status in {"bound", "infeasible"}:
            return {
                "status": "upper-bounded",
                "margin_upper": tolerance,
                "lp_screen": False,
            }
        if status == "timeout":
            margin_upper = (
                -float(dual_bound) if dual_bound is not None else np.inf
            )
            if margin_upper <= tolerance:
                return {
                    "status": "upper-bounded",
                    "margin_upper": margin_upper,
                    "lp_screen": False,
                }
            if (
                solution is None
                or float(solution[self.margin_column])
                <= tolerance
            ):
                return {
                    "status": status,
                    "dual_bound": dual_bound,
                    "margin_upper": margin_upper,
                }
        elif status not in {"optimal", "target"} or solution is None:
            return {
                "status": status,
                "dual_bound": dual_bound,
                "lp_status": lp_status,
                "lp_dual_bound": lp_dual_bound,
            }
        weights, commodity = flow_from_solution(
            self.inst, self.f_index, solution
        )
        return {
            "status": "optimal",
            "solver_status": status,
            "margin": float(solution[self.margin_column]),
            "weights": weights,
            "commodity": commodity,
        }

    def rationalize(
        self, weights: list[list[float]], denominator: int = 1_000_000
    ) -> tuple[list[list[F]], tuple[list[F], list[F], list[F]]]:
        exact_weights: list[list[F]] = []
        for commodity, row in enumerate(weights):
            values = [
                F(max(value, 0.0)).limit_denominator(denominator)
                for value in row
            ]
            total = sum(values)
            if total == 0:
                values[0] = self.inst.demands[commodity]
                total = values[0]
            scale = self.inst.demands[commodity] / total
            exact_weights.append([value * scale for value in values])
        commodity = q2.exact_flow_from_weights(self.inst, exact_weights)
        return exact_weights, commodity

    def best_response(
        self, data: FloatQ2Data
    ) -> tuple[
        float,
        tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]],
    ]:
        """Enumerate the numerical Q2 best response without a MILP.

        The loop is over the first two path lists and vectorizes the
        entire third list.  This avoids treating a solver-tolerance
        boundary as Q2 infeasibility.
        """
        c = float(self.inst.demands[2])
        d2, d3 = (float(self.inst.demands[i]) for i in (1, 2))
        total = np.asarray(data.total)
        lower_base = np.asarray(data.xp) + np.asarray(data.ell)
        p1_vectors, p2_vectors, p3_vectors = self.path_vectors

        best = np.inf
        best_indices = (0, 0, 0)
        for p1_index, p1 in enumerate(p1_vectors):
            for p2_index, p2 in enumerate(p2_vectors):
                first_two = p1 + p2
                lower_failure = np.max(
                    lower_base[None, :]
                    - c * (first_two[None, :] + p3_vectors + 1),
                    axis=1,
                )

                shared12 = np.logical_and(p1 == 1, p2 == 1)
                share12_failure = (
                    float(np.max(d2 - total[shared12]))
                    if np.any(shared12)
                    else -np.inf
                )

                first_two_used = first_two > 0
                shared3 = np.logical_and(
                    p3_vectors == 1, first_two_used[None, :]
                )
                share3_values = np.where(
                    shared3, d3 - total[None, :], -np.inf
                )
                share3_failure = np.max(share3_values, axis=1)

                failures = np.maximum(
                    lower_failure,
                    np.maximum(share12_failure, share3_failure),
                )
                p3_index = int(np.argmin(failures))
                value = float(failures[p3_index])
                if value < best:
                    best = value
                    best_indices = (p1_index, p2_index, p3_index)

        witness = tuple(
            tuple(int(value) for value in self.path_vectors[i][path_id])
            for i, path_id in enumerate(best_indices)
        )
        checked = max_failure(self.inst, data, witness)
        if abs(best - checked) > 1e-8:
            raise AssertionError(
                f"best-response mismatch: vectorized={best}, direct={checked}"
            )
        return best, witness

    def run(
        self,
        max_iterations: int,
        time_limit: float,
        exact_limit: int,
        tolerance: float = 2e-6,
        initialize_all_routings_under: int = 0,
        verbose: bool = False,
    ) -> dict:
        routing_product = int(np.prod(
            [len(path_list) for path_list in self.paths],
            dtype=np.int64,
        ))
        if (
            initialize_all_routings_under > 0
            and routing_product <= initialize_all_routings_under
        ):
            routings = [
                tuple(
                    tuple(int(value) for value in self.path_vectors[i][path_id])
                    for i, path_id in enumerate(path_ids)
                )
                for path_ids in itertools.product(
                    *(range(len(path_list)) for path_list in self.paths)
                )
            ]
        else:
            seed = tuple(
                q2.path_tuple_to_vector(self.inst, path_list[0])
                for path_list in self.paths
            )
            routings = [seed]
        history: list[float] = []

        for iteration in range(max_iterations):
            solution = self.solve(routings, time_limit, tolerance)
            if solution["status"] == "safe-routing":
                return {
                    "status": "holds-on-graph",
                    "margin": 0.0,
                    "iterations": iteration + 1,
                    "routing_cuts": len(routings),
                    "history": history,
                    "reason": "universally safe routing",
                }
            if solution["status"] == "upper-bounded":
                margin = solution["margin_upper"]
                history.append(margin)
                return {
                    "status": "holds-on-graph",
                    "margin": margin,
                    "iterations": iteration + 1,
                    "routing_cuts": len(routings),
                    "history": history,
                    "lp_screen": solution["lp_screen"],
                }
            if solution["status"] == "lp-routing":
                history.append(solution["margin"])
                if verbose:
                    print(
                        f"  iteration={iteration} "
                        f"lp-margin={solution['margin']:.9g} "
                        f"best-response={solution['violation']:.9g} "
                        f"routing-cuts={len(routings)}",
                        flush=True,
                    )
                routings.append(solution["witness"])
                continue
            if solution["status"] != "optimal":
                return {
                    "status": "inconclusive",
                    "reason": solution,
                    "iterations": iteration,
                    "history": history,
                }
            margin = solution["margin"]
            history.append(margin)
            if verbose:
                print(
                    f"  iteration={iteration} margin={margin:.9g} "
                    f"routing-cuts={len(routings)}",
                    flush=True,
                )
            if margin <= tolerance:
                return {
                    "status": "holds-on-graph",
                    "margin": margin,
                    "iterations": iteration + 1,
                    "routing_cuts": len(routings),
                    "history": history,
                }

            float_data = float_q2_data(self.inst, solution["commodity"])
            violation, witness = self.best_response(float_data)
            if violation <= tolerance:
                if witness in routings:
                    return {
                        "status": "inconclusive",
                        "reason": "cutting-plane stall",
                        "margin": margin,
                        "violation": violation,
                    }
                routings.append(witness)
                continue

            exact_weights, commodity = self.rationalize(solution["weights"])
            exact_data = q2.q2_data(self.inst, commodity)
            exact_status, _ = q2.solve_q2_milp(
                self.inst, exact_data, time_limit=time_limit
            )
            if exact_status != "infeasible":
                return {
                    "status": "fragile-candidate",
                    "margin": margin,
                    "rational_status": exact_status,
                    "iterations": iteration + 1,
                }
            exact, _witness, routing_count = q2.exact_exhaustive_decision(
                self.inst, exact_data, exact_limit
            )
            result = {
                "status": (
                    "exact-counterexample"
                    if exact is False
                    else "unverified-counterexample"
                ),
                "margin": margin,
                "routing_count": routing_count,
                "iterations": iteration + 1,
                "weights": [
                    [str(value) for value in row] for row in exact_weights
                ],
                "commodity": [
                    [str(value) for value in row]
                    for row in exact_data.commodity
                ],
                "instance_json": self.inst.to_json(),
            }
            return result

        return {
            "status": "inconclusive",
            "reason": "iteration limit",
            "history": history,
        }


def graph_suite(seed: int, count: int) -> list[Instance]:
    rng = random.Random(seed)
    suite: list[Instance] = []
    subsets = [
        {0, 1},
        {0, 2},
        {1, 2},
        {0, 1, 2},
        {0, 2},
        {1, 2},
    ]
    demand_choices = [tuple(F(value) for value in row) for row in q2.DEMANDS]

    for demands in demand_choices[: min(len(demand_choices), count)]:
        suite.append(
            q2.gen.design_gadget(
                subsets,
                demands,
                name=f"q2-design-{tuple(demands)}",
            )
        )
        if len(suite) >= count:
            return suite

    while len(suite) < count:
        demands = rng.choice(demand_choices)
        family = len(suite) % 4
        if family == 0:
            inst = q2.gen.random_dag_instance(
                rng,
                rng.randint(6, 9),
                rng.uniform(0.35, 0.7),
                3,
                demands=demands,
                name=f"q2-adv-random-{len(suite)}",
            )
        elif family == 1:
            inst = q2.gen.layered_instance(
                [2, rng.randint(2, 3), 3],
                demands,
                name=f"q2-adv-layered-{len(suite)}",
            )
        elif family == 2:
            inst = q2.gen.k33_instance(
                demands,
                name=f"q2-adv-k33-{len(suite)}",
                extra_source_arcs=True,
            )
        else:
            inst = q2.gen.double_chain(
                rng.randint(3, 4),
                demands,
                rows=2,
                name=f"q2-adv-switch-{len(suite)}",
            )
        if inst is None or len(set(inst.terminals)) < 3:
            continue
        try:
            inst.paths(max_paths_per_commodity=80)
        except RuntimeError:
            continue
        suite.append(inst)
    return suite


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=20260725)
    parser.add_argument("--graphs", type=int, default=20)
    parser.add_argument("--iterations", type=int, default=50)
    parser.add_argument("--time-limit", type=float, default=20.0)
    parser.add_argument("--exact-limit", type=int, default=2_000_000)
    parser.add_argument("--initialize-all-under", type=int, default=0)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    counts: dict[str, int] = {}
    for index, inst in enumerate(graph_suite(args.seed, args.graphs)):
        adversary = Q2Adversary(inst)
        result = adversary.run(
            args.iterations,
            args.time_limit,
            args.exact_limit,
            initialize_all_routings_under=args.initialize_all_under,
            verbose=args.verbose,
        )
        status = result["status"]
        counts[status] = counts.get(status, 0) + 1
        print(
            f"[{index + 1}/{args.graphs}] {inst.name}: "
            f"paths={[len(row) for row in inst.paths()]} {result}",
            flush=True,
        )
        if status == "exact-counterexample":
            raise SystemExit(1)

    print(f"Q2 adversary summary: {counts}")
    print("computational evidence only unless an exact counterexample is emitted")
    if any(status != "holds-on-graph" for status in counts):
        raise SystemExit(2)


if __name__ == "__main__":
    main()
