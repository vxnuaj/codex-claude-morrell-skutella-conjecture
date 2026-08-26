# /// script
# requires-python = ">=3.13"
# dependencies = [
#   "z3-solver>=4.15.3.0",
# ]
# ///
"""Sparse-topology falsifier for abstract Q2 path integrality.

For each random ordered DAG, this script synthesizes integral arc
classes/lower counts and a feasible *fractional* labelled three-flow,
while requiring every integral labelled path triple to violate a row.

SAT refutes only the generic implication

    fractional literal Q2 system => integral literal Q2 system.

The synthesized classes and lower counts need not come from the
Morell--Skutella window formulas, so SAT is not a Q2-09 counterexample.
UNSAT on finitely many graphs is computational evidence only.
"""

from __future__ import annotations

import argparse
import itertools
import random
from fractions import Fraction

import z3


THIN = 0
MID = 1
FAT = 2


def all_paths(
    node_count: int,
    arcs: list[tuple[int, int]],
    terminal: int,
    limit: int,
) -> list[tuple[int, ...]]:
    outgoing: list[list[tuple[int, int]]] = [
        [] for _ in range(node_count)
    ]
    for arc, (tail, head) in enumerate(arcs):
        outgoing[tail].append((arc, head))
    result: list[tuple[int, ...]] = []

    def visit(vertex: int, path: tuple[int, ...]) -> None:
        if len(result) > limit:
            return
        if vertex == terminal:
            result.append(path)
            return
        for arc, head in outgoing[vertex]:
            visit(head, path + (arc,))

    visit(0, ())
    if len(result) > limit:
        raise RuntimeError("path limit exceeded")
    return result


def exact_fraction(value: z3.ArithRef) -> Fraction:
    if not z3.is_rational_value(value):
        raise TypeError(f"expected rational model value, got {value}")
    return Fraction(
        value.numerator_as_long(), value.denominator_as_long()
    )


def solve_graph(
    node_count: int,
    arcs: list[tuple[int, int]],
    terminals: tuple[int, int, int],
    path_limit: int,
    timeout_seconds: float,
) -> dict:
    paths = [
        all_paths(node_count, arcs, terminal, path_limit)
        for terminal in terminals
    ]
    if any(not row for row in paths):
        return {"status": "invalid-no-terminal-path"}
    routing_count = len(paths[0]) * len(paths[1]) * len(paths[2])
    if routing_count > path_limit**2:
        return {
            "status": "skipped-routing-limit",
            "path_counts": tuple(map(len, paths)),
            "routing_count": routing_count,
        }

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
            arc_class[arc] == THIN, lower[arc] == 0
        ))
        solver.add(z3.Implies(
            arc_class[arc] == MID, lower[arc] <= 1
        ))
    for row in weights:
        solver.add(*(weight >= 0 for weight in row))
        solver.add(z3.Sum(*row) == 1)

    fractional = [
        [
            z3.Sum(*(
                weights[commodity][path_id]
                for path_id, path in enumerate(paths[commodity])
                if arc in path
            ))
            for arc in range(len(arcs))
        ]
        for commodity in range(3)
    ]
    for arc in range(len(arcs)):
        total = z3.Sum(*(fractional[i][arc] for i in range(3)))
        solver.add(total >= lower[arc])
        solver.add(z3.Implies(
            arc_class[arc] == THIN, total <= 1
        ))
        solver.add(z3.Implies(
            arc_class[arc] == MID,
            fractional[0][arc] + fractional[1][arc] <= 1,
        ))

    for routing in itertools.product(*paths):
        used = [set(path) for path in routing]
        failures: list[z3.BoolRef] = []
        for arc in range(len(arcs)):
            values = [
                int(arc in used[commodity])
                for commodity in range(3)
            ]
            total = sum(values)
            failures.append(lower[arc] > total)
            if total >= 2:
                failures.append(arc_class[arc] == THIN)
            if values[0] and values[1]:
                failures.append(arc_class[arc] == MID)
        solver.add(z3.Or(*failures))

    solver.set(timeout=max(1, round(timeout_seconds * 1000)))
    status = solver.check()
    base = {
        "smt_status": str(status),
        "nodes": node_count,
        "arcs": arcs,
        "terminals": terminals,
        "path_counts": tuple(map(len, paths)),
        "routing_count": routing_count,
    }
    if status == z3.unsat:
        return base | {"status": "no-abstract-gap-on-graph"}
    if status == z3.unknown:
        return base | {
            "status": "inconclusive",
            "reason": solver.reason_unknown(),
        }

    model = solver.model()
    classes = tuple(
        model.eval(value, model_completion=True).as_long()
        for value in arc_class
    )
    lower_values = tuple(
        model.eval(value, model_completion=True).as_long()
        for value in lower
    )
    weight_values = tuple(
        tuple(
            exact_fraction(model.eval(value, model_completion=True))
            for value in row
        )
        for row in weights
    )

    # Independent exact checks of the fractional witness and every
    # integral routing.
    arc_flow = [
        [
            sum(
                weight_values[commodity][path_id]
                for path_id, path in enumerate(paths[commodity])
                if arc in path
            )
            for arc in range(len(arcs))
        ]
        for commodity in range(3)
    ]
    for arc in range(len(arcs)):
        total = sum(arc_flow[i][arc] for i in range(3))
        assert total >= lower_values[arc]
        if classes[arc] == THIN:
            assert total <= 1
        if classes[arc] == MID:
            assert arc_flow[0][arc] + arc_flow[1][arc] <= 1
    for routing in itertools.product(*paths):
        used = [set(path) for path in routing]
        assert any(
            lower_values[arc]
                > sum(arc in used[i] for i in range(3))
            or (
                classes[arc] == THIN
                and sum(arc in used[i] for i in range(3)) >= 2
            )
            or (
                classes[arc] == MID
                and arc in used[0]
                and arc in used[1]
            )
            for arc in range(len(arcs))
        )

    return base | {
        "status": "exact-abstract-integrality-gap",
        "classes": classes,
        "lower": lower_values,
        "path_weights": tuple(
            tuple(str(value) for value in row)
            for row in weight_values
        ),
    }


def random_graph(
    rng: random.Random,
    node_count: int,
    probability: float,
    terminals: tuple[int, int, int],
) -> list[tuple[int, int]]:
    arcs = [
        (tail, head)
        for tail in range(node_count)
        for head in range(tail + 1, node_count)
        if rng.random() < probability
    ]
    for terminal in terminals:
        if (0, terminal) not in arcs:
            arcs.append((0, terminal))
    arcs.sort()
    return arcs


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=20260725)
    parser.add_argument("--graphs", type=int, default=100)
    parser.add_argument("--nodes", type=int, default=9)
    parser.add_argument("--probability", type=float, default=0.35)
    parser.add_argument("--path-limit", type=int, default=120)
    parser.add_argument("--timeout", type=float, default=30.0)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    counts: dict[str, int] = {}
    for graph_id in range(args.graphs):
        terminals = tuple(
            sorted(rng.sample(range(1, args.nodes), 3))
        )
        arcs = random_graph(
            rng, args.nodes, args.probability, terminals
        )
        try:
            result = solve_graph(
                args.nodes,
                arcs,
                terminals,
                args.path_limit,
                args.timeout,
            )
        except RuntimeError:
            result = {"status": "skipped-path-limit"}
        status = result["status"]
        counts[status] = counts.get(status, 0) + 1
        if status != "no-abstract-gap-on-graph":
            print(f"[{graph_id + 1}/{args.graphs}] {result}", flush=True)
        if status == "exact-abstract-integrality-gap":
            raise SystemExit(1)

    print(
        "abstract sparse integrality search: "
        f"graphs={args.graphs}; counts={counts}"
    )
    print("finite UNSAT results are evidence only, never a theorem")
    if any(status != "no-abstract-gap-on-graph" for status in counts):
        raise SystemExit(2)


if __name__ == "__main__":
    main()
