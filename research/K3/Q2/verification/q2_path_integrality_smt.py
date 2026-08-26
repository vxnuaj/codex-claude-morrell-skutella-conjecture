# /// script
# requires-python = ">=3.13"
# dependencies = [
#   "z3-solver>=4.15.3.0",
# ]
# ///
"""Seek a pure fractional/integral gap in the abstract Q2 path system.

This is deliberately weaker than the real Q2 setting.  It retains only
the literal labelled-path constraints:

* three unit path flows from one source to three distinct terminals;
* a lower multiplicity ``L`` on every arc;
* total capacity one on thin arcs; and
* capacity one for the first two terminal labels on mid arcs.

The arc classes and lower counts are synthesized.  No fractional-flow
window identities, CAP theorem, ENTRY-COUNT theorem, or demand values are
assumed.  Thus:

* SAT gives an exact abstract integrality-gap pattern, not a Q2
  counterexample;
* UNSAT proves only that no such pattern occurs in the selected bounded
  ordered topology.

The point of the gate is to test the possible proof route

    fractional labelled feasibility  ==>  integral labelled feasibility.

If that implication already fails abstractly, a Q2 proof must use more of
the window structure.  If it repeatedly survives, one may look for a
general polymatroidal or submodular-flow integrality theorem.
"""

from __future__ import annotations

import argparse
import itertools
from dataclasses import dataclass
from fractions import Fraction

import z3


THIN = 0
MID = 1
FAT = 2


def complete_ordered_arcs(node_count: int) -> list[tuple[int, int]]:
    return [
        (tail, head)
        for tail in range(node_count)
        for head in range(tail + 1, node_count)
    ]


def ordered_paths(
    terminal: int,
    arc_index: dict[tuple[int, int], int],
) -> list[tuple[int, ...]]:
    interior = list(range(1, terminal))
    result: list[tuple[int, ...]] = []
    for mask in range(1 << len(interior)):
        vertices = [0]
        vertices.extend(
            vertex
            for bit, vertex in enumerate(interior)
            if mask & (1 << bit)
        )
        vertices.append(terminal)
        result.append(tuple(
            arc_index[(vertices[index], vertices[index + 1])]
            for index in range(len(vertices) - 1)
        ))
    return result


def as_fraction(value: z3.ArithRef) -> Fraction:
    if not z3.is_rational_value(value):
        raise TypeError(f"expected exact rational, got {value}")
    return Fraction(value.numerator_as_long(), value.denominator_as_long())


@dataclass(frozen=True)
class Gap:
    nodes: int
    terminals: tuple[int, int, int]
    arcs: tuple[tuple[int, int], ...]
    enabled: tuple[bool, ...]
    classes: tuple[int, ...]
    lower: tuple[int, ...]
    path_weights: tuple[tuple[Fraction, ...], ...]


def solve_gap(
    node_count: int,
    terminals: tuple[int, int, int],
    timeout_seconds: float,
) -> Gap | None:
    if len(set(terminals)) != 3:
        raise ValueError("terminals must be distinct")
    if any(terminal <= 0 or terminal >= node_count for terminal in terminals):
        raise ValueError("terminal ranks must lie in 1..node_count-1")

    arcs = complete_ordered_arcs(node_count)
    arc_index = {arc: index for index, arc in enumerate(arcs)}
    paths = [
        ordered_paths(terminal, arc_index)
        for terminal in terminals
    ]
    routings = itertools.product(*paths)

    enabled = [z3.Bool(f"enabled_{arc}") for arc in range(len(arcs))]
    arc_class = [z3.Int(f"class_{arc}") for arc in range(len(arcs))]
    lower = [z3.Int(f"lower_{arc}") for arc in range(len(arcs))]
    weights = [
        [
            z3.Real(f"weight_{commodity}_{path_id}")
            for path_id in range(len(path_list))
        ]
        for commodity, path_list in enumerate(paths)
    ]
    solver = z3.Solver()

    for arc in range(len(arcs)):
        solver.add(arc_class[arc] >= THIN, arc_class[arc] <= FAT)
        solver.add(lower[arc] >= 0, lower[arc] <= 3)
        solver.add(z3.Implies(
            arc_class[arc] == THIN,
            lower[arc] == 0,
        ))
        solver.add(z3.Implies(
            arc_class[arc] == MID,
            lower[arc] <= 1,
        ))

    for commodity, row in enumerate(weights):
        solver.add(*(weight >= 0 for weight in row))
        solver.add(z3.Sum(*row) == 1)

    path_uses = [
        [
            [
                path_id
                for path_id, path in enumerate(paths[commodity])
                if arc in path
            ]
            for arc in range(len(arcs))
        ]
        for commodity in range(3)
    ]
    fractional_arc_flow = [
        [
            z3.Sum(*(
                weights[commodity][path_id]
                for path_id in path_uses[commodity][arc]
            ))
            for arc in range(len(arcs))
        ]
        for commodity in range(3)
    ]

    for arc in range(len(arcs)):
        total = z3.Sum(*(
            fractional_arc_flow[commodity][arc]
            for commodity in range(3)
        ))

        # Work without loss on the exact positive support of the
        # synthesized fractional solution.
        solver.add(enabled[arc] == (total > 0))
        solver.add(total >= lower[arc])
        solver.add(z3.Implies(
            arc_class[arc] == THIN,
            total <= 1,
        ))
        solver.add(z3.Implies(
            arc_class[arc] == MID,
            fractional_arc_flow[0][arc]
            + fractional_arc_flow[1][arc] <= 1,
        ))

    # Every integral labelled path triple on the synthesized support must
    # violate at least one literal row.
    for routing in routings:
        used = [set(path) for path in routing]
        failures: list[z3.BoolRef] = [
            z3.Not(enabled[arc])
            for path in routing
            for arc in path
        ]
        for arc in range(len(arcs)):
            p1, p2, p3 = (
                int(arc in used[commodity])
                for commodity in range(3)
            )
            total = p1 + p2 + p3
            failures.append(lower[arc] > total)
            if total >= 2:
                failures.append(arc_class[arc] == THIN)
            if p1 and p2:
                failures.append(arc_class[arc] == MID)
        solver.add(z3.Or(*failures))

    solver.set(timeout=max(1, round(timeout_seconds * 1000)))
    status = solver.check()
    if status == z3.unsat:
        return None
    if status == z3.unknown:
        raise RuntimeError(f"SMT inconclusive: {solver.reason_unknown()}")

    model = solver.model()
    return Gap(
        nodes=node_count,
        terminals=terminals,
        arcs=tuple(arcs),
        enabled=tuple(
            z3.is_true(model.eval(value, model_completion=True))
            for value in enabled
        ),
        classes=tuple(
            model.eval(value, model_completion=True).as_long()
            for value in arc_class
        ),
        lower=tuple(
            model.eval(value, model_completion=True).as_long()
            for value in lower
        ),
        path_weights=tuple(
            tuple(
                as_fraction(model.eval(value, model_completion=True))
                for value in row
            )
            for row in weights
        ),
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nodes", type=int, default=5)
    parser.add_argument("--terminals", default="2,3,4")
    parser.add_argument("--timeout", type=float, default=60.0)
    parser.add_argument(
        "--all-terminal-placements",
        action="store_true",
        help=(
            "check every placement, modulo symmetry between terminals "
            "one and two"
        ),
    )
    args = parser.parse_args()

    if args.all_terminal_placements:
        terminal_cases = [
            (blue[0], blue[1], red)
            for triple in itertools.combinations(range(1, args.nodes), 3)
            for red in triple
            for blue in [
                tuple(vertex for vertex in triple if vertex != red)
            ]
        ]
    else:
        terminals = tuple(
            int(value) for value in args.terminals.split(",")
        )
        if len(terminals) != 3:
            raise ValueError("expected three comma-separated terminal ranks")
        terminal_cases = [terminals]

    result: Gap | None = None
    for case_id, terminals in enumerate(terminal_cases, start=1):
        result = solve_gap(args.nodes, terminals, args.timeout)
        if result is not None:
            print(
                "first SAT placement "
                f"{case_id}/{len(terminal_cases)}: {terminals}"
            )
            break
        print(
            f"UNSAT placement {case_id}/{len(terminal_cases)}: "
            f"{terminals}",
            flush=True,
        )

    if result is None:
        print(
            "abstract Q2 path integrality gap: UNSAT for "
            f"{len(terminal_cases)} terminal placements"
        )
        return

    labels = {THIN: "thin", MID: "mid", FAT: "fat"}
    print("abstract Q2 path integrality gap: SAT")
    print(f"nodes={result.nodes}; terminals={result.terminals}")
    for commodity, row in enumerate(result.path_weights, start=1):
        nonzero = [
            (path_id, value)
            for path_id, value in enumerate(row)
            if value
        ]
        print(f"commodity {commodity} path weights={nonzero}")
    for arc, endpoints in enumerate(result.arcs):
        if result.enabled[arc]:
            print(
                f"arc {arc} {endpoints}: "
                f"class={labels[result.classes[arc]]}, "
                f"lower={result.lower[arc]}"
            )


if __name__ == "__main__":
    main()
