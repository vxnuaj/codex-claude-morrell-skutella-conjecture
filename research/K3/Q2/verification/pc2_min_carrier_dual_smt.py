# /// script
# requires-python = ">=3.13"
# dependencies = [
#   "highspy>=1.11",
#   "numpy>=2.2",
#   "scipy>=1.15",
#   "z3-solver>=4.15.3.0",
# ]
# ///
"""Exact dual-certificate gate for the Q2 lexicographic carrier selector.

The potential graph is the complete forward DAG on a bounded ordered
vertex set.  The solver chooses:

* an exact three-commodity real flow and its positive support;
* the literal Morell--Skutella lower window on every potential arc;
* a CAP-M1 carrier ``N``;
* min-cost-flow dual potentials certifying one requested separable
  carrier selector; and
* a Hoffman cut certifying that the fixed-carrier red fiber is empty.

The primary ``lex`` selector is represented exactly by

    H * Phi(N) - Omega_raw(N),

where ``Omega_raw = d3 * Omega`` and
``H = 2*d3*(nodes-1)+1``.  Since a unit flow on an ordered ``nodes``-
vertex DAG uses at most ``nodes-1`` arcs,
``0 <= Omega_raw <= 2*d3*(nodes-1)``.  Thus one unit of ``Phi`` strictly
dominates every possible overlap difference.

The carrier objective is separable convex.  It is expanded into three
parallel unit-capacity copies per potential arc.  Conditional
reduced-cost signs give an exact LP dual certificate of optimality.
Integral min-cost flow and nondecreasing marginal costs make this
equivalent to optimality over integral CAP-M1 carriers; no routing
enumeration appears in the SMT formula.

The experimental ``nstar`` selector instead minimizes the pointwise
``L1`` distance from the carrier to the normalized aggregate
``nstar = x1/d1 + x2/d2 + x3/d3``.  Its absolute-value marginal costs
are also nondecreasing.  This is a falsify-first research lead, not a
theorem.

SAT models are reconstructed with ``Fraction``.  When their routing
product is within ``--routing-limit``, the independent exhaustive
carrier and Q2 checkers must confirm the obstruction before it is
reported.  UNSAT is only a bounded ordered-DAG result, not an all-DAG
proof.
"""

from __future__ import annotations

import argparse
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


def exact_fraction(value: z3.ArithRef) -> Fraction:
    if not z3.is_rational_value(value):
        raise TypeError(f"expected exact rational, got {value}")
    return Fraction(value.numerator_as_long(), value.denominator_as_long())


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nodes", type=int, default=8)
    parser.add_argument("--terminals", default="5,6,7")
    parser.add_argument("--demands", default="9,8,5")
    parser.add_argument("--timeout", type=float, default=600.0)
    parser.add_argument("--threads", type=int, default=1)
    parser.add_argument("--routing-limit", type=int, default=2_000_000)
    parser.add_argument(
        "--cut-mask",
        type=int,
        help=(
            "fix the violating Hoffman set to this vertex bit mask; "
            "omit to synthesize the set"
        ),
    )
    parser.add_argument(
        "--selector",
        choices=("lex", "phi", "nstar"),
        default="lex",
        help=(
            "lex tests the Phi-then-Omega selector; phi is the "
            "known-false every-Phi-minimizer positive-control mode; "
            "nstar tests nearest normalized aggregate"
        ),
    )
    parser.add_argument(
        "--lower-model",
        choices=("exact", "local", "free"),
        default="exact",
        help=(
            "exact uses the literal window; local keeps its exact "
            "thin/mid consequences, strict lower support, the exact "
            "window lower-threshold disjunctions, L < n*+1, and the "
            "certified d1(L-1)+ <= x bound but otherwise frees fat "
            "lowers; free keeps only the class-compatible ranges"
        ),
    )
    args = parser.parse_args()

    terminals = parse_triple(args.terminals, "terminals")
    demands = parse_triple(args.demands, "demands")
    validate_parameters(args.nodes, terminals, demands)

    d1, d2, d3 = demands
    rho1 = d1 - d3
    rho2 = d2 - d3
    arcs = complete_ordered_arcs(args.nodes)
    arc_count = len(arcs)
    outgoing = [
        [arc for arc, (tail, _head) in enumerate(arcs) if tail == vertex]
        for vertex in range(args.nodes)
    ]
    incoming = [
        [arc for arc, (_tail, head) in enumerate(arcs) if head == vertex]
        for vertex in range(args.nodes)
    ]

    solver = z3.SolverFor("QF_LIRA")
    flow = [
        [
            z3.Real(f"flow_{commodity}_{arc}")
            for arc in range(arc_count)
        ]
        for commodity in range(3)
    ]
    for commodity in range(3):
        solver.add(*(value >= 0 for value in flow[commodity]))
        for vertex in range(args.nodes):
            balance = z3.Sum(*(
                [flow[commodity][arc] for arc in outgoing[vertex]]
                + [-flow[commodity][arc] for arc in incoming[vertex]]
            ))
            target = (
                demands[commodity]
                if vertex == 0
                else -demands[commodity]
                if vertex == terminals[commodity]
                else 0
            )
            solver.add(balance == target)

    total = [
        z3.Sum(*(flow[commodity][arc] for commodity in range(3)))
        for arc in range(arc_count)
    ]
    normalized_aggregate = [
        z3.Sum(*(
            flow[commodity][arc] / demands[commodity]
            for commodity in range(3)
        ))
        for arc in range(arc_count)
    ]
    enabled = [
        z3.Bool(f"enabled_{arc}")
        for arc in range(arc_count)
    ]
    for arc in range(arc_count):
        solver.add(enabled[arc] == (total[arc] > 0))

    lower = [
        z3.Int(f"lower_{arc}")
        for arc in range(arc_count)
    ]
    for arc in range(arc_count):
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
        if args.lower_model == "exact":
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
        else:
            normalized_total = p1 + p2 + flow[2][arc] / d3
            solver.add(lower[arc] >= 0, lower[arc] <= 3)
            solver.add(z3.Implies(total[arc] < d3, lower[arc] == 0))
            solver.add(z3.Implies(
                z3.And(total[arc] >= d3, total[arc] < d2),
                lower[arc] <= 1,
            ))
            if args.lower_model == "local":
                solver.add(lower[arc] < normalized_total + 1)
                solver.add(z3.Implies(
                    lower[arc] > 0,
                    d3 * lower[arc] < total[arc],
                ))
                for level in range(1, 4):
                    solver.add(z3.Implies(
                        lower[arc] >= level,
                        z3.Or(
                            normalized_total > level,
                            total[arc] > level * d3 + rho1,
                        ),
                    ))
                solver.add(z3.If(
                    lower[arc] >= 1,
                    d1 * (lower[arc] - 1),
                    0,
                ) <= total[arc])
                solver.add(z3.Implies(
                    z3.And(total[arc] >= d3, total[arc] < d2),
                    lower[arc]
                    == z3.If(normalized_total > 1, 1, 0),
                ))

    def thin(arc: int):
        return total[arc] < d3

    def mid(arc: int):
        return z3.And(total[arc] >= d3, total[arc] < d2)

    def fat(arc: int):
        return total[arc] >= d2

    used = [
        [
            z3.Bool(f"used_{arc}_{copy}")
            for copy in range(1, 4)
        ]
        for arc in range(arc_count)
    ]
    carrier = [
        z3.Sum(*(z3.If(value, 1, 0) for value in row))
        for row in used
    ]
    for arc in range(arc_count):
        for copy in range(1, 4):
            value = used[arc][copy - 1]
            allowed = (
                enabled[arc]
                if copy == 1
                else z3.And(enabled[arc], z3.Not(thin(arc)))
                if copy == 2
                else z3.And(enabled[arc], fat(arc))
            )
            solver.add(z3.Implies(z3.Not(allowed), z3.Not(value)))
            solver.add(z3.Implies(lower[arc] >= copy, value))
            if copy > 1:
                solver.add(z3.Implies(value, used[arc][copy - 2]))
        solver.add(lower[arc] <= carrier[arc])

    total_supply = [3, -1, -1, -1]
    terminal_index = {terminal: index + 1 for index, terminal in enumerate(terminals)}
    for vertex in range(args.nodes):
        balance = z3.Sum(*(
            [carrier[arc] for arc in outgoing[vertex]]
            + [-carrier[arc] for arc in incoming[vertex]]
        ))
        target = (
            total_supply[0]
            if vertex == 0
            else total_supply[terminal_index[vertex]]
            if vertex in terminal_index
            else 0
        )
        solver.add(balance == target)

    doubled = [
        z3.And(mid(arc), carrier[arc] == 2)
        for arc in range(arc_count)
    ]
    solver.add(z3.Sum(*(z3.If(value, 1, 0) for value in doubled)) >= 1)

    objective_scale = 2 * d3 * (args.nodes - 1) + 1
    potentials = [
        z3.Real(f"potential_{vertex}")
        for vertex in range(args.nodes)
    ]
    solver.add(potentials[0] == 0)
    for arc, (tail, head) in enumerate(arcs):
        if args.selector == "lex":
            marginal_costs = [
                -flow[2][arc],
                z3.If(mid(arc), objective_scale - flow[2][arc], 0),
                z3.RealVal(0),
            ]
        elif args.selector == "phi":
            marginal_costs = [
                z3.RealVal(0),
                z3.If(mid(arc), 1, 0),
                z3.RealVal(0),
            ]
        else:
            normalized = normalized_aggregate[arc]

            def absolute(value):
                return z3.If(value >= 0, value, -value)

            marginal_costs = [
                absolute(copy - normalized)
                - absolute(copy - 1 - normalized)
                for copy in range(1, 4)
            ]
        allowed_rows = [
            enabled[arc],
            z3.And(enabled[arc], z3.Not(thin(arc))),
            z3.And(enabled[arc], fat(arc)),
        ]
        for copy in range(1, 4):
            variable_copy = z3.And(
                allowed_rows[copy - 1],
                lower[arc] < copy,
            )
            reduced_cost = (
                marginal_costs[copy - 1]
                - potentials[tail]
                + potentials[head]
            )
            solver.add(z3.Implies(
                z3.And(variable_copy, used[arc][copy - 1]),
                reduced_cost <= 0,
            ))
            solver.add(z3.Implies(
                z3.And(variable_copy, z3.Not(used[arc][copy - 1])),
                reduced_cost >= 0,
            ))

    in_cut = [
        z3.Bool(f"in_cut_{vertex}")
        for vertex in range(args.nodes)
    ]
    if args.cut_mask is not None:
        if args.cut_mask < 0 or args.cut_mask >= 1 << args.nodes:
            raise ValueError("--cut-mask is outside the vertex range")
        for vertex, value in enumerate(in_cut):
            solver.add(
                value
                == bool(args.cut_mask & (1 << vertex))
            )
    entering_doubled = []
    outgoing_supported = []
    for arc, (tail, head) in enumerate(arcs):
        entering = z3.And(
            z3.Not(in_cut[tail]),
            in_cut[head],
        )
        leaving = z3.And(
            in_cut[tail],
            z3.Not(in_cut[head]),
        )
        entering_doubled.append(z3.If(
            z3.And(entering, doubled[arc]),
            1,
            0,
        ))
        outgoing_supported.append(z3.If(
            z3.And(leaving, carrier[arc] > 0),
            1,
            0,
        ))
    red_supply = (
        z3.If(in_cut[0], 1, 0)
        - z3.If(in_cut[terminals[2]], 1, 0)
    )
    solver.add(
        red_supply
        + z3.Sum(*entering_doubled)
        > z3.Sum(*outgoing_supported)
    )

    if args.threads < 1:
        raise ValueError("--threads must be positive")
    solver.set(
        timeout=max(1, round(args.timeout * 1000)),
        threads=args.threads,
    )
    status = solver.check()
    if status == z3.unsat:
        print(
            f"{args.selector} carrier dual selector: UNSAT"
        )
        print(
            "scope: complete forward ordered potential DAG; "
            f"nodes={args.nodes}; terminals={terminals}; "
            f"demands={demands}; lower_model={args.lower_model}; "
            "all support subgraphs; "
            "exact min-cost dual and Hoffman-cut certificates; "
            "bounded evidence only"
        )
        return
    if status == z3.unknown:
        print(
            f"{args.selector} carrier dual selector: "
            f"INCONCLUSIVE ({solver.reason_unknown()})"
        )
        raise SystemExit(2)

    model = solver.model()
    selected_arc_ids = [
        arc
        for arc, value in enumerate(enabled)
        if z3.is_true(model.eval(value, model_completion=True))
    ]
    instance = q2.Instance(
        nodes=list(range(args.nodes)),
        arcs=[arcs[arc] for arc in selected_arc_ids],
        source=0,
        terminals=list(terminals),
        demands=list(demands),
        name="q2-minimum-carrier-dual-smt-obstruction",
    )
    commodity = tuple(
        [
            exact_fraction(model.eval(flow[commodity_id][arc]))
            for arc in selected_arc_ids
        ]
        for commodity_id in range(3)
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
    if args.lower_model != "exact":
        exact_carrier = tuple(
            model.eval(carrier[arc]).as_long()
            for arc in selected_arc_ids
        )
        cut_vertices = [
            vertex
            for vertex, value in enumerate(in_cut)
            if z3.is_true(model.eval(value, model_completion=True))
        ]
        print(
            f"{args.selector} carrier dual selector: "
            f"SAT relaxed-{args.lower_model} obstruction"
        )
        print(
            "classification: hypothesis-separation witness only; "
            "the literal Q2 lower window was not encoded"
        )
        print({
            "enabled_arcs": len(selected_arc_ids),
            "arcs": [arcs[arc] for arc in selected_arc_ids],
            "model_lower": [
                model.eval(lower[arc]).as_long()
                for arc in selected_arc_ids
            ],
            "designated_carrier": exact_carrier,
            "bad_cut": cut_vertices,
            "commodity": [
                [str(value) for value in row]
                for row in commodity
            ],
        })
        raise SystemExit(1)
    data = q2.q2_data(instance, commodity)
    if any(value <= 0 for value in data.total):
        raise AssertionError("reconstructed support contains a zero arc")
    if [
        model.eval(lower[arc]).as_long()
        for arc in selected_arc_ids
    ] != list(data.lower):
        raise AssertionError("reconstructed lower counts disagree")

    full_carrier = tuple(
        model.eval(value).as_long()
        for value in carrier
    )
    exact_carrier = tuple(
        full_carrier[arc]
        for arc in selected_arc_ids
    )
    carriers, routing_count = carrier_gate.carrier_census(
        instance,
        commodity,
        routing_limit=args.routing_limit,
    )
    if carriers is None:
        raise AssertionError(
            f"SAT model routing product {routing_count} exceeds "
            f"--routing-limit {args.routing_limit}; exact classification "
            "required"
        )
    if exact_carrier not in carriers:
        raise AssertionError("designated carrier is not CAP-feasible")
    minimum = min(row[0] for row in carriers.values())
    minimizers = [
        (candidate, row)
        for candidate, row in carriers.items()
        if row[0] == minimum
    ]
    bad_phi_minimizers = [
        (candidate, row)
        for candidate, row in minimizers
        if not row[1]
    ]
    maximum_overlap = max(
        carrier_gate.third_red_box_overlap_score(
            instance,
            data,
            candidate,
            commodity,
        )
        for candidate, _row in minimizers
    )
    selected_row = carriers[exact_carrier]
    selected_overlap = carrier_gate.third_red_box_overlap_score(
        instance,
        data,
        exact_carrier,
        commodity,
    )
    normalized_exact = [
        sum(
            commodity[commodity_id][arc]
            / instance.demands[commodity_id]
            for commodity_id in range(3)
        )
        for arc in range(len(instance.arcs))
    ]
    nstar_scores = {
        candidate: sum(
            abs(value - normalized_exact[arc])
            for arc, value in enumerate(candidate)
        )
        for candidate in carriers
    }
    minimum_nstar = min(nstar_scores.values())
    nstar_minimizers = [
        (candidate, row)
        for candidate, row in carriers.items()
        if nstar_scores[candidate] == minimum_nstar
    ]
    bad_nstar_minimizers = [
        (candidate, row)
        for candidate, row in nstar_minimizers
        if not row[1]
    ]
    selector_matches = (
        selected_row[0] == minimum
        and (
            args.selector != "lex"
            or selected_overlap == maximum_overlap
        )
        if args.selector != "nstar"
        else nstar_scores[exact_carrier] == minimum_nstar
    )
    if not selector_matches or selected_row[1]:
        raise AssertionError(
            "dual-selected carrier is not an exact bad minimizer for "
            "the requested selector"
        )

    exact_q2, witness, checked = q2.exact_exhaustive_decision(
        instance,
        data,
    )
    if exact_q2 is None:
        raise AssertionError("SAT model exceeded exact Q2 census")
    cut_vertices = [
        vertex
        for vertex, value in enumerate(in_cut)
        if z3.is_true(model.eval(value, model_completion=True))
    ]
    print(
        f"{args.selector} carrier dual selector: "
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
    print({
        "enabled_arcs": len(selected_arc_ids),
        "arcs": list(instance.arcs),
        "lower": list(data.lower),
        "routing_count": routing_count,
        "carrier_count": len(carriers),
        "minimum": minimum,
        "minimum_phi_carriers": len(minimizers),
        "bad_minimum_phi_carriers": len(bad_phi_minimizers),
        "minimum_nstar_distance": str(minimum_nstar),
        "nstar_minimizers": len(nstar_minimizers),
        "labelable_nstar_minimizers": (
            len(nstar_minimizers) - len(bad_nstar_minimizers)
        ),
        "bad_nstar_minimizers": len(bad_nstar_minimizers),
        "maximum_overlap": str(maximum_overlap),
        "designated_carrier": exact_carrier,
        "designated_phi": selected_row[0],
        "designated_doubled_mid": sorted(selected_row[2]),
        "bad_cut": cut_vertices,
        "q2_checked": checked,
        "q2_witness": witness,
        "commodity": [
            [str(value) for value in row]
            for row in commodity
        ],
    })
    raise SystemExit(1)


if __name__ == "__main__":
    main()
