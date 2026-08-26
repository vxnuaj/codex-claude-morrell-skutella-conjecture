"""Shared-pattern adversary for the exact Q2-09 path system.

For a fixed DAG and demand triple, a counterexample flow must make every
integral path triple fail at least one literal Q2 row.  The earlier
cutting-plane adversary allocated a separate disjunction variable to every
``(routing, failing row)`` pair.  This formulation shares one Boolean state
for each arc predicate:

* ``xp(a) > c (k+1)``;
* ``x(a)-rho1 > c (k+1)``;
* ``x(a) < d2``; and
* ``x(a) < d3``.

The first two predicates are the two exact linear branches of

    x'(a) + ell(a) = max(x'(a), x(a) - rho1).

For each path triple, a single covering row requires at least one applicable
predicate.  Thus the MILP decides the same strict max-margin adversary while
using only O(|A|) binary variables.  A numerical candidate is never called a
counterexample: it is rationalized, its flow equations are checked in
``Fraction`` arithmetic, and every path triple is enumerated exactly when the
routing product is within the configured limit.

Finite graph campaigns are computational evidence.  Only an emitted
``exact-counterexample`` record refutes Q2-09.
"""

from __future__ import annotations

import argparse
import itertools
import json
from dataclasses import dataclass
from fractions import Fraction as F

import numpy as np
from scipy import sparse

import pc2_adversary as legacy_adversary
import pc2_falsifier as q2
from usflow import Instance, _solve_milp_highspy


Predicate = tuple[str, int, int]


@dataclass(frozen=True)
class PredicateBounds:
    minimum: float
    maximum: float


class PatternAdversary:
    """Maximize a common strict failure margin with shared predicates."""

    def __init__(self, inst: Instance):
        self.inst = inst
        self.paths = inst.paths()
        self.arc_count = len(inst.arcs)
        self.path_vectors = [
            [
                q2.path_tuple_to_vector(inst, path)
                for path in path_list
            ]
            for path_list in self.paths
        ]

        self.f_index: dict[tuple[int, int], int] = {}
        column = 0
        for commodity, path_list in enumerate(self.paths):
            for path_id in range(len(path_list)):
                self.f_index[(commodity, path_id)] = column
                column += 1
        self.flow_column_count = column
        self.margin_column = column
        column += 1

        self.arc_flow_columns: list[list[list[int]]] = [
            [[] for _ in range(self.arc_count)] for _ in range(3)
        ]
        for commodity, path_list in enumerate(self.paths):
            for path_id, path in enumerate(path_list):
                flow_column = self.f_index[(commodity, path_id)]
                for arc in path:
                    self.arc_flow_columns[commodity][arc].append(flow_column)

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

        self.predicates: list[Predicate] = []
        self.predicate_bounds: dict[Predicate, PredicateBounds] = {}
        self.z_index: dict[Predicate, int] = {}
        self._build_predicates()
        for predicate in self.predicates:
            self.z_index[predicate] = column
            column += 1
        self.column_count = column

    def _build_predicates(self) -> None:
        d1, d2, d3 = (float(value) for value in self.inst.demands)
        rho1 = d1 - d3
        for arc in range(self.arc_count):
            xp_min = d3 * sum(
                int(self.arc_must[commodity][arc])
                for commodity in range(3)
            )
            xp_max = d3 * sum(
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

            for multiplicity in range(4):
                shift = d3 * (multiplicity + 1)
                xp_predicate = ("lower_xp", arc, multiplicity)
                xp_bounds = PredicateBounds(
                    xp_min - shift,
                    xp_max - shift,
                )
                if xp_bounds.maximum > 0:
                    self.predicates.append(xp_predicate)
                    self.predicate_bounds[xp_predicate] = xp_bounds

                total_predicate = ("lower_total", arc, multiplicity)
                total_bounds = PredicateBounds(
                    total_min - rho1 - shift,
                    total_max - rho1 - shift,
                )
                if total_bounds.maximum > 0:
                    self.predicates.append(total_predicate)
                    self.predicate_bounds[total_predicate] = total_bounds

            share12 = ("share12", arc, -1)
            share12_bounds = PredicateBounds(
                d2 - total_max,
                d2 - total_min,
            )
            if share12_bounds.maximum > 0:
                self.predicates.append(share12)
                self.predicate_bounds[share12] = share12_bounds

            share3 = ("share3", arc, -1)
            share3_bounds = PredicateBounds(
                d3 - total_max,
                d3 - total_min,
            )
            if share3_bounds.maximum > 0:
                self.predicates.append(share3)
                self.predicate_bounds[share3] = share3_bounds

    def _add_arc_flow(
        self,
        coefficients: dict[int, float],
        commodity: int,
        arc: int,
        scale: float,
    ) -> None:
        for column in self.arc_flow_columns[commodity][arc]:
            coefficients[column] = coefficients.get(column, 0.0) + scale

    def _predicate_linear_form(
        self, predicate: Predicate
    ) -> tuple[dict[int, float], float]:
        """Return coefficients and constant for the predicate expression."""
        kind, arc, multiplicity = predicate
        d1, d2, d3 = (float(value) for value in self.inst.demands)
        rho1 = d1 - d3
        coefficients: dict[int, float] = {}
        if kind == "lower_xp":
            self._add_arc_flow(coefficients, 0, arc, d3 / d1)
            self._add_arc_flow(coefficients, 1, arc, d3 / d2)
            self._add_arc_flow(coefficients, 2, arc, 1.0)
            return coefficients, -d3 * (multiplicity + 1)
        if kind == "lower_total":
            for commodity in range(3):
                self._add_arc_flow(coefficients, commodity, arc, 1.0)
            return coefficients, -rho1 - d3 * (multiplicity + 1)
        if kind == "share12":
            for commodity in range(3):
                self._add_arc_flow(coefficients, commodity, arc, -1.0)
            return coefficients, d2
        if kind == "share3":
            for commodity in range(3):
                self._add_arc_flow(coefficients, commodity, arc, -1.0)
            return coefficients, d3
        raise AssertionError(kind)

    def routing_predicates(
        self,
        routing: tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]],
    ) -> list[Predicate]:
        """Return every shared predicate that makes ``routing`` fail."""
        result: list[Predicate] = []
        predicate_set = set(self.predicates)
        for arc in range(self.arc_count):
            p1, p2, p3 = (routing[i][arc] for i in range(3))
            multiplicity = p1 + p2 + p3
            for kind in ("lower_xp", "lower_total"):
                predicate = (kind, arc, multiplicity)
                if predicate in predicate_set:
                    result.append(predicate)
            if p1 and p2:
                predicate = ("share12", arc, -1)
                if predicate in predicate_set:
                    result.append(predicate)
            if p3 and (p1 or p2):
                predicate = ("share3", arc, -1)
                if predicate in predicate_set:
                    result.append(predicate)
        return result

    def exact_predicate_value(
        self, predicate: Predicate, data: q2.Q2Data
    ) -> F:
        """Evaluate one shared predicate in exact arithmetic."""
        kind, arc, multiplicity = predicate
        c = data.chain[2]
        rho1 = self.inst.demands[0] - c
        if kind == "lower_xp":
            return data.xp[arc] - c * (multiplicity + 1)
        if kind == "lower_total":
            return (
                data.total[arc] - rho1 - c * (multiplicity + 1)
            )
        if kind == "share12":
            return self.inst.demands[1] - data.total[arc]
        if kind == "share3":
            return self.inst.demands[2] - data.total[arc]
        raise AssertionError(kind)

    def check_exact_predicate_equivalence(
        self, data: q2.Q2Data
    ) -> int:
        """Compare shared predicates with the literal Q2 rows."""
        checked = 0
        for routing in self.all_routings():
            literal_ok, _ = q2.exact_witness_check(
                self.inst, data, routing
            )
            predicate_failure = any(
                self.exact_predicate_value(predicate, data) > 0
                for predicate in self.routing_predicates(routing)
            )
            if predicate_failure == literal_ok:
                raise AssertionError(
                    "shared predicates disagree with literal Q2 rows"
                )
            checked += 1
        return checked

    def all_routings(
        self,
    ) -> list[
        tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]
    ]:
        return [
            tuple(self.path_vectors[i][path_id] for i, path_id in enumerate(ids))
            for ids in itertools.product(
                *(range(len(path_list)) for path_list in self.paths)
            )
        ]

    def solve(self, time_limit: float, max_routings: int) -> dict:
        routing_count = 1
        for path_list in self.paths:
            routing_count *= len(path_list)
        if routing_count > max_routings:
            return {
                "status": "inconclusive",
                "reason": "routing limit",
                "routing_count": routing_count,
                "predicate_count": len(self.predicates),
            }
        routings = self.all_routings()
        routing_options = [
            self.routing_predicates(routing) for routing in routings
        ]
        for routing, options in zip(routings, routing_options, strict=True):
            if not options:
                return {
                    "status": "holds-on-graph",
                    "reason": "universally safe routing",
                    "routing": routing,
                    "routing_count": len(routings),
                }

        margin_upper = max(
            bounds.maximum for bounds in self.predicate_bounds.values()
        )
        margin_lower = min(
            bounds.minimum for bounds in self.predicate_bounds.values()
        ) - 1.0
        rows: list[tuple[dict[int, float], float, float]] = []

        def add(
            coefficients: dict[int, float],
            lower: float,
            upper: float,
        ) -> None:
            rows.append((coefficients, lower, upper))

        for commodity, path_list in enumerate(self.paths):
            coefficients = {
                self.f_index[(commodity, path_id)]: 1.0
                for path_id in range(len(path_list))
            }
            demand = float(self.inst.demands[commodity])
            add(coefficients, demand, demand)

        for predicate in self.predicates:
            coefficients, constant = self._predicate_linear_form(predicate)
            bounds = self.predicate_bounds[predicate]
            big_m = margin_upper - bounds.minimum + 1e-9
            coefficients[self.margin_column] = -1.0
            coefficients[self.z_index[predicate]] = -big_m
            add(coefficients, -big_m - constant, np.inf)

        for options in routing_options:
            add(
                {self.z_index[predicate]: 1.0 for predicate in options},
                1.0,
                np.inf,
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
            shape=(len(rows), self.column_count),
        )

        lower = np.zeros(self.column_count)
        upper = np.full(self.column_count, np.inf)
        for commodity, path_list in enumerate(self.paths):
            demand = float(self.inst.demands[commodity])
            for path_id in range(len(path_list)):
                upper[self.f_index[(commodity, path_id)]] = demand
        lower[self.margin_column] = margin_lower
        upper[self.margin_column] = margin_upper
        for predicate in self.predicates:
            upper[self.z_index[predicate]] = 1.0

        integrality = np.zeros(self.column_count, dtype=int)
        for predicate in self.predicates:
            integrality[self.z_index[predicate]] = 1

        objective = np.zeros(self.column_count)
        objective[self.margin_column] = -1.0
        status, solution, dual_bound = _solve_milp_highspy(
            objective,
            matrix,
            np.asarray(row_lower),
            np.asarray(row_upper),
            lower,
            upper,
            integrality,
            time_limit,
        )
        if status == "infeasible":
            return {
                "status": "holds-on-graph",
                "reason": "adversarial pattern infeasible",
                "routing_count": len(routings),
                "predicate_count": len(self.predicates),
            }
        if solution is None:
            return {
                "status": "inconclusive",
                "solver_status": status,
                "dual_bound": dual_bound,
                "routing_count": len(routings),
                "predicate_count": len(self.predicates),
            }

        margin = float(solution[self.margin_column])
        weights, commodity = legacy_adversary.flow_from_solution(
            self.inst, self.f_index, solution
        )
        return {
            "status": (
                "candidate"
                if margin > 2e-7
                else "holds-on-graph"
                if status == "optimal"
                else "inconclusive"
            ),
            "solver_status": status,
            "margin": margin,
            "dual_bound": dual_bound,
            "weights": weights,
            "commodity": commodity,
            "routing_count": len(routings),
            "predicate_count": len(self.predicates),
        }

    def rationalize(
        self,
        weights: list[list[float]],
        denominator: int,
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

    def certify(
        self,
        result: dict,
        denominator: int,
        exact_limit: int,
        time_limit: float,
    ) -> dict:
        if result["status"] != "candidate":
            return result
        exact_weights, commodity = self.rationalize(
            result["weights"], denominator
        )
        data = q2.q2_data(self.inst, commodity)
        for index, values in enumerate(data.commodity):
            if not q2.exact_commodity_flow(self.inst, values, index):
                raise AssertionError(f"invalid rationalized flow {index}")

        exact, witness, routing_count = q2.exact_exhaustive_decision(
            self.inst, data, exact_limit
        )
        if exact is False:
            return {
                "status": "exact-counterexample",
                "margin": result["margin"],
                "routing_count": routing_count,
                "weights": [
                    [str(value) for value in row] for row in exact_weights
                ],
                "commodity": [
                    [str(value) for value in row] for row in data.commodity
                ],
                "instance_json": self.inst.to_json(),
            }
        if exact is True:
            return {
                **result,
                "status": "fragile-candidate",
                "exact_witness": witness is not None,
                "routing_count": routing_count,
            }

        milp_status, _ = q2.solve_q2_milp(
            self.inst, data, time_limit=time_limit
        )
        return {
            **result,
            "status": (
                "unverified-counterexample"
                if milp_status == "infeasible"
                else "fragile-candidate"
            ),
            "rational_status": milp_status,
            "routing_count": routing_count,
        }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=20260725)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--graphs", type=int, default=20)
    parser.add_argument("--time-limit", type=float, default=60.0)
    parser.add_argument("--exact-limit", type=int, default=2_000_000)
    parser.add_argument("--max-routings", type=int, default=200_000)
    parser.add_argument("--denominator", type=int, default=1_000_000)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        checked = 0
        for inst, commodity in q2.known_hard_instances():
            adversary = PatternAdversary(inst)
            checked += adversary.check_exact_predicate_equivalence(
                q2.q2_data(inst, commodity)
            )
        print(
            "Q2 shared-predicate exact equivalence PASS: "
            f"{checked} hard-instance path triples"
        )
        return

    counts: dict[str, int] = {}
    suite = legacy_adversary.graph_suite(
        args.seed, args.start + args.graphs
    )[args.start :]
    for offset, inst in enumerate(suite):
        index = args.start + offset
        adversary = PatternAdversary(inst)
        result = adversary.solve(args.time_limit, args.max_routings)
        result = adversary.certify(
            result,
            args.denominator,
            args.exact_limit,
            args.time_limit,
        )
        status = result["status"]
        counts[status] = counts.get(status, 0) + 1
        printable = {
            key: value
            for key, value in result.items()
            if key not in {"weights", "commodity"}
        }
        print(
            f"[{index + 1}/{args.start + args.graphs}] {inst.name}: "
            f"paths={[len(row) for row in inst.paths()]} "
            f"{json.dumps(printable, sort_keys=True)}",
            flush=True,
        )
        if status == "exact-counterexample":
            print(json.dumps(result, sort_keys=True))
            raise SystemExit(1)

    print(f"Q2 shared-pattern adversary summary: {counts}")
    print(
        "computational evidence only unless an exact counterexample is emitted"
    )
    if any(status != "holds-on-graph" for status in counts):
        raise SystemExit(2)


if __name__ == "__main__":
    main()
