# /// script
# requires-python = ">=3.13"
# dependencies = [
#   "highspy>=1.11",
#   "numpy>=2.2",
#   "scipy>=1.15",
#   "z3-solver>=4.15.3.0",
# ]
# ///
"""Exact bounded-topology synthesis for a Q2-09 counterexample.

Unlike ``pc2_smt.py``, this script does not fix the graph.  For a fixed
number of topologically ordered vertices, fixed terminal ranks, and fixed
demands, it quantifies over

* every simple directed subgraph of the complete ordered DAG;
* every rational three-commodity flow on that subgraph; and
* the exact negation of Q2 for every available labelled path triple.

The graph is restricted without loss to the positive aggregate support:
an enabled arc has positive aggregate fractional flow and every disabled
arc has zero flow.  If a counterexample had an unused graph arc, deleting
that arc preserves the fractional flow and cannot create a new routing.

Thus ``unsat`` is an exact exhaustive result for the selected vertex
count, terminal ranks, demand triple, and simple ordered-DAG model.
It is not a proof for larger graphs, parallel arcs, or other demands.
``sat`` is independently reconstructed using ``Fraction`` and checked by
enumerating every path triple in the resulting graph.
"""

from __future__ import annotations

import argparse
import itertools
import pathlib
import sys
from fractions import Fraction as F

import z3


THIS_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(THIS_DIR))

import pc2_falsifier as q2  # noqa: E402
from usflow import Instance  # noqa: E402


def z3_fraction(value: F) -> z3.RatNumRef:
    """Embed an exact Python rational into Z3."""
    return z3.Q(value.numerator, value.denominator)


def model_fraction(model: z3.ModelRef, value: z3.ArithRef) -> F:
    """Extract an exact rational value from a Z3 model."""
    exact = model.eval(value, model_completion=True)
    if not z3.is_rational_value(exact):
        raise TypeError(f"expected rational model value, got {exact}")
    return F(exact.numerator_as_long(), exact.denominator_as_long())


def complete_ordered_arcs(node_count: int) -> list[tuple[int, int]]:
    """All arcs of the complete DAG in its fixed topological order."""
    return [
        (tail, head)
        for tail in range(node_count)
        for head in range(tail + 1, node_count)
    ]


def ordered_paths(
    terminal: int,
    arc_index: dict[tuple[int, int], int],
) -> list[tuple[int, ...]]:
    """Every source-zero path to ``terminal`` in the complete ordered DAG."""
    paths: list[tuple[int, ...]] = []
    interior = list(range(1, terminal))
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


def exact_graph_counterexample_formula(
    node_count: int,
    terminals: tuple[int, int, int],
    demands: tuple[F, F, F],
    restrict_terminal_three_support: bool = False,
) -> tuple[
    z3.Solver,
    list[tuple[int, int]],
    list[z3.BoolRef],
    list[list[z3.ArithRef]],
    list[list[tuple[int, ...]]],
    int,
]:
    """Build the exact existential counterexample formula."""
    if node_count < 4:
        raise ValueError("at least source plus three vertices are required")
    if len(set(terminals)) != 3:
        raise ValueError("the three terminal ranks must be distinct")
    if any(terminal <= 0 or terminal >= node_count for terminal in terminals):
        raise ValueError("terminal ranks must lie in 1..node_count-1")
    d1, d2, c = demands
    if not (d1 >= d2 > c > 0 and d1 < 2 * c and d2 < 2 * c):
        raise ValueError("demands must be in the open m=q=1 regime")

    arcs = complete_ordered_arcs(node_count)
    arc_index = {arc: index for index, arc in enumerate(arcs)}
    enabled = [z3.Bool(f"edge_{index}") for index in range(len(arcs))]
    flow = [
        [
            z3.Real(f"x_{commodity}_{arc}")
            for arc in range(len(arcs))
        ]
        for commodity in range(3)
    ]
    solver = z3.Solver()

    for commodity in range(3):
        demand = z3_fraction(demands[commodity])
        for arc in range(len(arcs)):
            solver.add(flow[commodity][arc] >= 0)
            solver.add(
                flow[commodity][arc]
                <= z3.If(enabled[arc], demand, z3.RealVal(0))
            )
        for vertex in range(node_count):
            divergence = z3.Sum(*(
                [
                    flow[commodity][arc]
                    for arc, (tail, _head) in enumerate(arcs)
                    if tail == vertex
                ]
                + [
                    -flow[commodity][arc]
                    for arc, (_tail, head) in enumerate(arcs)
                    if head == vertex
                ]
            ))
            wanted = (
                demand
                if vertex == 0
                else -demand
                if vertex == terminals[commodity]
                else z3.RealVal(0)
            )
            solver.add(divergence == wanted)

    total = [
        z3.Sum(*(flow[commodity][arc] for commodity in range(3)))
        for arc in range(len(arcs))
    ]
    for arc in range(len(arcs)):
        # WLOG the synthesized graph is exactly the aggregate support.
        solver.add(enabled[arc] == (total[arc] > 0))

    rho1 = d1 - c
    rounded = [
        z3_fraction(c / d1) * flow[0][arc]
        + z3_fraction(c / d2) * flow[1][arc]
        + flow[2][arc]
        for arc in range(len(arcs))
    ]
    paths = [
        ordered_paths(terminal, arc_index)
        for terminal in terminals
    ]

    routing_count = 0
    for routing in itertools.product(*paths):
        routing_count += 1
        used = [set(path) for path in routing]
        available = z3.And(*(
            enabled[arc]
            for path in routing
            for arc in path
        ))
        failures: list[z3.BoolRef] = []
        if restrict_terminal_three_support:
            failures.extend(
                flow[2][arc] == 0
                for arc in routing[2]
            )
        for arc in range(len(arcs)):
            p1, p2, p3 = (
                int(arc in used[commodity])
                for commodity in range(3)
            )
            multiplicity = p1 + p2 + p3
            threshold = z3_fraction(c * (multiplicity + 1))

            # x' + ell = max(x', total-rho1), so these are exactly
            # the two strict branches of lower-window failure.
            failures.append(rounded[arc] > threshold)
            failures.append(
                total[arc] - z3_fraction(rho1) > threshold
            )
            if p1 and p2:
                failures.append(total[arc] < z3_fraction(d2))
            if p3 and (p1 or p2):
                failures.append(total[arc] < z3_fraction(c))

        solver.add(z3.Or(z3.Not(available), *failures))

    return solver, arcs, enabled, flow, paths, routing_count


def solve_bounded_topology(
    node_count: int,
    terminals: tuple[int, int, int],
    demands: tuple[F, F, F],
    timeout_seconds: float,
    random_seed: int,
    restrict_terminal_three_support: bool = False,
) -> dict:
    """Solve and independently certify one bounded-topology formula."""
    (
        solver,
        potential_arcs,
        enabled,
        flow,
        paths,
        routing_count,
    ) = exact_graph_counterexample_formula(
        node_count,
        terminals,
        demands,
        restrict_terminal_three_support,
    )
    solver.set(timeout=max(1, round(timeout_seconds * 1000)))
    solver.set(random_seed=random_seed)
    status = solver.check()
    result = {
        "nodes": node_count,
        "terminal_ranks": terminals,
        "demands": tuple(str(value) for value in demands),
        "complete_paths": tuple(len(row) for row in paths),
        "complete_routings": routing_count,
        "smt_status": str(status),
    }
    if status == z3.unsat:
        result["status"] = "no-counterexample-in-bounded-topology"
        return result
    if status == z3.unknown:
        result["status"] = "inconclusive"
        result["reason"] = solver.reason_unknown()
        return result

    model = solver.model()
    selected_indices = [
        arc
        for arc in range(len(potential_arcs))
        if z3.is_true(model.eval(enabled[arc], model_completion=True))
    ]
    index_in_selected = {
        potential: selected
        for selected, potential in enumerate(selected_indices)
    }
    selected_arcs = [potential_arcs[arc] for arc in selected_indices]
    nodes = [f"v{vertex}" for vertex in range(node_count)]
    inst = Instance(
        nodes=nodes,
        arcs=[
            (nodes[tail], nodes[head])
            for tail, head in selected_arcs
        ],
        source=nodes[0],
        terminals=[nodes[terminal] for terminal in terminals],
        demands=list(demands),
        name=(
            f"q2-graph-smt-n{node_count}-"
            + "-".join(map(str, terminals))
        ),
    )
    commodity = tuple(
        [
            model_fraction(model, flow[commodity_id][potential])
            for potential in selected_indices
        ]
        for commodity_id in range(3)
    )
    data = q2.q2_data(inst, commodity)
    for commodity_id, values in enumerate(commodity):
        if not q2.exact_commodity_flow(inst, tuple(values), commodity_id):
            raise AssertionError(
                f"SMT model has invalid commodity flow {commodity_id}"
            )
    exact, witness, actual_routings = q2.exact_exhaustive_decision(
        inst,
        data,
        max_routings=routing_count,
        restrict_terminal_three_support=restrict_terminal_three_support,
    )
    if exact is not False or witness is not None:
        raise AssertionError(
            "bounded-topology SMT model failed independent enumeration"
        )

    result.update(
        {
            "status": (
                "exact-support-obstruction"
                if restrict_terminal_three_support
                else "exact-counterexample"
            ),
            "enabled_arcs": len(selected_arcs),
            "actual_paths": tuple(len(row) for row in inst.paths()),
            "actual_routings": actual_routings,
            "instance_json": inst.to_json(),
            "commodity": [
                [str(value) for value in row]
                for row in commodity
            ],
        }
    )
    return result


def parse_demands(text: str) -> tuple[F, F, F]:
    values = tuple(F(value.strip()) for value in text.split(","))
    if len(values) != 3:
        raise argparse.ArgumentTypeError("expected d1,d2,d3")
    return values


def parse_terminals(text: str) -> tuple[int, int, int]:
    values = tuple(int(value.strip()) for value in text.split(","))
    if len(values) != 3:
        raise argparse.ArgumentTypeError("expected t1,t2,t3 ranks")
    return values


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nodes", type=int, default=6)
    parser.add_argument("--terminals", type=parse_terminals, default=(3, 4, 5))
    parser.add_argument("--demands", type=parse_demands, default=(F(5), F(4), F(3)))
    parser.add_argument("--timeout", type=float, default=300.0)
    parser.add_argument("--seed", type=int, default=20260725)
    parser.add_argument(
        "--all-terminal-orders",
        action="store_true",
        help="run all label permutations of the supplied terminal ranks",
    )
    parser.add_argument(
        "--all-terminal-ranks",
        action="store_true",
        help=(
            "run every ordered triple of distinct non-source ranks; "
            "this supersedes --all-terminal-orders"
        ),
    )
    parser.add_argument(
        "--restrict-terminal-three-support",
        action="store_true",
    )
    args = parser.parse_args()

    if args.all_terminal_ranks:
        terminal_orders = list(itertools.permutations(
            range(1, args.nodes), 3
        ))
    elif args.all_terminal_orders:
        terminal_orders = sorted(set(itertools.permutations(args.terminals)))
    else:
        terminal_orders = [args.terminals]
    counts: dict[str, int] = {}
    for index, terminals in enumerate(terminal_orders):
        result = solve_bounded_topology(
            args.nodes,
            terminals,
            args.demands,
            args.timeout,
            args.seed + index,
            args.restrict_terminal_three_support,
        )
        status = result["status"]
        counts[status] = counts.get(status, 0) + 1
        print(f"[{index + 1}/{len(terminal_orders)}] {result}", flush=True)
        if status in {"exact-counterexample", "exact-support-obstruction"}:
            raise SystemExit(1)

    print(f"Q2 bounded-topology SMT summary: {counts}")
    print(
        "bounded simple-DAG exhaustion is scoped evidence, "
        "not an all-instance proof of Q2-09"
    )
    if any(
        status != "no-counterexample-in-bounded-topology"
        for status in counts
    ):
        raise SystemExit(2)


if __name__ == "__main__":
    main()
