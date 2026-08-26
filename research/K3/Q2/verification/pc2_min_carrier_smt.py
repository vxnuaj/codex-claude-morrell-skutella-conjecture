# /// script
# requires-python = ">=3.13"
# dependencies = [
#   "highspy>=1.11",
#   "numpy>=2.2",
#   "scipy>=1.15",
#   "z3-solver>=4.15.3.0",
# ]
# ///
"""Bounded exact SMT gate for the minimum-doubled-mid carrier selector.

The fixed topology is the complete ordered five-vertex DAG with source
zero, terminals ``(2, 3, 4)``, and demands ``(5, 4, 3)``.  The solver
synthesizes exact real path weights, reconstructs the literal Q2 window
and lower count on every arc, and asks for:

* a nonlabelable CAP-M1 carrier;
* no CAP-M1 carrier with fewer doubled mid arcs; and
* no minimum-cost carrier with greater red-box overlap, namely original
  commodity-three mass on its support plus that mass again on its
  doubled mid arcs.

Every one of the 64 possible designated path triples is checked.  SAT
is reconstructed exactly and then classified by exhaustive Q2 checking:
it is either an obstruction to the red-box-overlap tie-break on a
Q2-positive instance or a genuine bounded Q2 counterexample.  Because a
counterexample with no labelable minimum would also have a bad
support-maximizing minimum, this gate tests the weaker existential
minimum-carrier claim as well.  UNSAT is only a bounded result on this
topology and these demands.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass
from fractions import Fraction

import z3

import pc2_carrier_minimizer as carrier_gate
import pc2_falsifier as q2


NODES = 5
TERMINALS = (2, 3, 4)
DEMANDS = (5, 4, 3)


def complete_ordered_arcs() -> list[tuple[int, int]]:
    return [
        (tail, head)
        for tail in range(NODES)
        for head in range(tail + 1, NODES)
    ]


def ordered_paths(
    terminal: int,
    arc_index: dict[tuple[int, int], int],
) -> list[tuple[int, ...]]:
    interior = list(range(1, terminal))
    paths = []
    for mask in range(1 << len(interior)):
        vertices = [0]
        vertices.extend(
            vertex
            for bit, vertex in enumerate(interior)
            if mask & (1 << bit)
        )
        vertices.append(terminal)
        paths.append(tuple(
            arc_index[(vertices[index], vertices[index + 1])]
            for index in range(len(vertices) - 1)
        ))
    return paths


def path_vector(
    arc_count: int,
    path: tuple[int, ...],
) -> tuple[int, ...]:
    used = set(path)
    return tuple(int(arc in used) for arc in range(arc_count))


@dataclass(frozen=True)
class Obstruction:
    designated_id: int
    path_weights: tuple[tuple[Fraction, ...], ...]
    lower: tuple[int, ...]


def as_fraction(value: z3.ArithRef) -> Fraction:
    if not z3.is_rational_value(value):
        raise TypeError(f"expected exact rational, got {value}")
    return Fraction(value.numerator_as_long(), value.denominator_as_long())


def solve_designated(
    designated_id: int,
    routings: list[tuple[tuple[int, ...], ...]],
    paths: list[list[tuple[int, ...]]],
    arc_count: int,
    timeout_seconds: float,
) -> Obstruction | None:
    designated = routings[designated_id]
    solver = z3.Solver()
    weights = [
        [
            z3.Real(f"weight_{commodity}_{path_id}")
            for path_id in range(len(paths[commodity]))
        ]
        for commodity in range(3)
    ]
    for commodity, row in enumerate(weights):
        solver.add(*(weight >= 0 for weight in row))
        solver.add(z3.Sum(*row) == DEMANDS[commodity])

    flow = [
        [
            z3.Sum(*(
                weights[commodity][path_id]
                for path_id, path in enumerate(paths[commodity])
                if arc in path
            ))
            for arc in range(arc_count)
        ]
        for commodity in range(3)
    ]
    total = [
        z3.Sum(*(flow[commodity][arc] for commodity in range(3)))
        for arc in range(arc_count)
    ]
    lower = [z3.Int(f"lower_{arc}") for arc in range(arc_count)]
    for arc in range(arc_count):
        p1 = flow[0][arc] / DEMANDS[0]
        p2 = flow[1][arc] / DEMANDS[1]
        rounded = 3 * p1 + 3 * p2 + flow[2][arc]
        lower_window_raw = p2 - 2 * (1 - p1)
        lower_window = z3.If(
            lower_window_raw > 0,
            lower_window_raw,
            0,
        )
        window = rounded + lower_window
        solver.add(z3.Or(
            z3.And(lower[arc] == 0, window <= 3),
            z3.And(lower[arc] == 1, window > 3, window <= 6),
            z3.And(lower[arc] == 2, window > 6, window <= 9),
            z3.And(lower[arc] == 3, window > 9, window <= 12),
        ))

    def thin(arc: int):
        return total[arc] < DEMANDS[2]

    def mid(arc: int):
        return z3.And(
            total[arc] >= DEMANDS[2],
            total[arc] < DEMANDS[1],
        )

    designated_carrier = [
        sum(designated[commodity][arc] for commodity in range(3))
        for arc in range(arc_count)
    ]
    for arc in range(arc_count):
        solver.add(lower[arc] <= designated_carrier[arc])
        if designated_carrier[arc] > 1:
            solver.add(z3.Not(thin(arc)))
        if designated_carrier[arc] > 2:
            solver.add(z3.Not(mid(arc)))

    same_carrier = [
        routing
        for routing in routings
        if all(
            sum(routing[commodity][arc] for commodity in range(3))
            == designated_carrier[arc]
            for arc in range(arc_count)
        )
    ]
    for routing in same_carrier:
        shared_blue = [
            mid(arc)
            for arc in range(arc_count)
            if routing[0][arc] + routing[1][arc] == 2
        ]
        solver.add(z3.Or(*shared_blue))

    designated_cost = z3.Sum(*[
        z3.If(
            z3.And(mid(arc), designated_carrier[arc] == 2),
            1,
            0,
        )
        for arc in range(arc_count)
    ])
    designated_overlap_score = z3.Sum(*[
        flow[2][arc]
        for arc in range(arc_count)
        if designated_carrier[arc] > 0
    ]) + z3.Sum(*[
        z3.If(mid(arc), flow[2][arc], 0)
        for arc in range(arc_count)
        if designated_carrier[arc] == 2
    ])
    solver.add(designated_cost >= 1)

    for routing in routings:
        carrier = [
            sum(routing[commodity][arc] for commodity in range(3))
            for arc in range(arc_count)
        ]
        carrier_feasible = z3.And(*(
            [lower[arc] <= carrier[arc] for arc in range(arc_count)]
            + [
                z3.Implies(thin(arc), carrier[arc] <= 1)
                for arc in range(arc_count)
            ]
            + [
                z3.Implies(mid(arc), carrier[arc] <= 2)
                for arc in range(arc_count)
            ]
        ))
        carrier_cost = z3.Sum(*[
            z3.If(z3.And(mid(arc), carrier[arc] == 2), 1, 0)
            for arc in range(arc_count)
        ])
        solver.add(z3.Implies(
            carrier_feasible,
            carrier_cost >= designated_cost,
        ))
        carrier_overlap_score = z3.Sum(*[
            flow[2][arc]
            for arc in range(arc_count)
            if carrier[arc] > 0
        ]) + z3.Sum(*[
            z3.If(mid(arc), flow[2][arc], 0)
            for arc in range(arc_count)
            if carrier[arc] == 2
        ])
        solver.add(z3.Implies(
            z3.And(
                carrier_feasible,
                carrier_cost == designated_cost,
            ),
            carrier_overlap_score <= designated_overlap_score,
        ))

    solver.set(timeout=max(1, round(timeout_seconds * 1000)))
    status = solver.check()
    if status == z3.unsat:
        return None
    if status == z3.unknown:
        raise RuntimeError(f"SMT inconclusive: {solver.reason_unknown()}")

    model = solver.model()
    return Obstruction(
        designated_id=designated_id,
        path_weights=tuple(
            tuple(
                as_fraction(model.eval(value, model_completion=True))
                for value in row
            )
            for row in weights
        ),
        lower=tuple(
            model.eval(value, model_completion=True).as_long()
            for value in lower
        ),
    )


def validate_obstruction(
    obstruction: Obstruction,
    arcs: list[tuple[int, int]],
    paths: list[list[tuple[int, ...]]],
    routings: list[tuple[tuple[int, ...], ...]],
) -> bool:
    """Reconstruct and exhaustively validate a SAT model exactly."""
    inst = q2.Instance(
        nodes=list(range(NODES)),
        arcs=list(arcs),
        source=0,
        terminals=list(TERMINALS),
        demands=list(DEMANDS),
        name="q2-minimum-doubled-mid-smt-obstruction",
    )
    commodity = tuple(
        [
            sum(
                obstruction.path_weights[commodity_id][path_id]
                for path_id, path in enumerate(paths[commodity_id])
                if arc in path
            )
            for arc in range(len(arcs))
        ]
        for commodity_id in range(3)
    )
    for commodity_id, flow in enumerate(commodity):
        if not q2.exact_commodity_flow(inst, tuple(flow), commodity_id):
            raise AssertionError(
                f"invalid reconstructed commodity {commodity_id}"
            )
    data = q2.q2_data(inst, commodity)
    if data.lower != obstruction.lower:
        raise AssertionError("SMT and exact lower counts disagree")

    carriers, routing_count = carrier_gate.carrier_census(
        inst, commodity, routing_limit=10_000
    )
    if carriers is None or routing_count != len(routings) or not carriers:
        raise AssertionError("exact carrier census failed")
    designated = routings[obstruction.designated_id]
    designated_carrier = tuple(
        sum(designated[commodity_id][arc] for commodity_id in range(3))
        for arc in range(len(arcs))
    )
    if designated_carrier not in carriers:
        raise AssertionError("designated SMT carrier is not CAP-feasible")
    minimum = min(row[0] for row in carriers.values())
    designated_row = carriers[designated_carrier]
    if designated_row[0] != minimum or designated_row[1]:
        raise AssertionError(
            "designated carrier is not a bad exact minimizer"
        )
    designated_overlap_score = carrier_gate.third_red_box_overlap_score(
        inst, data, designated_carrier, commodity
    )
    maximum_overlap_score = max(
        carrier_gate.third_red_box_overlap_score(
            inst, data, carrier, commodity
        )
        for carrier, row in carriers.items()
        if row[0] == minimum
    )
    if designated_overlap_score != maximum_overlap_score:
        raise AssertionError(
            "designated carrier does not maximize exact red-box overlap"
        )

    exact, witness, _count = q2.exact_exhaustive_decision(inst, data)
    if exact is None:
        raise AssertionError("bounded SAT model exceeded exact Q2 census")
    if exact is True and witness is None:
        raise AssertionError("exact Q2 decision lost its witness")
    if exact is False and witness is not None:
        raise AssertionError("exact Q2 infeasibility returned a witness")
    return exact


def main() -> None:
    arcs = complete_ordered_arcs()
    arc_index = {arc: index for index, arc in enumerate(arcs)}
    paths = [
        ordered_paths(terminal, arc_index)
        for terminal in TERMINALS
    ]
    vectors = [
        [path_vector(len(arcs), path) for path in row]
        for row in paths
    ]
    routings = list(itertools.product(*vectors))
    for designated_id in range(len(routings)):
        obstruction = solve_designated(
            designated_id,
            routings,
            paths,
            len(arcs),
            timeout_seconds=30.0,
        )
        if obstruction is not None:
            q2_feasible = validate_obstruction(
                obstruction, arcs, paths, routings
            )
            print(
                "minimum-doubled-mid red-box-overlap selector: "
                "SAT exact bounded obstruction"
            )
            print(
                "classification: "
                + (
                    "selector-only obstruction; unrestricted Q2 feasible"
                    if q2_feasible
                    else "exact bounded Q2 counterexample"
                )
            )
            print(obstruction)
            raise SystemExit(1)

    print(
        "minimum-doubled-mid red-box-overlap selector: UNSAT for all "
        f"{len(routings)} designated path triples"
    )
    print(
        "scope: complete ordered five-vertex DAG, terminals=(2,3,4), "
        "demands=(5,4,3); bounded evidence only"
    )


if __name__ == "__main__":
    main()
