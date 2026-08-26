# /// script
# requires-python = ">=3.13"
# dependencies = [
#   "z3-solver>=4.15.3.0",
# ]
# ///
"""Bounded exact denominator-two gate for abstract Q2 projection.

The searched implication is only

    denominator-two fractional labelled feasibility
        ==> integral labelled path feasibility.

The model retains the literal abstract rows: an integral lower count on
every arc, aggregate capacity one on thin arcs, and capacity one for the
first two (blue) labels on mid arcs.  Arc classes and lower counts are
synthesized; no Q2 real-flow window, demand values, CAP theorem, or
ENTRY-COUNT theorem is assumed.  Consequently, a replayed SAT gap
refutes only this abstract implication.  It is not a Q2 counterexample.

Every fractional path weight is an integer multiple of one half.  This
path representation is exact for denominator-two unit flows on an
ordered DAG: after multiplication by two, integral flow decomposition
gives two source-terminal paths, counted with multiplicity.

The potential topology is the complete forward ordered DAG.  The actual
graph is the exact positive support of the synthesized fractional
witness.  This support convention is without loss for finding an
abstract gap: unused arcs can be deleted, and deletion cannot create an
integral labelled triple.

UNSAT is finite computational evidence only.  UNKNOWN is inconclusive.
Any SAT gap is independently replayed with ``int`` and ``Fraction``
before certificate-ready JSON is printed.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from dataclasses import dataclass
from enum import Enum
from fractions import Fraction
from typing import Iterable

import z3


THIN = 0
MID = 1
FAT = 2
CLASS_NAMES = {THIN: "thin", MID: "mid", FAT: "fat"}


class SearchStatus(Enum):
    """The three logically distinct outcomes of one bounded search."""

    UNSAT = "UNSAT"
    SAT_GAP = "SAT_GAP"
    UNKNOWN = "UNKNOWN"


class ReplayError(RuntimeError):
    """Raised when exact replay disagrees with the SMT result."""


def require(condition: bool, message: str) -> None:
    """Check a replay condition even when Python assertions are disabled."""

    if not condition:
        raise ReplayError(message)


@dataclass(frozen=True)
class Instance:
    nodes: int
    terminals: tuple[int, int, int]
    arcs: tuple[tuple[int, int], ...]
    paths: tuple[
        tuple[tuple[int, ...], ...],
        tuple[tuple[int, ...], ...],
        tuple[tuple[int, ...], ...],
    ]


@dataclass(frozen=True)
class Candidate:
    classes: tuple[int, ...]
    lower: tuple[int, ...]
    multiplicities: tuple[
        tuple[int, ...],
        tuple[int, ...],
        tuple[int, ...],
    ]


@dataclass(frozen=True)
class Replay:
    arc_counts: tuple[
        tuple[int, ...],
        tuple[int, ...],
        tuple[int, ...],
    ]
    enabled: tuple[bool, ...]
    enabled_routings: int
    feasible_routings: tuple[tuple[int, int, int], ...]


@dataclass(frozen=True)
class SearchResult:
    status: SearchStatus
    instance: Instance
    path_counts: tuple[int, int, int]
    routing_count: int
    candidate: Candidate | None = None
    replay: Replay | None = None
    reason: str = ""


@dataclass
class SmtSystem:
    solver: z3.Solver
    classes: list[z3.ArithRef]
    lower: list[z3.ArithRef]
    multiplicities: list[list[z3.ArithRef]]
    arc_counts: list[list[z3.ArithRef]]
    routing_feasible: list[z3.BoolRef]


def complete_ordered_arcs(nodes: int) -> tuple[tuple[int, int], ...]:
    return tuple(
        (tail, head)
        for tail in range(nodes)
        for head in range(tail + 1, nodes)
    )


def ordered_paths(
    terminal: int,
    arc_index: dict[tuple[int, int], int],
) -> tuple[tuple[int, ...], ...]:
    """Enumerate all paths from source zero to one terminal."""

    interior = tuple(range(1, terminal))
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
    return tuple(result)


def make_instance(
    nodes: int,
    terminals: tuple[int, int, int],
    path_limit: int,
) -> Instance:
    if nodes < 4:
        raise ValueError("at least four nodes are required")
    if len(set(terminals)) != 3:
        raise ValueError("the three terminals must be distinct")
    if any(terminal <= 0 or terminal >= nodes for terminal in terminals):
        raise ValueError("terminal ranks must lie in 1..nodes-1")

    path_counts = tuple(1 << (terminal - 1) for terminal in terminals)
    if any(count > path_limit for count in path_counts):
        raise OverflowError(
            "path limit exceeded before enumeration: "
            f"counts={path_counts}, limit={path_limit}"
        )
    arcs = complete_ordered_arcs(nodes)
    arc_index = {arc: index for index, arc in enumerate(arcs)}
    paths = tuple(
        ordered_paths(terminal, arc_index)
        for terminal in terminals
    )
    return Instance(
        nodes=nodes,
        terminals=terminals,
        arcs=arcs,
        paths=paths,
    )


def routing_indices(instance: Instance) -> Iterable[tuple[int, int, int]]:
    return itertools.product(*(
        range(len(row))
        for row in instance.paths
    ))


def build_smt_system(instance: Instance) -> SmtSystem:
    """Build the fractional rows and exact integral-routing predicates."""

    arc_count = len(instance.arcs)
    classes = [z3.Int(f"class_{arc}") for arc in range(arc_count)]
    lower = [z3.Int(f"lower_{arc}") for arc in range(arc_count)]
    multiplicities = [
        [
            z3.Int(f"mult_{commodity}_{path_id}")
            for path_id in range(len(path_row))
        ]
        for commodity, path_row in enumerate(instance.paths)
    ]
    solver = z3.Solver()

    for row in multiplicities:
        solver.add(*(z3.And(value >= 0, value <= 2) for value in row))
        solver.add(z3.Sum(row) == 2)

    arc_counts: list[list[z3.ArithRef]] = [
        [
            z3.Sum([
                multiplicities[commodity][path_id]
                for path_id, path in enumerate(instance.paths[commodity])
                if arc in path
            ])
            for arc in range(arc_count)
        ]
        for commodity in range(3)
    ]

    for arc in range(arc_count):
        total = z3.Sum([arc_counts[i][arc] for i in range(3)])
        blue = arc_counts[0][arc] + arc_counts[1][arc]
        solver.add(classes[arc] >= THIN, classes[arc] <= FAT)
        solver.add(lower[arc] >= 0, lower[arc] <= 3)
        solver.add(total >= 2 * lower[arc])
        solver.add(z3.Implies(
            classes[arc] == THIN,
            z3.And(lower[arc] == 0, total <= 2),
        ))
        solver.add(z3.Implies(
            classes[arc] == MID,
            z3.And(lower[arc] <= 1, blue <= 2),
        ))

    routing_feasible: list[z3.BoolRef] = []
    for routing in routing_indices(instance):
        used = [set(instance.paths[i][routing[i]]) for i in range(3)]
        rows: list[z3.BoolRef] = []

        # The actual graph is the positive support of the fractional
        # witness.  Every selected integral path must stay in it.
        for commodity in range(3):
            for arc in used[commodity]:
                rows.append(
                    z3.Sum([arc_counts[i][arc] for i in range(3)]) > 0
                )

        for arc in range(arc_count):
            bits = [int(arc in used[i]) for i in range(3)]
            integral_total = sum(bits)
            integral_blue = bits[0] + bits[1]
            rows.append(lower[arc] <= integral_total)
            rows.append(z3.Or(
                classes[arc] != THIN,
                integral_total <= 1,
            ))
            rows.append(z3.Or(
                classes[arc] != MID,
                integral_blue <= 1,
            ))
        routing_feasible.append(z3.And(rows))

    return SmtSystem(
        solver=solver,
        classes=classes,
        lower=lower,
        multiplicities=multiplicities,
        arc_counts=arc_counts,
        routing_feasible=routing_feasible,
    )


def extract_candidate(system: SmtSystem, model: z3.ModelRef) -> Candidate:
    return Candidate(
        classes=tuple(
            model.eval(value, model_completion=True).as_long()
            for value in system.classes
        ),
        lower=tuple(
            model.eval(value, model_completion=True).as_long()
            for value in system.lower
        ),
        multiplicities=tuple(
            tuple(
                model.eval(value, model_completion=True).as_long()
                for value in row
            )
            for row in system.multiplicities
        ),
    )


def path_vertices(instance: Instance, path: tuple[int, ...]) -> list[int]:
    require(bool(path), "a source-terminal path cannot be empty")
    first_tail, first_head = instance.arcs[path[0]]
    require(first_tail == 0, "path does not start at source zero")
    vertices = [first_tail, first_head]
    for arc in path[1:]:
        tail, head = instance.arcs[arc]
        require(vertices[-1] == tail, "path arc sequence is disconnected")
        vertices.append(head)
    return vertices


def replay_candidate(
    instance: Instance,
    candidate: Candidate,
    *,
    expect_gap: bool,
) -> Replay:
    """Independently replay a model using only exact Python arithmetic."""

    arc_count = len(instance.arcs)
    require(len(candidate.classes) == arc_count, "wrong class vector length")
    require(len(candidate.lower) == arc_count, "wrong lower vector length")
    require(len(candidate.multiplicities) == 3, "expected three labels")

    for commodity, row in enumerate(candidate.multiplicities):
        require(
            len(row) == len(instance.paths[commodity]),
            f"wrong path vector length for label {commodity + 1}",
        )
        require(
            all(value in (0, 1, 2) for value in row),
            f"non-denominator-two multiplicity for label {commodity + 1}",
        )
        weights = [Fraction(value, 2) for value in row]
        require(
            sum(weights, Fraction(0)) == Fraction(1),
            f"path weights for label {commodity + 1} do not sum to one",
        )
        for path in instance.paths[commodity]:
            vertices = path_vertices(instance, path)
            require(
                vertices[-1] == instance.terminals[commodity],
                f"path for label {commodity + 1} has wrong terminal",
            )
            require(
                all(tail < head for tail, head in zip(vertices, vertices[1:])),
                "path is not forward ordered",
            )

    arc_counts = tuple(
        tuple(
            sum(
                candidate.multiplicities[commodity][path_id]
                for path_id, path in enumerate(instance.paths[commodity])
                if arc in path
            )
            for arc in range(arc_count)
        )
        for commodity in range(3)
    )
    enabled = tuple(
        sum(arc_counts[i][arc] for i in range(3)) > 0
        for arc in range(arc_count)
    )

    for arc in range(arc_count):
        arc_class = candidate.classes[arc]
        lower = candidate.lower[arc]
        counts = [arc_counts[i][arc] for i in range(3)]
        total = sum(Fraction(value, 2) for value in counts)
        blue = Fraction(counts[0] + counts[1], 2)
        require(arc_class in CLASS_NAMES, f"invalid class on arc {arc}")
        require(0 <= lower <= 3, f"invalid lower count on arc {arc}")
        require(total >= lower, f"fractional lower row fails on arc {arc}")
        if arc_class == THIN:
            require(lower == 0, f"thin lower count is positive on arc {arc}")
            require(total <= 1, f"fractional thin cap fails on arc {arc}")
        if arc_class == MID:
            require(lower <= 1, f"mid lower count exceeds one on arc {arc}")
            require(blue <= 1, f"fractional mid-blue cap fails on arc {arc}")

    enabled_routings = 0
    feasible_routings: list[tuple[int, int, int]] = []
    for routing in routing_indices(instance):
        used = [set(instance.paths[i][routing[i]]) for i in range(3)]
        if any(
            not enabled[arc]
            for commodity in range(3)
            for arc in used[commodity]
        ):
            continue
        enabled_routings += 1
        feasible = True
        for arc in range(arc_count):
            bits = [int(arc in used[i]) for i in range(3)]
            total = sum(bits)
            if candidate.lower[arc] > total:
                feasible = False
                break
            if candidate.classes[arc] == THIN and total > 1:
                feasible = False
                break
            if candidate.classes[arc] == MID and bits[0] + bits[1] > 1:
                feasible = False
                break
        if feasible:
            feasible_routings.append(routing)

    if expect_gap:
        require(
            not feasible_routings,
            "SMT claimed a gap but exact replay found an integral triple",
        )
    else:
        require(
            bool(feasible_routings),
            "positive control has no integral labelled triple",
        )
    return Replay(
        arc_counts=arc_counts,
        enabled=enabled,
        enabled_routings=enabled_routings,
        feasible_routings=tuple(feasible_routings),
    )


def solve_gap(
    instance: Instance,
    timeout_seconds: float,
    routing_limit: int,
) -> SearchResult:
    path_counts = tuple(len(row) for row in instance.paths)
    routing_count = math.prod(path_counts)
    if routing_count > routing_limit:
        return SearchResult(
            status=SearchStatus.UNKNOWN,
            instance=instance,
            path_counts=path_counts,
            routing_count=routing_count,
            reason=(
                "routing limit exceeded before SMT construction: "
                f"{routing_count} > {routing_limit}"
            ),
        )

    system = build_smt_system(instance)
    for feasible in system.routing_feasible:
        system.solver.add(z3.Not(feasible))
    system.solver.set(timeout=max(1, round(timeout_seconds * 1000)))
    status = system.solver.check()
    if status == z3.unsat:
        return SearchResult(
            status=SearchStatus.UNSAT,
            instance=instance,
            path_counts=path_counts,
            routing_count=routing_count,
        )
    if status == z3.unknown:
        return SearchResult(
            status=SearchStatus.UNKNOWN,
            instance=instance,
            path_counts=path_counts,
            routing_count=routing_count,
            reason=system.solver.reason_unknown(),
        )

    candidate = extract_candidate(system, system.solver.model())
    replay = replay_candidate(instance, candidate, expect_gap=True)
    return SearchResult(
        status=SearchStatus.SAT_GAP,
        instance=instance,
        path_counts=path_counts,
        routing_count=routing_count,
        candidate=candidate,
        replay=replay,
    )


def control_candidate(instance: Instance) -> Candidate:
    """A nontrivial half-integral witness with feasible integral triples."""

    require(instance.nodes == 5, "control instance must have five nodes")
    require(
        instance.terminals == (2, 3, 4),
        "control terminals must be (2, 3, 4)",
    )
    arc_index = {arc: index for index, arc in enumerate(instance.arcs)}
    shared = arc_index[(0, 1)]
    support = {shared}
    target_paths: list[set[tuple[int, ...]]] = []
    for terminal in instance.terminals:
        direct = (arc_index[(0, terminal)],)
        via_one = (shared, arc_index[(1, terminal)])
        target_paths.append({direct, via_one})
        support.update(direct)
        support.update(via_one)

    classes = tuple(
        MID if arc == shared else THIN if arc in support else FAT
        for arc in range(len(instance.arcs))
    )
    lower = tuple(
        1 if arc == shared else 0
        for arc in range(len(instance.arcs))
    )
    multiplicities = tuple(
        tuple(
            1 if path in target_paths[commodity] else 0
            for path in instance.paths[commodity]
        )
        for commodity in range(3)
    )
    return Candidate(
        classes=classes,
        lower=lower,
        multiplicities=multiplicities,
    )


def run_positive_control(timeout_seconds: float) -> tuple[Candidate, Replay]:
    """Ask SMT for a fixed SAT half-integral/integral control."""

    instance = make_instance(5, (2, 3, 4), path_limit=16)
    expected = control_candidate(instance)
    system = build_smt_system(instance)

    for arc, value in enumerate(expected.classes):
        system.solver.add(system.classes[arc] == value)
    for arc, value in enumerate(expected.lower):
        system.solver.add(system.lower[arc] == value)
    for commodity, row in enumerate(expected.multiplicities):
        for path_id, value in enumerate(row):
            system.solver.add(
                system.multiplicities[commodity][path_id] == value
            )
    system.solver.add(z3.Or(system.routing_feasible))
    system.solver.set(timeout=max(1, round(timeout_seconds * 1000)))
    status = system.solver.check()
    if status != z3.sat:
        reason = system.solver.reason_unknown() if status == z3.unknown else ""
        raise ReplayError(
            "positive control did not return SAT: "
            f"status={status}; reason={reason}"
        )
    extracted = extract_candidate(system, system.solver.model())
    require(extracted == expected, "SMT changed the fixed positive control")
    replay = replay_candidate(instance, extracted, expect_gap=False)
    return extracted, replay


def certificate_payload(result: SearchResult) -> dict[str, object]:
    require(result.status == SearchStatus.SAT_GAP, "result is not SAT")
    require(result.candidate is not None, "SAT result has no candidate")
    require(result.replay is not None, "SAT result has no replay")
    instance = result.instance
    candidate = result.candidate
    replay = result.replay

    enabled_arcs = []
    for arc, (tail, head) in enumerate(instance.arcs):
        if not replay.enabled[arc]:
            continue
        counts = [replay.arc_counts[i][arc] for i in range(3)]
        enabled_arcs.append({
            "id": arc,
            "tail": tail,
            "head": head,
            "class": CLASS_NAMES[candidate.classes[arc]],
            "lower": candidate.lower[arc],
            "label_flow": [str(Fraction(value, 2)) for value in counts],
            "aggregate_flow": str(Fraction(sum(counts), 2)),
        })

    fractional_paths = []
    for commodity, row in enumerate(candidate.multiplicities):
        nonzero = []
        for path_id, multiplicity in enumerate(row):
            if multiplicity == 0:
                continue
            path = instance.paths[commodity][path_id]
            nonzero.append({
                "path_id": path_id,
                "vertices": path_vertices(instance, path),
                "arc_ids": list(path),
                "multiplicity": multiplicity,
                "weight": str(Fraction(multiplicity, 2)),
            })
        fractional_paths.append({
            "label": commodity + 1,
            "terminal": instance.terminals[commodity],
            "paths": nonzero,
        })

    return {
        "schema": "q2-abstract-denominator-two-gap-v1",
        "status": SearchStatus.SAT_GAP.value,
        "scope": (
            "Exact counterexample only to the abstract denominator-two "
            "fractional-to-integral labelled implication; not a Q2 "
            "counterexample without a valid Q2 real-flow/literal-window "
            "reconstruction."
        ),
        "nodes": instance.nodes,
        "source": 0,
        "terminals": list(instance.terminals),
        "potential_path_counts": list(result.path_counts),
        "potential_routing_count": result.routing_count,
        "enabled_arcs": enabled_arcs,
        "fractional_paths": fractional_paths,
        "exact_replay": {
            "enabled_routing_count": replay.enabled_routings,
            "feasible_integral_routing_count": len(
                replay.feasible_routings
            ),
            "fractional_rows": "PASS",
            "absence_of_integral_triple": "PASS",
        },
    }


def terminal_cases(
    nodes: int,
    requested: tuple[int, int, int],
    all_placements: bool,
) -> list[tuple[int, int, int]]:
    if not all_placements:
        return [requested]
    result = []
    for triple in itertools.combinations(range(1, nodes), 3):
        for red in triple:
            blue = tuple(value for value in triple if value != red)
            result.append((blue[0], blue[1], red))
    return result


def parse_terminals(raw: str) -> tuple[int, int, int]:
    values = tuple(int(value) for value in raw.split(","))
    if len(values) != 3:
        raise argparse.ArgumentTypeError(
            "expected three comma-separated terminal ranks"
        )
    return values


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "bounded exact denominator-two abstract Q2 projection gate"
        )
    )
    parser.add_argument("--nodes", type=int, default=5)
    parser.add_argument(
        "--terminals",
        type=parse_terminals,
        default=(2, 3, 4),
    )
    parser.add_argument("--timeout", type=float, default=60.0)
    parser.add_argument("--path-limit", type=int, default=1024)
    parser.add_argument("--routing-limit", type=int, default=150_000)
    parser.add_argument(
        "--all-terminal-placements",
        action="store_true",
        help=(
            "check every terminal placement, modulo symmetry between "
            "the first two labels"
        ),
    )
    parser.add_argument(
        "--positive-control-only",
        action="store_true",
        help="run only the mandatory SAT/integral reconstruction control",
    )
    parser.add_argument(
        "--skip-positive-control",
        action="store_true",
        help="skip the control for repeated bounded campaign slices",
    )
    args = parser.parse_args()

    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout must be finite and positive")
    if args.path_limit <= 0 or args.routing_limit <= 0:
        parser.error("path and routing limits must be positive")
    if args.positive_control_only and args.skip_positive_control:
        parser.error(
            "--positive-control-only conflicts with --skip-positive-control"
        )
    if not args.positive_control_only:
        if args.nodes < 4:
            parser.error("--nodes must be at least four")
        if not args.all_terminal_placements:
            if len(set(args.terminals)) != 3:
                parser.error("the three terminals must be distinct")
            if any(
                terminal <= 0 or terminal >= args.nodes
                for terminal in args.terminals
            ):
                parser.error("terminal ranks must lie in 1..nodes-1")

    if not args.skip_positive_control:
        _, control_replay = run_positive_control(args.timeout)
        first = control_replay.feasible_routings[0]
        print(
            "positive control: SAT; exact Fraction replay=PASS; "
            f"enabled_routings={control_replay.enabled_routings}; "
            f"feasible_integral_routings="
            f"{len(control_replay.feasible_routings)}; "
            f"first_integral_routing={first}",
            flush=True,
        )
    if args.positive_control_only:
        print(
            "positive control scope: denominator-two fractional witness "
            "and integral labelled triple reconstruction"
        )
        return 0

    cases = terminal_cases(
        args.nodes,
        args.terminals,
        args.all_terminal_placements,
    )
    unknown_count = 0
    for case_id, terminals in enumerate(cases, start=1):
        try:
            instance = make_instance(
                args.nodes,
                terminals,
                args.path_limit,
            )
        except OverflowError as error:
            # Keep limit exhaustion logically separate from solver UNSAT.
            unknown_count += 1
            print(
                f"case {case_id}/{len(cases)} terminals={terminals}: "
                f"UNKNOWN; reason={error}",
                flush=True,
            )
            continue
        result = solve_gap(
            instance,
            args.timeout,
            args.routing_limit,
        )
        print(
            f"case {case_id}/{len(cases)} terminals={terminals}: "
            f"{result.status.value}; paths={result.path_counts}; "
            f"routings={result.routing_count}"
            + (f"; reason={result.reason}" if result.reason else ""),
            flush=True,
        )
        if result.status == SearchStatus.SAT_GAP:
            print("certificate-ready exact replay model:")
            print(json.dumps(certificate_payload(result), indent=2))
            print(
                "SAT_GAP refutes only the abstract denominator-two "
                "implication. It is not a Q2 counterexample."
            )
            return 1
        if result.status == SearchStatus.UNKNOWN:
            unknown_count += 1

    if unknown_count:
        print(
            "bounded denominator-two search: UNKNOWN; at least one case "
            "was inconclusive. No theorem or survival claim follows."
        )
        return 2

    print(
        "bounded denominator-two search: UNSAT for "
        f"{len(cases)} terminal placement(s)"
    )
    print(
        "Computational evidence only; finite UNSAT is not an all-DAG "
        "integrality theorem and does not prove Q2."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
