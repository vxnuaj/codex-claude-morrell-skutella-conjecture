# /// script
# requires-python = ">=3.13"
# dependencies = [
#   "z3-solver>=4.15.3.0",
# ]
# ///
"""Find purely combinatorial obstructions to the Q2 path system.

This script deliberately forgets the fractional-flow origin of the arc
classes and hard lower counts.  On a fixed ordered DAG it asks for:

* one CAP-M1-feasible triple of terminal paths;
* abstract thin/mid/fat arc classes and admissible lower counts; but
* no Q2-feasible labelled path triple.

A SAT model is therefore *not* a Q2 counterexample.  It identifies the
extra combinatorial configurations that any proof must rule out using the
real fractional-flow/window identities.  UNSAT is scoped only to the fixed
ordered topology.
"""

from __future__ import annotations

import argparse
import itertools
from dataclasses import dataclass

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


@dataclass(frozen=True)
class AbstractModel:
    nodes: int
    terminals: tuple[int, int, int]
    arcs: tuple[tuple[int, int], ...]
    enabled: tuple[bool, ...]
    classes: tuple[int, ...]
    lower: tuple[int, ...]
    cap_routing: tuple[tuple[int, ...], ...]


def fractional_q2_feasible(model: AbstractModel) -> bool:
    """Check the path-weight LP for one abstract obstruction."""
    arc_index = {arc: index for index, arc in enumerate(model.arcs)}
    paths = [
        [
            path
            for path in ordered_paths(terminal, arc_index)
            if all(model.enabled[arc] for arc in path)
        ]
        for terminal in model.terminals
    ]
    solver = z3.Solver()
    weights = [
        [
            z3.Real(f"fractional_{commodity}_{path_id}")
            for path_id in range(len(path_list))
        ]
        for commodity, path_list in enumerate(paths)
    ]
    for row in weights:
        solver.add(*(weight >= 0 for weight in row))
        solver.add(z3.Sum(*row) == 1)

    arc_flow = [
        [
            z3.Sum(*(
                weights[commodity][path_id]
                for path_id, path in enumerate(paths[commodity])
                if arc in path
            ))
            for arc in range(len(model.arcs))
        ]
        for commodity in range(3)
    ]
    for arc in range(len(model.arcs)):
        total = z3.Sum(*(arc_flow[i][arc] for i in range(3)))
        solver.add(total >= model.lower[arc])
        if model.classes[arc] == THIN:
            solver.add(total <= 1)
        elif model.classes[arc] == MID:
            solver.add(arc_flow[0][arc] + arc_flow[1][arc] <= 1)
    return solver.check() == z3.sat


def solve_abstract(
    node_count: int,
    terminals: tuple[int, int, int],
    timeout_seconds: float,
    require_fractional_linked: bool = False,
) -> AbstractModel | None:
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
    routings = list(itertools.product(*paths))
    enabled = [z3.Bool(f"enabled_{arc}") for arc in range(len(arcs))]
    arc_class = [z3.Int(f"class_{arc}") for arc in range(len(arcs))]
    lower = [z3.Int(f"lower_{arc}") for arc in range(len(arcs))]
    solver = z3.Solver()

    for arc in range(len(arcs)):
        solver.add(arc_class[arc] >= THIN, arc_class[arc] <= FAT)
        solver.add(lower[arc] >= 0, lower[arc] <= 3)
        solver.add(z3.Implies(arc_class[arc] == THIN, lower[arc] == 0))
        solver.add(z3.Implies(arc_class[arc] == MID, lower[arc] <= 1))
        solver.add(z3.Implies(z3.Not(enabled[arc]), lower[arc] == 0))

    def path_available(path: tuple[int, ...]) -> z3.BoolRef:
        return z3.And(*(enabled[path_arc] for path_arc in path))

    for arc in range(len(arcs)):
        # Necessary load consequences of the real flow model, now relative
        # to the synthesized enabled subgraph.  If all available routes of
        # a commodity used ``arc``, its entire demand would traverse it.
        # Every demand is at least c, and d1,d2 are at least d2.
        for commodity, path_list in enumerate(paths):
            alternative = z3.Or(*(
                path_available(path)
                for path in path_list
                if arc not in path
            ))
            solver.add(z3.Implies(
                arc_class[arc] == THIN,
                alternative,
            ))
            if commodity < 2:
                solver.add(z3.Implies(
                    arc_class[arc] == MID,
                    alternative,
                ))

        possible = [
            z3.Or(*(
                path_available(path)
                for path in path_list
                if arc in path
            ))
            for path_list in paths
        ]
        solver.add(z3.Implies(
            enabled[arc],
            z3.Or(*possible),
        ))

        # If only commodity three can possibly use an enabled arc, its
        # aggregate load is at most c<d2.  Such an arc cannot be fat.
        # Moreover a positive Q2 lower count would imply x(a)>c, so its
        # lower count must vanish as well.
        only_three = z3.And(
            possible[2],
            z3.Not(possible[0]),
            z3.Not(possible[1]),
        )
        solver.add(z3.Implies(
            only_three,
            z3.And(arc_class[arc] != FAT, lower[arc] == 0),
        ))

        # On an arc usable by only one commodity, the normalized rounded
        # load is at most c and the correction branch cannot push it above
        # c (for commodity two this uses rho2 <= rho1).  Hence its hard
        # lower count is zero.
        exactly_one_possible = z3.Or(*(
            z3.And(
                possible[commodity],
                *(
                    z3.Not(possible[other])
                    for other in range(3)
                    if other != commodity
                ),
            )
            for commodity in range(3)
        ))
        solver.add(z3.Implies(exactly_one_possible, lower[arc] == 0))

    # Path-support domination supplies another exact piece of the real
    # flow semantics.  If every available commodity path using b also
    # uses a, then x(b) <= x(a).  A thin dominator forces b thin; a mid
    # dominator rules out b being fat and, since d2<2c and L(b)<x(b)/c
    # whenever L(b)>0, forces L(b)<=1.
    for dominator in range(len(arcs)):
        for dominated in range(len(arcs)):
            if dominator == dominated:
                continue
            bypasses = [
                path_available(path)
                for path_list in paths
                for path in path_list
                if dominated in path and dominator not in path
            ]
            domination = z3.Not(z3.Or(*bypasses))
            solver.add(z3.Implies(
                z3.And(enabled[dominated], domination,
                       arc_class[dominator] == THIN),
                arc_class[dominated] == THIN,
            ))
            solver.add(z3.Implies(
                z3.And(enabled[dominated], domination,
                       arc_class[dominator] == MID),
                z3.And(
                    arc_class[dominated] != FAT,
                    lower[dominated] <= 1,
                ),
            ))

    # A lower count three is quantitatively almost full: the exact window
    # identity gives x(a) > d1+2c = D-rho2.  Any arc b incompatible with a
    # on every available commodity path therefore has x(b)<rho2<c, so b is
    # thin and has lower count zero.
    for almost_full in range(len(arcs)):
        for incompatible in range(len(arcs)):
            if almost_full == incompatible:
                continue
            joint_paths = [
                path_available(path)
                for path_list in paths
                for path in path_list
                if almost_full in path and incompatible in path
            ]
            path_incompatible = z3.Not(z3.Or(*joint_paths))
            solver.add(z3.Implies(
                z3.And(
                    enabled[incompatible],
                    lower[almost_full] == 3,
                    path_incompatible,
                ),
                z3.And(
                    arc_class[incompatible] == THIN,
                    lower[incompatible] == 0,
                ),
            ))

    # If a has lower count three, less than rho2 total flow avoids it.
    # If every available t1- and t2-path that uses a subsequently also
    # uses b, then b carries more than d1+d2-rho2=d1+c>d2 and is fat.
    for almost_full in range(len(arcs)):
        for common_blue in range(len(arcs)):
            if almost_full == common_blue:
                continue
            blue_bypasses = [
                path_available(path)
                for commodity in range(2)
                for path in paths[commodity]
                if almost_full in path and common_blue not in path
            ]
            conditional_blue_domination = z3.Not(z3.Or(*blue_bypasses))
            solver.add(z3.Implies(
                z3.And(
                    enabled[common_blue],
                    lower[almost_full] == 3,
                    conditional_blue_domination,
                ),
                arc_class[common_blue] == FAT,
            ))

    # If a mid arc is mandatory for the entire t3 commodity, that unit
    # already contributes c to x(a), leaving less than rho2<c for the
    # first two commodities.  A downstream arc b that is t3-blind and
    # whose blue uses all pass through a is consequently thin with L=0.
    for t3_trunk in range(len(arcs)):
        t3_avoids = [
            path_available(path)
            for path in paths[2]
            if t3_trunk not in path
        ]
        t3_mandatory = z3.Not(z3.Or(*t3_avoids))
        for blue_only in range(len(arcs)):
            if t3_trunk == blue_only:
                continue
            t3_uses_blue_only = [
                path_available(path)
                for path in paths[2]
                if blue_only in path
            ]
            blue_bypasses_trunk = [
                path_available(path)
                for commodity in range(2)
                for path in paths[commodity]
                if blue_only in path and t3_trunk not in path
            ]
            solver.add(z3.Implies(
                z3.And(
                    enabled[blue_only],
                    arc_class[t3_trunk] == MID,
                    t3_mandatory,
                    z3.Not(z3.Or(*t3_uses_blue_only)),
                    z3.Not(z3.Or(*blue_bypasses_trunk)),
                ),
                z3.And(
                    arc_class[blue_only] == THIN,
                    lower[blue_only] == 0,
                ),
            ))

    cap_choices: list[z3.BoolRef] = []
    for routing_id, routing in enumerate(routings):
        used = [set(path) for path in routing]
        rows: list[z3.BoolRef] = []
        for path in routing:
            rows.extend(enabled[arc] for arc in path)
        for arc in range(len(arcs)):
            multiplicity = sum(int(arc in used[i]) for i in range(3))
            rows.append(lower[arc] <= multiplicity)
            rows.append(z3.Implies(
                arc_class[arc] == THIN,
                multiplicity <= 1,
            ))
            rows.append(z3.Implies(
                arc_class[arc] == MID,
                multiplicity <= 2,
            ))
        cap_choices.append(z3.And(*rows))

    # At least one ordinary CAP-M1 carrier/decomposition exists.
    solver.add(z3.Or(*cap_choices))

    # ENTRY-COUNT, now proved independently, supplies a two-unit residual
    # flow with lower (L-1)^+ and unit capacity on every finite arc.
    # Include that exact consequence so remaining SAT models isolate the
    # genuinely open one-path-completion obstruction.
    residual_choices: list[z3.BoolRef] = []
    for blue_routing in itertools.product(paths[0], paths[1]):
        used = [set(path) for path in blue_routing]
        rows: list[z3.BoolRef] = []
        for path in blue_routing:
            rows.extend(enabled[arc] for arc in path)
        for arc in range(len(arcs)):
            multiplicity = sum(
                int(arc in used[commodity])
                for commodity in range(2)
            )
            shifted = z3.If(lower[arc] >= 1, lower[arc] - 1, 0)
            rows.append(shifted <= multiplicity)
            rows.append(z3.Implies(
                arc_class[arc] != FAT,
                multiplicity <= 1,
            ))
        residual_choices.append(z3.And(*rows))
    solver.add(z3.Or(*residual_choices))

    # Every available labelled path triple violates literal Q2.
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
            multiplicity = p1 + p2 + p3
            failures.append(lower[arc] > multiplicity)
            if multiplicity >= 2:
                failures.append(arc_class[arc] == THIN)
            if p1 and p2:
                failures.append(arc_class[arc] == MID)
        solver.add(z3.Or(*failures))

    if require_fractional_linked:
        fractional_weights = [
            [
                z3.Real(f"linked_weight_{commodity}_{path_id}")
                for path_id in range(len(path_list))
            ]
            for commodity, path_list in enumerate(paths)
        ]
        for commodity, row in enumerate(fractional_weights):
            solver.add(*(weight >= 0 for weight in row))
            solver.add(z3.Sum(*row) == 1)
            for path_id, path in enumerate(paths[commodity]):
                solver.add(z3.Implies(
                    z3.Not(path_available(path)),
                    row[path_id] == 0,
                ))
        fractional_arc_flow = [
            [
                z3.Sum(*(
                    fractional_weights[commodity][path_id]
                    for path_id, path in enumerate(paths[commodity])
                    if arc in path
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

    # Delete irrelevant enabled arcs: every enabled arc must be used by at
    # least one path of at least one commodity.
    usable = [
        {
            arc
            for path_list in paths
            for path in path_list
            for arc in path
        }
    ][0]
    for arc in range(len(arcs)):
        if arc not in usable:
            solver.add(z3.Not(enabled[arc]))

    solver.set(timeout=max(1, round(timeout_seconds * 1000)))
    status = solver.check()
    if status == z3.unsat:
        return None
    if status == z3.unknown:
        raise RuntimeError(f"SMT inconclusive: {solver.reason_unknown()}")

    model = solver.model()
    selected_cap = next(
        routing
        for routing, choice in zip(routings, cap_choices, strict=True)
        if z3.is_true(model.eval(choice, model_completion=True))
    )
    return AbstractModel(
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
        cap_routing=tuple(tuple(path) for path in selected_cap),
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--nodes", type=int, default=5)
    parser.add_argument("--terminals", default="2,3,4")
    parser.add_argument("--timeout", type=float, default=60.0)
    parser.add_argument(
        "--require-fractional-linked",
        action="store_true",
        help="seek an integrality gap rather than mere infeasibility",
    )
    args = parser.parse_args()
    terminals = tuple(int(value) for value in args.terminals.split(","))
    if len(terminals) != 3:
        raise ValueError("expected three comma-separated terminal ranks")

    result = solve_abstract(
        args.nodes,
        terminals,
        args.timeout,
        args.require_fractional_linked,
    )
    if result is None:
        print("abstract Q2 obstruction: UNSAT on the selected topology")
        return

    labels = {THIN: "thin", MID: "mid", FAT: "fat"}
    print("abstract Q2 obstruction: SAT (not a flow-realized counterexample)")
    print(f"nodes={result.nodes}; terminals={result.terminals}")
    print(f"CAP routing={result.cap_routing}")
    print(f"fractional linked system={fractional_q2_feasible(result)}")
    for arc, endpoints in enumerate(result.arcs):
        if result.enabled[arc] or result.lower[arc] > 0:
            print(
                f"arc {arc} {endpoints}: enabled={result.enabled[arc]}, "
                f"class={labels[result.classes[arc]]}, "
                f"lower={result.lower[arc]}"
            )


if __name__ == "__main__":
    main()
