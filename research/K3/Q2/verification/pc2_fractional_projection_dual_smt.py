# /// script
# requires-python = ">=3.13"
# dependencies = [
#   "highspy>=1.11",
#   "numpy>=2.2",
#   "scipy>=1.15",
#   "z3-solver>=4.15.3.0",
# ]
# ///
"""Exact Farkas-dual gate for fractional Q2 labelled feasibility.

The potential graph is the complete forward DAG on a bounded ordered
vertex set.  The solver chooses an exact three-commodity real flow, its
positive support, and the literal Morell--Skutella lower window.

For that synthesized instance, the literal *fractional* labelled-Q2
system has three nonnegative unit flows ``y1,y2,y3`` with:

* total labelled flow at least ``L`` on every enabled arc;
* total labelled flow at most one on thin arcs; and
* ``y1 + y2`` at most one on mid arcs.

Rather than enumerate labelled paths, this script asks for an exact
Farkas certificate that the system is infeasible.  The certificate uses
free node-potential multipliers for the three balance systems and
nonnegative multipliers for the lower, thin, and mid rows.

Every SAT model is reconstructed with ``Fraction`` and its Farkas
inequalities are checked independently.  When the routing product is
within ``--routing-limit``, the exhaustive exact Q2 checker must also
classify the instance as infeasible.  Such a SAT model would therefore
be an exact Q2 counterexample, not merely a selector obstruction.

The ``local`` and ``free`` lower modes deliberately weaken the literal
window and are hypothesis-separation controls only.  With
``--require-cap-carrier``, the weakened instance must additionally have
an exact integral CAP-M1 carrier.  A SAT result in that mode would refute
the abstract implication

    aggregate CAP feasibility => fractional labelled feasibility.

``--raw-excess-lower`` retains the asymmetric strict consequence of the
literal lower window on every deficient arc.  ``--deficient-lower-two``
isolates the remaining lower-count-two case by excluding deficient arcs
whose lower count is three.  Both flags are relaxed-model controls; they
do not replace the exact window.

UNSAT is only a bounded ordered-DAG result.  It is computational
evidence, not an all-DAG proof of fractional feasibility or Q2-09.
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


def exact_relaxed_decision(
    instance,
    total: tuple[Fraction, ...],
    lower: tuple[int, ...],
    routing_limit: int,
) -> tuple[
    bool | None,
    tuple[tuple[int, ...], ...] | None,
    int,
]:
    """Enumerate the literal class/lower path system for a relaxed model."""
    path_lists = instance.paths()
    routing_count = 1
    for paths in path_lists:
        routing_count *= len(paths)
    if routing_count > routing_limit:
        return None, None, routing_count
    vectors = [
        [q2.path_tuple_to_vector(instance, path) for path in paths]
        for paths in path_lists
    ]
    d2, d3 = instance.demands[1], instance.demands[2]
    for routing in itertools.product(*vectors):
        if all(
            (
                sum(routing[commodity][arc] for commodity in range(3))
                >= lower[arc]
            )
            and (
                total[arc] >= d3
                or sum(
                    routing[commodity][arc]
                    for commodity in range(3)
                )
                <= 1
            )
            and (
                total[arc] < d3
                or total[arc] >= d2
                or routing[0][arc] + routing[1][arc] <= 1
            )
            for arc in range(len(instance.arcs))
        ):
            return True, tuple(routing), routing_count
    return False, None, routing_count


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nodes", type=int, default=8)
    parser.add_argument("--terminals", default="5,6,7")
    parser.add_argument("--demands", default="9,8,5")
    parser.add_argument("--timeout", type=float, default=600.0)
    parser.add_argument("--threads", type=int, default=1)
    parser.add_argument("--routing-limit", type=int, default=2_000_000)
    parser.add_argument(
        "--max-enabled-arcs",
        type=int,
        default=0,
        help=(
            "optional positive support-size upper bound; zero leaves "
            "the support unrestricted"
        ),
    )
    parser.add_argument(
        "--lower-model",
        choices=("exact", "local", "free"),
        default="exact",
        help=(
            "exact uses the literal window; local retains progressively "
            "stronger encoded pointwise rows; free retains only the base "
            "rows 0<=L<=3, thin L=0, and mid L<=1"
        ),
    )
    parser.add_argument(
        "--local-level",
        type=int,
        default=5,
        help=(
            "with --lower-model local, retain the first N progressive "
            "pointwise rows: L<n*+1, strict lower support, "
            "d1(L-1)+<=x, lower-threshold disjunctions, and the exact "
            "mid rule (default: all five)"
        ),
    )
    parser.add_argument(
        "--require-cap-carrier",
        action="store_true",
        help=(
            "also synthesize an exact integral aggregate carrier with "
            "the lower row, thin cap one, mid cap two, and absorbed "
            "three-terminal divergence"
        ),
    )
    parser.add_argument(
        "--blue-excess-lower",
        action="store_true",
        help=(
            "in a relaxed lower model, additionally require the derived "
            "pointwise implication L>n* => "
            "c(L-n*) < rho1(p1+p2-1)"
        ),
    )
    parser.add_argument(
        "--raw-excess-lower",
        action="store_true",
        help=(
            "in a relaxed lower model, additionally require the exact "
            "asymmetric consequence L>n* => c(L-n*) < "
            "rho2*p2-rho1*(1-p1)"
        ),
    )
    parser.add_argument(
        "--deficient-lower-two",
        action="store_true",
        help=(
            "in a relaxed lower model, require every deficient arc "
            "L>n* to have L=2; this isolates the unresolved L=2 case"
        ),
    )
    parser.add_argument(
        "--discounted-lower-support",
        action="store_true",
        help=(
            "in a relaxed lower model, require the certified sharpened "
            "support row L>0 => cL < x-rho1*p1"
        ),
    )
    args = parser.parse_args()

    terminals = parse_triple(args.terminals, "terminals")
    demands = parse_triple(args.demands, "demands")
    validate_parameters(args.nodes, terminals, demands)
    if args.threads < 1:
        raise ValueError("--threads must be positive")
    if args.local_level < 0 or args.local_level > 5:
        raise ValueError("--local-level must lie in 0..5")
    if args.max_enabled_arcs < 0:
        raise ValueError("--max-enabled-arcs must be nonnegative")
    if args.lower_model == "exact" and args.blue_excess_lower:
        raise ValueError(
            "--blue-excess-lower is only a relaxed-model control"
        )
    if args.lower_model == "exact" and args.raw_excess_lower:
        raise ValueError(
            "--raw-excess-lower is only a relaxed-model control"
        )
    if args.lower_model == "exact" and args.deficient_lower_two:
        raise ValueError(
            "--deficient-lower-two is only a relaxed-model control"
        )
    if args.lower_model == "exact" and args.discounted_lower_support:
        raise ValueError(
            "--discounted-lower-support is only a relaxed-model control"
        )

    d1, d2, d3 = demands
    rho1 = d1 - d3
    rho2 = d2 - d3
    arcs = complete_ordered_arcs(args.nodes)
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
            for arc in range(len(arcs))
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
        for arc in range(len(arcs))
    ]
    enabled = [z3.Bool(f"enabled_{arc}") for arc in range(len(arcs))]
    lower = [z3.Int(f"lower_{arc}") for arc in range(len(arcs))]
    if args.max_enabled_arcs:
        solver.add(z3.Sum(*(
            z3.If(value, 1, 0)
            for value in enabled
        )) <= args.max_enabled_arcs)
    for arc in range(len(arcs)):
        solver.add(enabled[arc] == (total[arc] > 0))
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
            normalized_total = (
                p1 + p2 + flow[2][arc] / d3
            )
            solver.add(lower[arc] >= 0, lower[arc] <= 3)
            solver.add(z3.Implies(total[arc] < d3, lower[arc] == 0))
            solver.add(z3.Implies(
                z3.And(total[arc] >= d3, total[arc] < d2),
                lower[arc] <= 1,
            ))
            if args.lower_model == "local":
                if args.local_level >= 1:
                    solver.add(lower[arc] < normalized_total + 1)
                if args.local_level >= 2:
                    solver.add(z3.Implies(
                        lower[arc] > 0,
                        d3 * lower[arc] < total[arc],
                    ))
                if args.local_level >= 3:
                    solver.add(z3.If(
                        lower[arc] >= 1,
                        d1 * (lower[arc] - 1),
                        0,
                    ) <= total[arc])
                if args.local_level >= 4:
                    for level in range(1, 4):
                        solver.add(z3.Implies(
                            lower[arc] >= level,
                            z3.Or(
                                normalized_total > level,
                                total[arc] > level * d3 + rho1,
                            ),
                        ))
                if args.local_level >= 5:
                    solver.add(z3.Implies(
                        z3.And(total[arc] >= d3, total[arc] < d2),
                        lower[arc]
                        == z3.If(normalized_total > 1, 1, 0),
                    ))
            if args.blue_excess_lower:
                blue_total = p1 + p2
                solver.add(z3.Implies(
                    lower[arc] > normalized_total,
                    d3 * (lower[arc] - normalized_total)
                    < rho1 * (blue_total - 1),
                ))
            if args.raw_excess_lower:
                solver.add(z3.Implies(
                    lower[arc] > normalized_total,
                    d3 * (lower[arc] - normalized_total)
                    < lower_window_raw,
                ))
            if args.deficient_lower_two:
                solver.add(z3.Implies(
                    lower[arc] > normalized_total,
                    lower[arc] == 2,
                ))
            if args.discounted_lower_support:
                solver.add(z3.Implies(
                    lower[arc] > 0,
                    d3 * lower[arc]
                    < total[arc] - rho1 * p1,
                ))

    def thin(arc: int):
        return total[arc] < d3

    def mid(arc: int):
        return z3.And(total[arc] >= d3, total[arc] < d2)

    cap_carrier = None
    if args.require_cap_carrier:
        cap_carrier = [
            z3.Int(f"cap_carrier_{arc}")
            for arc in range(len(arcs))
        ]
        for arc in range(len(arcs)):
            solver.add(cap_carrier[arc] >= 0)
            solver.add(cap_carrier[arc] >= lower[arc])
            solver.add(z3.Implies(
                z3.Not(enabled[arc]),
                cap_carrier[arc] == 0,
            ))
            solver.add(z3.Implies(
                thin(arc),
                cap_carrier[arc] <= 1,
            ))
            solver.add(z3.Implies(
                mid(arc),
                cap_carrier[arc] <= 2,
            ))
        for vertex in range(args.nodes):
            carrier_balance = z3.Sum(*(
                [cap_carrier[arc] for arc in outgoing[vertex]]
                + [-cap_carrier[arc] for arc in incoming[vertex]]
            ))
            carrier_target = (
                3
                if vertex == 0
                else -1
                if vertex in terminals
                else 0
            )
            solver.add(carrier_balance == carrier_target)

    # Farkas certificate for infeasibility of the nonnegative labelled
    # variables.  Potentials use the same out-minus-in convention as the
    # primal balance equations.  Fixing their source values removes the
    # translation symmetry.
    potential = [
        [
            z3.Real(f"potential_{commodity}_{vertex}")
            for vertex in range(args.nodes)
        ]
        for commodity in range(3)
    ]
    for commodity in range(3):
        solver.add(potential[commodity][0] == 0)

    lower_multiplier = [
        z3.Real(f"lower_multiplier_{arc}")
        for arc in range(len(arcs))
    ]
    thin_multiplier = [
        z3.Real(f"thin_multiplier_{arc}")
        for arc in range(len(arcs))
    ]
    mid_multiplier = [
        z3.Real(f"mid_multiplier_{arc}")
        for arc in range(len(arcs))
    ]
    solver.add(*(value >= 0 for value in lower_multiplier))
    solver.add(*(value >= 0 for value in thin_multiplier))
    solver.add(*(value >= 0 for value in mid_multiplier))

    for arc, (tail, head) in enumerate(arcs):
        solver.add(z3.Implies(
            z3.Not(enabled[arc]),
            lower_multiplier[arc] == 0,
        ))
        solver.add(z3.Implies(
            z3.Not(enabled[arc]),
            thin_multiplier[arc] == 0,
        ))
        solver.add(z3.Implies(
            z3.Not(enabled[arc]),
            mid_multiplier[arc] == 0,
        ))
        solver.add(z3.Implies(
            z3.Not(thin(arc)),
            thin_multiplier[arc] == 0,
        ))
        solver.add(z3.Implies(
            z3.Not(mid(arc)),
            mid_multiplier[arc] == 0,
        ))
        for commodity in range(3):
            dual_column = (
                potential[commodity][tail]
                - potential[commodity][head]
                - lower_multiplier[arc]
                + thin_multiplier[arc]
                + (
                    mid_multiplier[arc]
                    if commodity < 2
                    else 0
                )
            )
            solver.add(z3.Implies(enabled[arc], dual_column >= 0))

    dual_rhs = (
        z3.Sum(*(
            potential[commodity][0]
            - potential[commodity][terminals[commodity]]
            for commodity in range(3)
        ))
        - z3.Sum(*(
            z3.If(
                lower[arc] == 0,
                0,
                z3.If(
                    lower[arc] == 1,
                    lower_multiplier[arc],
                    z3.If(
                        lower[arc] == 2,
                        2 * lower_multiplier[arc],
                        3 * lower_multiplier[arc],
                    ),
                ),
            )
            for arc in range(len(arcs))
        ))
        + z3.Sum(*thin_multiplier)
        + z3.Sum(*mid_multiplier)
    )
    # Any strict negative certificate can be positively rescaled to this
    # closed normalization.
    solver.add(dual_rhs <= -1)

    solver.set(
        timeout=max(1, round(args.timeout * 1000)),
        threads=args.threads,
    )
    status = solver.check()
    if status == z3.unsat:
        print("fractional Q2 projection dual: UNSAT")
        print(
            "scope: complete forward ordered potential DAG; "
            f"nodes={args.nodes}; terminals={terminals}; "
            f"demands={demands}; lower_model={args.lower_model}; "
            + (
                f"local_level={args.local_level}; "
                if args.lower_model == "local"
                else ""
            )
            + (
                "base lower/class rows required; "
                if args.lower_model != "exact"
                else ""
            )
            + (
                "integral CAP carrier required; "
                if args.require_cap_carrier
                else ""
            )
            + (
                "blue-excess lower inequality required; "
                if args.blue_excess_lower
                else ""
            )
            + (
                "raw asymmetric lower-window inequality required; "
                if args.raw_excess_lower
                else ""
            )
            + (
                "all deficient arcs required to have lower count two; "
                if args.deficient_lower_two
                else ""
            )
            + (
                "discounted lower-support inequality required; "
                if args.discounted_lower_support
                else ""
            )
            + (
                f"at most {args.max_enabled_arcs} enabled arcs; "
                if args.max_enabled_arcs
                else ""
            )
            + "all support subgraphs; exact Farkas certificate; "
            "bounded evidence only"
        )
        return
    if status == z3.unknown:
        print(
            "fractional Q2 projection dual: "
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
        name="q2-fractional-projection-dual-smt-counterexample",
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
            instance, tuple(commodity_flow), commodity_id
        ):
            raise AssertionError(
                f"invalid reconstructed commodity {commodity_id}"
            )
    data = q2.q2_data(instance, commodity)
    if any(value <= 0 for value in data.total):
        raise AssertionError("reconstructed support contains a zero arc")
    lower_values = tuple(
        model.eval(lower[arc]).as_long()
        for arc in selected_arc_ids
    )
    literal_lower_match = lower_values == tuple(data.lower)
    literal_lower_mismatches = tuple(
        (
            arc,
            instance.arcs[arc],
            lower_values[arc],
            data.lower[arc],
        )
        for arc in range(len(instance.arcs))
        if lower_values[arc] != data.lower[arc]
    )
    if (
        args.lower_model == "exact"
        and not literal_lower_match
    ):
        raise AssertionError("reconstructed lower counts disagree")
    if args.lower_model != "exact":
        for arc in range(len(instance.arcs)):
            lower_value = lower_values[arc]
            p1_exact = commodity[0][arc] / d1
            p2_exact = commodity[1][arc] / d2
            p3_exact = commodity[2][arc] / d3
            normalized_exact = p1_exact + p2_exact + p3_exact
            total_exact = data.total[arc]
            if lower_value < 0 or lower_value > 3:
                raise AssertionError(
                    "reconstructed relaxed lower is outside 0..3"
                )
            if total_exact < d3 and lower_value != 0:
                raise AssertionError(
                    "reconstructed relaxed thin lower is nonzero"
                )
            if (
                d3 <= total_exact < d2
                and lower_value > 1
            ):
                raise AssertionError(
                    "reconstructed relaxed mid lower exceeds one"
                )
            if args.lower_model == "local":
                if (
                    args.local_level >= 1
                    and not lower_value < normalized_exact + 1
                ):
                    raise AssertionError(
                        "reconstructed local level-one row fails"
                    )
                if (
                    args.local_level >= 2
                    and lower_value > 0
                    and not d3 * lower_value < total_exact
                ):
                    raise AssertionError(
                        "reconstructed local strict-support row fails"
                    )
                if (
                    args.local_level >= 3
                    and d1 * max(lower_value - 1, 0) > total_exact
                ):
                    raise AssertionError(
                        "reconstructed local shifted-lower row fails"
                    )
                if args.local_level >= 4:
                    for level in range(1, 4):
                        if (
                            lower_value >= level
                            and not (
                                normalized_exact > level
                                or total_exact > level * d3 + rho1
                            )
                        ):
                            raise AssertionError(
                                "reconstructed local threshold row fails"
                            )
                if (
                    args.local_level >= 5
                    and d3 <= total_exact < d2
                    and lower_value
                    != int(normalized_exact > 1)
                ):
                    raise AssertionError(
                        "reconstructed local exact-mid row fails"
                    )
            if (
                args.blue_excess_lower
                and lower_value > normalized_exact
                and not (
                    d3 * (lower_value - normalized_exact)
                    < rho1 * (p1_exact + p2_exact - 1)
                )
            ):
                raise AssertionError(
                    "reconstructed blue-excess lower row fails"
                )
            if (
                args.raw_excess_lower
                and lower_value > normalized_exact
                and not (
                    d3 * (lower_value - normalized_exact)
                    < rho2 * p2_exact - rho1 * (1 - p1_exact)
                )
            ):
                raise AssertionError(
                    "reconstructed raw-excess lower row fails"
                )
            if (
                args.deficient_lower_two
                and lower_value > normalized_exact
                and lower_value != 2
            ):
                raise AssertionError(
                    "reconstructed deficient arc does not have lower two"
                )
            if (
                args.discounted_lower_support
                and lower_value > 0
                and not (
                    d3 * lower_value
                    < total_exact - rho1 * p1_exact
                )
            ):
                raise AssertionError(
                    "reconstructed discounted lower-support row fails"
                )
    cap_carrier_exact = None
    if cap_carrier is not None:
        cap_carrier_exact = tuple(
            model.eval(cap_carrier[arc]).as_long()
            for arc in selected_arc_ids
        )
        if any(
            cap_carrier_exact[arc] < lower_values[arc]
            for arc in range(len(instance.arcs))
        ):
            raise AssertionError(
                "reconstructed CAP carrier violates the lower row"
            )
        if any(
            data.total[arc] < d3 and cap_carrier_exact[arc] > 1
            for arc in range(len(instance.arcs))
        ):
            raise AssertionError(
                "reconstructed CAP carrier violates a thin cap"
            )
        if any(
            d3 <= data.total[arc] < d2
            and cap_carrier_exact[arc] > 2
            for arc in range(len(instance.arcs))
        ):
            raise AssertionError(
                "reconstructed CAP carrier violates a mid cap"
            )
        for vertex in range(args.nodes):
            out_value = sum(
                cap_carrier_exact[arc]
                for arc, (tail, _head) in enumerate(instance.arcs)
                if tail == vertex
            )
            in_value = sum(
                cap_carrier_exact[arc]
                for arc, (_tail, head) in enumerate(instance.arcs)
                if head == vertex
            )
            expected = (
                3
                if vertex == 0
                else -1
                if vertex in terminals
                else 0
            )
            if out_value - in_value != expected:
                raise AssertionError(
                    "reconstructed CAP carrier has wrong divergence"
                )

    potential_exact = [
        [
            exact_fraction(model.eval(value, model_completion=True))
            for value in row
        ]
        for row in potential
    ]
    lower_exact = [
        exact_fraction(model.eval(
            lower_multiplier[arc], model_completion=True
        ))
        for arc in selected_arc_ids
    ]
    thin_exact = [
        exact_fraction(model.eval(
            thin_multiplier[arc], model_completion=True
        ))
        for arc in selected_arc_ids
    ]
    mid_exact = [
        exact_fraction(model.eval(
            mid_multiplier[arc], model_completion=True
        ))
        for arc in selected_arc_ids
    ]
    if any(value < 0 for value in lower_exact):
        raise AssertionError(
            "reconstructed lower multiplier is negative"
        )
    if any(value < 0 for value in thin_exact):
        raise AssertionError(
            "reconstructed thin multiplier is negative"
        )
    if any(value < 0 for value in mid_exact):
        raise AssertionError(
            "reconstructed mid multiplier is negative"
        )
    for arc in range(len(instance.arcs)):
        if data.total[arc] >= d3 and thin_exact[arc] != 0:
            raise AssertionError(
                "reconstructed thin multiplier is active off thin arcs"
            )
        if (
            not d3 <= data.total[arc] < d2
            and mid_exact[arc] != 0
        ):
            raise AssertionError(
                "reconstructed mid multiplier is active off mid arcs"
            )
    for local_arc, global_arc in enumerate(selected_arc_ids):
        tail, head = arcs[global_arc]
        for commodity_id in range(3):
            dual_column = (
                potential_exact[commodity_id][tail]
                - potential_exact[commodity_id][head]
                - lower_exact[local_arc]
                + thin_exact[local_arc]
                + (
                    mid_exact[local_arc]
                    if commodity_id < 2
                    else 0
                )
            )
            if dual_column < 0:
                raise AssertionError(
                    "reconstructed Farkas column is negative"
                )
    dual_rhs_exact = (
        sum(
            potential_exact[commodity_id][0]
            - potential_exact[commodity_id][terminals[commodity_id]]
            for commodity_id in range(3)
        )
        - sum(
            lower_values[arc] * lower_exact[arc]
            for arc in range(len(instance.arcs))
        )
        + sum(thin_exact)
        + sum(mid_exact)
    )
    if dual_rhs_exact >= 0:
        raise AssertionError(
            "reconstructed Farkas right-hand side is not negative"
        )

    exact_window_model = (
        args.lower_model == "exact" or literal_lower_match
    )
    if exact_window_model:
        exact_q2, witness, routing_count = q2.exact_exhaustive_decision(
            instance,
            data,
            max_routings=args.routing_limit,
        )
    else:
        exact_q2, witness, routing_count = exact_relaxed_decision(
            instance,
            data.total,
            lower_values,
            args.routing_limit,
        )
    if exact_q2 is None:
        raise AssertionError(
            f"SAT model routing product {routing_count} exceeds "
            f"--routing-limit {args.routing_limit}; exact independent "
            "classification required"
        )
    if exact_q2 or witness is not None:
        raise AssertionError(
            "Farkas-infeasible fractional system has an integral witness"
        )

    print(
        "fractional Q2 projection dual: "
        + (
            "SAT exact Q2 counterexample"
            if exact_window_model
            else f"SAT relaxed-{args.lower_model} obstruction"
        )
    )
    if args.lower_model != "exact" and literal_lower_match:
        print(
            "classification: the relaxed encoding reproduced the literal "
            "lower window exactly; this is not a hypothesis-separation "
            "witness"
        )
    elif args.lower_model != "exact":
        print(
            "classification: hypothesis-separation witness only; "
            "the synthesized lower vector differs from the literal Q2 "
            "lower window"
        )
    print({
        "enabled_arcs": len(selected_arc_ids),
        "arcs": list(instance.arcs),
        "lower": list(lower_values),
        "literal_lower": list(data.lower),
        "literal_lower_mismatches": list(literal_lower_mismatches),
        "cap_carrier": (
            list(cap_carrier_exact)
            if cap_carrier_exact is not None
            else None
        ),
        "routing_count": routing_count,
        "dual_rhs": str(dual_rhs_exact),
        "potential": [
            [str(value) for value in row]
            for row in potential_exact
        ],
        "lower_multiplier": [str(value) for value in lower_exact],
        "thin_multiplier": [str(value) for value in thin_exact],
        "mid_multiplier": [str(value) for value in mid_exact],
        "commodity": [
            [str(value) for value in row]
            for row in commodity
        ],
    })
    raise SystemExit(1)


if __name__ == "__main__":
    main()
