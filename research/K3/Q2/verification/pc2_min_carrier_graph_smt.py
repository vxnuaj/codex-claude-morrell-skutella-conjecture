# /// script
# requires-python = ">=3.13"
# dependencies = [
#   "highspy>=1.11",
#   "numpy>=2.2",
#   "scipy>=1.15",
#   "z3-solver>=4.15.3.0",
# ]
# ///
"""Exact support-synthesis gate for the Q2 minimum-carrier selector.

The potential graph is the complete forward DAG on a bounded ordered
vertex set.  The solver simultaneously chooses:

* an exact three-commodity path flow and therefore its positive support;
* the literal Morell--Skutella lower window on every potential arc;
* a nonlabelable CAP-M1 carrier minimizing the number of doubled mid
  arcs; and
* among all such minimum carriers, one maximizing red-box overlap:
  commodity-three mass on its support, counted again on doubled mid
  arcs.

Every enabled arc is constrained to have strictly positive aggregate
flow, and every positive-flow arc is enabled.  Thus one UNSAT run
exhausts all support subgraphs of the ordered DAG for the selected
terminals and demands, rather than only one fixed graph.

SAT is reconstructed with ``Fraction``, subjected to an independent
carrier census, and classified by the exact exhaustive Q2 checker.
UNSAT is only a bounded ordered-DAG result; it is not an all-instance
proof of the selector or Q2-09.
"""

from __future__ import annotations

import argparse
import itertools
import pathlib
import sys
from fractions import Fraction

import z3


VERIFICATION_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(VERIFICATION_DIR))

import pc2_carrier_minimizer as carrier_gate
import pc2_falsifier as q2


def complete_ordered_arcs(nodes: int) -> list[tuple[int, int]]:
    return [
        (tail, head)
        for tail in range(nodes)
        for head in range(tail + 1, nodes)
    ]


def ordered_paths(
    terminal: int,
    arc_index: dict[tuple[int, int], int],
) -> list[tuple[int, ...]]:
    interior = list(range(1, terminal))
    result = []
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


def path_vector(
    arc_count: int,
    path: tuple[int, ...],
) -> tuple[int, ...]:
    used = set(path)
    return tuple(int(arc in used) for arc in range(arc_count))


def as_fraction(value: z3.ArithRef) -> Fraction:
    if not z3.is_rational_value(value):
        raise TypeError(f"expected exact rational, got {value}")
    return Fraction(value.numerator_as_long(), value.denominator_as_long())


def parse_triple(raw: str, label: str) -> tuple[int, int, int]:
    values = tuple(int(value) for value in raw.split(","))
    if len(values) != 3:
        raise ValueError(f"{label} must contain exactly three integers")
    return values


def validate_parameters(
    nodes: int,
    terminals: tuple[int, int, int],
    demands: tuple[int, int, int],
) -> None:
    if nodes < 4:
        raise ValueError("nodes must be at least four")
    if any(terminal <= 0 or terminal >= nodes for terminal in terminals):
        raise ValueError("terminals must lie strictly between 0 and nodes")
    if len(set(terminals)) != 3:
        raise ValueError("terminals must be distinct")
    d1, d2, d3 = demands
    if not (
        d1 >= d2 > d3 > 0
        and d1 < 2 * d3
        and d2 < 2 * d3
    ):
        raise ValueError("demands must lie in the open m=q=1 regime")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nodes", type=int, default=7)
    parser.add_argument("--terminals", default="4,5,6")
    parser.add_argument("--demands", default="9,8,5")
    parser.add_argument("--timeout", type=float, default=600.0)
    parser.add_argument("--routing-limit", type=int, default=1_000_000)
    args = parser.parse_args()

    terminals = parse_triple(args.terminals, "terminals")
    demands = parse_triple(args.demands, "demands")
    validate_parameters(args.nodes, terminals, demands)

    d1, d2, d3 = demands
    rho1 = d1 - d3
    rho2 = d2 - d3
    arcs = complete_ordered_arcs(args.nodes)
    arc_index = {arc: index for index, arc in enumerate(arcs)}
    paths = [
        ordered_paths(terminal, arc_index)
        for terminal in terminals
    ]
    vectors = [
        [path_vector(len(arcs), path) for path in row]
        for row in paths
    ]
    routings = list(itertools.product(*vectors))
    if len(routings) > args.routing_limit:
        raise ValueError(
            f"routing product {len(routings)} exceeds "
            f"--routing-limit {args.routing_limit}"
        )

    solver = z3.Solver()
    enabled = [
        z3.Bool(f"enabled_{arc}")
        for arc in range(len(arcs))
    ]
    weights = [
        [
            z3.Real(f"weight_{commodity}_{path_id}")
            for path_id in range(len(paths[commodity]))
        ]
        for commodity in range(3)
    ]
    for commodity, row in enumerate(weights):
        solver.add(*(weight >= 0 for weight in row))
        solver.add(z3.Sum(*row) == demands[commodity])
        for path_id, weight in enumerate(row):
            solver.add(z3.Implies(
                weight > 0,
                z3.And(*(
                    enabled[arc]
                    for arc in paths[commodity][path_id]
                )),
            ))

    flow = [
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
    total = [
        z3.Sum(*(flow[commodity][arc] for commodity in range(3)))
        for arc in range(len(arcs))
    ]
    for arc in range(len(arcs)):
        solver.add(enabled[arc] == (total[arc] > 0))

    lower = [
        z3.Int(f"lower_{arc}")
        for arc in range(len(arcs))
    ]
    for arc in range(len(arcs)):
        p1 = flow[0][arc] / d1
        p2 = flow[1][arc] / d2
        rounded = d3 * p1 + d3 * p2 + flow[2][arc]
        lower_window_raw = rho2 * p2 - rho1 * (1 - p1)
        lower_window = z3.If(
            lower_window_raw > 0,
            lower_window_raw,
            0,
        )
        window = rounded + lower_window
        solver.add(z3.Or(
            z3.And(lower[arc] == 0, window <= d3),
            z3.And(
                lower[arc] == 1,
                window > d3,
                window <= 2 * d3,
            ),
            z3.And(
                lower[arc] == 2,
                window > 2 * d3,
                window <= 3 * d3,
            ),
            z3.And(
                lower[arc] == 3,
                window > 3 * d3,
                window <= 4 * d3,
            ),
        ))

    def thin(arc: int):
        return total[arc] < d3

    def mid(arc: int):
        return z3.And(total[arc] >= d3, total[arc] < d2)

    chosen = [
        [
            z3.Bool(f"chosen_{commodity}_{path_id}")
            for path_id in range(len(paths[commodity]))
        ]
        for commodity in range(3)
    ]
    for row in chosen:
        solver.add(z3.PbEq([(value, 1) for value in row], 1))
    for commodity, row in enumerate(chosen):
        for path_id, value in enumerate(row):
            solver.add(z3.Implies(
                value,
                z3.And(*(
                    enabled[arc]
                    for arc in paths[commodity][path_id]
                )),
            ))

    designated_carrier = [
        z3.Sum(*(
            z3.If(
                chosen[commodity][path_id],
                vectors[commodity][path_id][arc],
                0,
            )
            for commodity in range(3)
            for path_id in range(len(paths[commodity]))
        ))
        for arc in range(len(arcs))
    ]
    for arc in range(len(arcs)):
        solver.add(lower[arc] <= designated_carrier[arc])
        solver.add(z3.Implies(
            thin(arc),
            designated_carrier[arc] <= 1,
        ))
        solver.add(z3.Implies(
            mid(arc),
            designated_carrier[arc] <= 2,
        ))

    designated_cost = z3.Sum(*[
        z3.If(
            z3.And(mid(arc), designated_carrier[arc] == 2),
            1,
            0,
        )
        for arc in range(len(arcs))
    ])
    designated_overlap = (
        z3.Sum(*[
            z3.If(designated_carrier[arc] > 0, flow[2][arc], 0)
            for arc in range(len(arcs))
        ])
        + z3.Sum(*[
            z3.If(
                z3.And(mid(arc), designated_carrier[arc] == 2),
                flow[2][arc],
                0,
            )
            for arc in range(len(arcs))
        ])
    )
    solver.add(designated_cost >= 1)

    for routing in routings:
        carrier = [
            sum(
                routing[commodity][arc]
                for commodity in range(3)
            )
            for arc in range(len(arcs))
        ]
        available = z3.And(*[
            z3.Implies(carrier[arc] > 0, enabled[arc])
            for arc in range(len(arcs))
        ])
        carrier_feasible = z3.And(
            available,
            *(
                [
                    lower[arc] <= carrier[arc]
                    for arc in range(len(arcs))
                ]
                + [
                    z3.Implies(thin(arc), carrier[arc] <= 1)
                    for arc in range(len(arcs))
                ]
                + [
                    z3.Implies(mid(arc), carrier[arc] <= 2)
                    for arc in range(len(arcs))
                ]
            ),
        )
        same_carrier = z3.And(*[
            designated_carrier[arc] == carrier[arc]
            for arc in range(len(arcs))
        ])
        red_label_valid = z3.And(*[
            z3.Implies(
                mid(arc),
                routing[0][arc] + routing[1][arc] <= 1,
            )
            for arc in range(len(arcs))
        ])
        solver.add(z3.Implies(
            z3.And(available, same_carrier),
            z3.Not(red_label_valid),
        ))

        carrier_cost = z3.Sum(*[
            z3.If(
                z3.And(mid(arc), carrier[arc] == 2),
                1,
                0,
            )
            for arc in range(len(arcs))
        ])
        solver.add(z3.Implies(
            carrier_feasible,
            carrier_cost >= designated_cost,
        ))
        carrier_overlap = (
            z3.Sum(*[
                flow[2][arc]
                for arc in range(len(arcs))
                if carrier[arc] > 0
            ])
            + z3.Sum(*[
                z3.If(mid(arc), flow[2][arc], 0)
                for arc in range(len(arcs))
                if carrier[arc] == 2
            ])
        )
        solver.add(z3.Implies(
            z3.And(
                carrier_feasible,
                carrier_cost == designated_cost,
            ),
            carrier_overlap <= designated_overlap,
        ))

    solver.set(timeout=max(1, round(args.timeout * 1000)))
    status = solver.check()
    if status == z3.unsat:
        print(
            "minimum-doubled-mid red-box-overlap support selector: "
            "UNSAT"
        )
        print(
            "scope: complete forward ordered potential DAG; "
            f"nodes={args.nodes}; terminals={terminals}; "
            f"demands={demands}; path_counts="
            f"{tuple(len(row) for row in paths)}; "
            f"routing_count={len(routings)}; all support subgraphs; "
            "bounded evidence only"
        )
        return
    if status == z3.unknown:
        print(
            "minimum-doubled-mid red-box-overlap support selector: "
            f"INCONCLUSIVE ({solver.reason_unknown()})"
        )
        print(
            "scope attempted: complete forward ordered potential DAG; "
            f"nodes={args.nodes}; terminals={terminals}; "
            f"demands={demands}; routing_count={len(routings)}"
        )
        raise SystemExit(2)

    model = solver.model()
    selected_arcs = [
        arc
        for arc, value in enumerate(enabled)
        if z3.is_true(model.eval(value, model_completion=True))
    ]
    instance = q2.Instance(
        nodes=list(range(args.nodes)),
        arcs=[arcs[arc] for arc in selected_arcs],
        source=0,
        terminals=list(terminals),
        demands=list(demands),
        name="q2-minimum-carrier-support-smt-obstruction",
    )
    exact_weights = [
        [
            as_fraction(model.eval(value, model_completion=True))
            for value in row
        ]
        for row in weights
    ]
    full_commodity = [
        [
            sum(
                exact_weights[commodity][path_id]
                for path_id, path in enumerate(paths[commodity])
                if arc in path
            )
            for arc in range(len(arcs))
        ]
        for commodity in range(3)
    ]
    commodity = tuple(
        [
            row[arc]
            for arc in selected_arcs
        ]
        for row in full_commodity
    )
    for commodity_id, commodity_flow in enumerate(commodity):
        if not q2.exact_commodity_flow(
            instance,
            tuple(commodity_flow),
            commodity_id,
        ):
            raise AssertionError(
                f"invalid reconstructed commodity {commodity_id}"
            )
    data = q2.q2_data(instance, commodity)
    if any(value <= 0 for value in data.total):
        raise AssertionError("reconstructed support contains a zero arc")

    carriers, routing_count = carrier_gate.carrier_census(
        instance,
        commodity,
        routing_limit=args.routing_limit,
    )
    if carriers is None or not carriers:
        raise AssertionError("exact carrier census failed")

    chosen_path_ids = [
        next(
            path_id
            for path_id, value in enumerate(row)
            if z3.is_true(model.eval(value, model_completion=True))
        )
        for row in chosen
    ]
    full_designated = tuple(
        sum(
            vectors[commodity_id][chosen_path_ids[commodity_id]][arc]
            for commodity_id in range(3)
        )
        for arc in range(len(arcs))
    )
    exact_designated = tuple(
        full_designated[arc]
        for arc in selected_arcs
    )
    if exact_designated not in carriers:
        raise AssertionError("designated SMT carrier is not CAP-feasible")
    minimum = min(row[0] for row in carriers.values())
    designated_row = carriers[exact_designated]
    if designated_row[0] != minimum or designated_row[1]:
        raise AssertionError(
            "designated carrier is not a bad exact minimizer"
        )
    designated_exact_overlap = (
        carrier_gate.third_red_box_overlap_score(
            instance,
            data,
            exact_designated,
            commodity,
        )
    )
    maximum_exact_overlap = max(
        carrier_gate.third_red_box_overlap_score(
            instance,
            data,
            carrier,
            commodity,
        )
        for carrier, row in carriers.items()
        if row[0] == minimum
    )
    if designated_exact_overlap != maximum_exact_overlap:
        raise AssertionError(
            "designated carrier does not maximize exact red-box overlap"
        )

    exact_q2, witness, checked = q2.exact_exhaustive_decision(
        instance,
        data,
    )
    if exact_q2 is None:
        raise AssertionError("SAT model exceeded exact Q2 census")
    print(
        "minimum-doubled-mid red-box-overlap support selector: "
        "SAT exact bounded obstruction"
    )
    print(
        "classification: "
        + (
            "selector-only obstruction; unrestricted Q2 feasible"
            if exact_q2
            else "exact bounded Q2 counterexample"
        )
    )
    print(
        {
            "enabled_arcs": len(selected_arcs),
            "routing_count": routing_count,
            "carrier_count": len(carriers),
            "minimum": minimum,
            "designated_carrier": exact_designated,
            "maximum_overlap": str(maximum_exact_overlap),
            "q2_checked": checked,
            "q2_witness": witness,
            "commodity": [
                [str(value) for value in row]
                for row in commodity
            ],
        }
    )
    raise SystemExit(1)


if __name__ == "__main__":
    main()
