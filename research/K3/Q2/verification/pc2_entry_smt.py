# /// script
# requires-python = ">=3.13"
# dependencies = [
#   "highspy>=1.11",
#   "numpy>=2.2",
#   "scipy>=1.15",
#   "z3-solver>=4.15.3.0",
# ]
# ///
"""Exact bounded-topology falsifier for Q2 single-cut candidates.

ENTRY-COUNT is the prospective auxiliary statement

    v0(S) <= #{a in delta^-(S) : L(a) >= 1}

for every finite-cap cut.  It would establish a path-independent
two-unit residual box, but would not establish Q2-09 by itself.

For fixed vertex count, terminal ranks, and demands, this script ranges
over every simple ordered support DAG, every exact rational commodity
flow, and one existentially selected violating cut.  SAT models are
reconstructed and checked by the independent ``Fraction`` cut checker.
UNSAT is scoped only to the selected bounded topology and demands.

The same exact flow/cut synthesis can also test:

* SINGLE-CUT: every finite-cap cut is cleared by some path that may
  depend on the cut;
* POSITIVE-E-MINUS-ONE: on a baseline-positive cut, some path has
  relief at least the number of lower-positive entries minus one; and
* EQUALITY: if the deficit equals the number of lower-positive entries,
  some path uses all of them without a net thin-exit loss.

The latter two are prospective proof auxiliaries only.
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

import pc2_candidate_lemmas as candidates  # noqa: E402
import pc2_falsifier as q2  # noqa: E402
import pc2_graph_smt as graph_smt  # noqa: E402
from usflow import Instance  # noqa: E402


def exact_entry_count_formula(
    node_count: int,
    terminals: tuple[int, int, int],
    demands: tuple[F, F, F],
    candidate: str = "entry-count",
) -> tuple[
    z3.Solver,
    list[tuple[int, int]],
    list[z3.BoolRef],
    list[list[z3.ArithRef]],
    list[z3.BoolRef],
]:
    """Build the exact existential negation of one candidate."""
    if len(set(terminals)) != 3:
        raise ValueError("terminal ranks must be distinct")
    if any(terminal <= 0 or terminal >= node_count for terminal in terminals):
        raise ValueError("terminal ranks must lie in 1..node_count-1")
    d1, d2, c = demands
    if not (d1 >= d2 > c > 0 and d1 < 2 * c and d2 < 2 * c):
        raise ValueError("demands must lie in the open m=q=1 regime")

    arcs = graph_smt.complete_ordered_arcs(node_count)
    enabled = [z3.Bool(f"edge_{arc}") for arc in range(len(arcs))]
    flow = [
        [
            z3.Real(f"x_{commodity}_{arc}")
            for arc in range(len(arcs))
        ]
        for commodity in range(3)
    ]
    inside = [z3.Bool(f"inside_{vertex}") for vertex in range(node_count)]
    solver = z3.Solver()

    for commodity in range(3):
        demand = graph_smt.z3_fraction(demands[commodity])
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
        solver.add(enabled[arc] == (total[arc] > 0))

    rho1 = d1 - c
    rounded = [
        graph_smt.z3_fraction(c / d1) * flow[0][arc]
        + graph_smt.z3_fraction(c / d2) * flow[1][arc]
        + flow[2][arc]
        for arc in range(len(arcs))
    ]
    hard_value = [
        z3.If(
            rounded[arc] >= total[arc] - graph_smt.z3_fraction(rho1),
            rounded[arc],
            total[arc] - graph_smt.z3_fraction(rho1),
        )
        for arc in range(len(arcs))
    ]
    lower = [z3.Int(f"lower_{arc}") for arc in range(len(arcs))]
    for arc in range(len(arcs)):
        solver.add(lower[arc] >= 0, lower[arc] <= 3)
        solver.add(
            hard_value[arc]
            <= graph_smt.z3_fraction(c) * (lower[arc] + 1)
        )
        solver.add(z3.Or(
            lower[arc] == 0,
            hard_value[arc]
            > graph_smt.z3_fraction(c) * lower[arc],
        ))

    entries: list[z3.BoolRef] = []
    exits: list[z3.BoolRef] = []
    for arc, (tail, head) in enumerate(arcs):
        entry = z3.And(
            enabled[arc],
            z3.Not(inside[tail]),
            inside[head],
        )
        exit_arc = z3.And(
            enabled[arc],
            inside[tail],
            z3.Not(inside[head]),
        )
        entries.append(entry)
        exits.append(exit_arc)
        solver.add(z3.Implies(
            exit_arc,
            total[arc] < graph_smt.z3_fraction(d2),
        ))

    balance = (
        2 * z3.If(inside[0], 1, 0)
        - z3.If(inside[terminals[0]], 1, 0)
        - z3.If(inside[terminals[1]], 1, 0)
    )
    lower_in = z3.Sum(*(
        z3.If(entries[arc], lower[arc], 0)
        for arc in range(len(arcs))
    ))
    exit_count = z3.Sum(*(
        z3.If(exits[arc], 1, 0)
        for arc in range(len(arcs))
    ))
    positive_entries = z3.Sum(*(
        z3.If(z3.And(entries[arc], lower[arc] >= 1), 1, 0)
        for arc in range(len(arcs))
    ))
    deficit = balance + lower_in - exit_count
    if candidate == "entry-count":
        solver.add(deficit > positive_entries)
    else:
        arc_index = {arc: index for index, arc in enumerate(arcs)}
        terminal_three_paths = graph_smt.ordered_paths(
            terminals[2], arc_index
        )
        if candidate == "single-cut":
            target = deficit
        elif candidate == "positive-e-minus-one":
            solver.add(deficit > 0)
            target = positive_entries - 1
        elif candidate == "equality":
            solver.add(deficit == positive_entries)
            target = positive_entries
        else:
            raise ValueError(f"unknown candidate {candidate!r}")

        for path in terminal_three_paths:
            path_set = set(path)
            available = z3.And(*(enabled[arc] for arc in path))
            usable_entries = z3.Sum(*(
                z3.If(
                    z3.And(entries[arc], lower[arc] >= 1),
                    1,
                    0,
                )
                for arc in path_set
            ))
            thin_path_exits = z3.Sum(*(
                z3.If(
                    z3.And(
                        exits[arc],
                        total[arc] < graph_smt.z3_fraction(c),
                    ),
                    1,
                    0,
                )
                for arc in path_set
            ))
            solver.add(z3.Implies(
                available,
                usable_entries - thin_path_exits < target,
            ))
    return solver, arcs, enabled, flow, inside


def solve_entry_count(
    node_count: int,
    terminals: tuple[int, int, int],
    demands: tuple[F, F, F],
    timeout_seconds: float,
    random_seed: int,
    candidate: str = "entry-count",
) -> dict:
    """Solve and independently certify one bounded candidate formula."""
    solver, potential_arcs, enabled, flow, inside = (
        exact_entry_count_formula(
            node_count, terminals, demands, candidate
        )
    )
    solver.set(timeout=max(1, round(timeout_seconds * 1000)))
    solver.set(random_seed=random_seed)
    status = solver.check()
    result = {
        "nodes": node_count,
        "terminal_ranks": terminals,
        "demands": tuple(str(value) for value in demands),
        "smt_status": str(status),
    }
    if status == z3.unsat:
        result["status"] = f"{candidate}-holds-in-bounded-topology"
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
    nodes = [f"v{vertex}" for vertex in range(node_count)]
    inst = Instance(
        nodes=nodes,
        arcs=[
            (nodes[potential_arcs[arc][0]], nodes[potential_arcs[arc][1]])
            for arc in selected_indices
        ],
        source=nodes[0],
        terminals=[nodes[terminal] for terminal in terminals],
        demands=list(demands),
        name=f"entry-smt-n{node_count}-" + "-".join(map(str, terminals)),
    )
    commodity = tuple(
        [
            graph_smt.model_fraction(model, flow[commodity_id][arc])
            for arc in selected_indices
        ]
        for commodity_id in range(3)
    )
    data = q2.q2_data(inst, commodity)
    selected_set = {
        nodes[vertex]
        for vertex in range(node_count)
        if z3.is_true(model.eval(inside[vertex], model_completion=True))
    }
    if candidate == "entry-count":
        all_failures = candidates.entry_count_failures(
            inst,
            data,
            stop_after=1 << node_count,
        )
    elif candidate == "single-cut":
        all_failures = candidates.single_cut_max_relief_failures(
            inst,
            data,
            stop_after=1 << node_count,
        )
    else:
        # The two structural candidates are checked directly below.
        all_failures = []
        path_vectors = [
            q2.path_tuple_to_vector(inst, path)
            for path in inst.paths()[2]
        ]
        for cut in candidates.cut_data(inst, data):
            entries_here = cut["entries"]
            positive_entries_here = sum(
                data.lower[arc] >= 1 for arc in entries_here
            )
            maximum = max(
                sum(
                    vector[arc]
                    for arc in entries_here
                    if data.lower[arc] >= 1
                )
                - sum(
                    vector[arc] for arc in cut["thin_exits"]
                )
                for vector in path_vectors
            )
            failed = (
                candidate == "positive-e-minus-one"
                and cut["deficit"] > 0
                and maximum < positive_entries_here - 1
            ) or (
                candidate == "equality"
                and cut["deficit"] == positive_entries_here
                and maximum < positive_entries_here
            )
            if failed:
                all_failures.append({
                    "name": inst.name,
                    "set": sorted(map(str, cut["set"])),
                    "deficit": cut["deficit"],
                    "positive_entries": positive_entries_here,
                    "maximum_path_relief": maximum,
                })
    matching = [
        failure
        for failure in all_failures
        if set(failure["set"]) == selected_set
    ]
    if not matching:
        raise AssertionError(
            f"{candidate} SMT model failed independent Fraction checking"
        )
    result.update(
        {
            "status": f"exact-{candidate}-counterexample",
            "enabled_arcs": len(selected_indices),
            "failure": matching[0],
            "instance_json": inst.to_json(),
            "commodity": [
                [str(value) for value in row]
                for row in commodity
            ],
        }
    )
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nodes", type=int, default=6)
    parser.add_argument(
        "--terminals",
        type=graph_smt.parse_terminals,
        default=(3, 4, 5),
    )
    parser.add_argument(
        "--demands",
        type=graph_smt.parse_demands,
        default=(F(5), F(4), F(3)),
    )
    parser.add_argument("--timeout", type=float, default=300.0)
    parser.add_argument("--seed", type=int, default=20260725)
    parser.add_argument("--all-terminal-ranks", action="store_true")
    parser.add_argument(
        "--candidate",
        choices=(
            "entry-count",
            "single-cut",
            "positive-e-minus-one",
            "equality",
        ),
        default="entry-count",
    )
    args = parser.parse_args()

    terminal_orders = (
        list(itertools.permutations(range(1, args.nodes), 3))
        if args.all_terminal_ranks
        else [args.terminals]
    )
    counts: dict[str, int] = {}
    for index, terminals in enumerate(terminal_orders):
        result = solve_entry_count(
            args.nodes,
            terminals,
            args.demands,
            args.timeout,
            args.seed + index,
            args.candidate,
        )
        status = result["status"]
        counts[status] = counts.get(status, 0) + 1
        print(f"[{index + 1}/{len(terminal_orders)}] {result}", flush=True)
        if status == f"exact-{args.candidate}-counterexample":
            raise SystemExit(1)

    print(f"Q2 {args.candidate} bounded-topology summary: {counts}")
    print("bounded UNSAT results are scoped evidence, not a general proof")
    if any(
        status != f"{args.candidate}-holds-in-bounded-topology"
        for status in counts
    ):
        raise SystemExit(2)


if __name__ == "__main__":
    main()
