"""Falsify-first gate for Q2-09 / PC2.

Q2-01 identifies PC2 with an absorbed integral carrier and a designated
``s``--``t3`` path.  On a DAG, decomposing that carrier gives three
unit terminal paths ``P1, P2, P3``.  In the ``m=q=1`` regime the exact
constraints become

* ``c * (P1 + P2 + P3) >= x' + ell - c`` on every arc;
* ``P1 + P2 <= 1`` whenever the aggregate load is below ``d2``;
* ``P1 + P3 <= 1`` and ``P2 + P3 <= 1`` whenever the load is below
  ``d3``.

Conversely, the sum of any three paths satisfying these rows is a
Q2 carrier-path witness.  The MILP below decides precisely this finite
path system.  Every feasible witness is rechecked in Fraction
arithmetic.  Every reported infeasibility on a small graph is rechecked
by enumerating every path triple in exact arithmetic.

Finite zero-failure campaigns are computational evidence, not a proof
of Q2-09.
"""

from __future__ import annotations

import argparse
import itertools
import json
import pathlib
import random
import sys
from dataclasses import dataclass
from fractions import Fraction as F

import numpy as np
from scipy import sparse


REPO_ROOT = pathlib.Path(__file__).resolve().parents[4]
LEGACY_CODE = REPO_ROOT / "experiments" / "legacy" / "code"
AUDIT_VERIFICATION = REPO_ROOT / "audits" / "2026-07-23" / "verification"
THIS_DIR = pathlib.Path(__file__).resolve().parent

for directory in (LEGACY_CODE, AUDIT_VERIFICATION, THIS_DIR):
    sys.path.insert(0, str(directory))

import gen  # noqa: E402
from e1 import make_chain  # noqa: E402
from fc_check import nlo_vec  # noqa: E402
from sstar import exact_flow, flow_from_pw, window_data  # noqa: E402
from usflow import Instance, _solve_milp_highspy  # noqa: E402


DEMANDS = (
    (5, 4, 3),
    (7, 5, 4),
    (7, 6, 4),
    (9, 6, 5),
    (9, 7, 5),
    (9, 8, 5),
    (9, 9, 5),
    (11, 7, 6),
    (11, 8, 6),
    (11, 9, 6),
    (11, 10, 6),
    (13, 9, 7),
    (13, 10, 7),
    (13, 11, 7),
    (13, 12, 7),
)


@dataclass(frozen=True)
class Q2Data:
    total: tuple[F, ...]
    commodity: tuple[tuple[F, ...], ...]
    chain: tuple[F, F, F]
    xp: tuple[F, ...]
    ell: tuple[F, ...]
    lower: tuple[int, ...]


def q2_data(
    inst: Instance,
    commodity: tuple[list[F], list[F], list[F]],
) -> Q2Data:
    """Reconstruct the exact Q2 arc data from three commodity flows."""
    if not (
        inst.demands[0] >= inst.demands[1] >= inst.demands[2] > 0
    ):
        raise ValueError("demands must already be in descending order")
    chain = tuple(make_chain(list(inst.demands), "floor"))
    e1, e2, e3 = chain
    if e2 != e3 or e1 != e2:
        raise ValueError("Q2-09 is scoped to m=q=1")
    if inst.demands[1] % inst.demands[2] == 0:
        raise ValueError("the divisible chain-tail regime is not Q2")

    x1, x2, x3 = commodity
    total = tuple(
        x1[a] + x2[a] + x3[a] for a in range(len(inst.arcs))
    )
    xp, _upper, ell, _p1, _p2 = window_data(
        inst, chain, list(total), x1, x2
    )
    rho1 = inst.demands[0] - e1
    for arc in range(len(inst.arcs)):
        if xp[arc] + ell[arc] != max(
            xp[arc], total[arc] - rho1
        ):
            raise AssertionError(
                f"x'+ell linearization failed at arc {arc}"
            )
    lower = tuple(nlo_vec(inst, chain, xp, ell))
    return Q2Data(
        total=total,
        commodity=tuple(tuple(row) for row in commodity),
        chain=chain,
        xp=tuple(xp),
        ell=tuple(ell),
        lower=lower,
    )


def exact_commodity_flow(
    inst: Instance, values: tuple[F, ...], commodity: int
) -> bool:
    """Check nonnegativity and the literal single-commodity divergence."""
    terminal = inst.terminals[commodity]
    demand = inst.demands[commodity]
    if len(values) != len(inst.arcs) or any(value < 0 for value in values):
        return False
    for vertex in inst.nodes:
        divergence = sum(
            values[a]
            for a, (tail, _) in enumerate(inst.arcs)
            if tail == vertex
        ) - sum(
            values[a]
            for a, (_, head) in enumerate(inst.arcs)
            if head == vertex
        )
        wanted = (
            demand
            if vertex == inst.source
            else -demand
            if vertex == terminal
            else F(0)
        )
        if divergence != wanted:
            return False
    return True


def path_vector_is_valid(
    inst: Instance, vector: tuple[int, ...], terminal: object
) -> bool:
    """A binary unit flow on a DAG is exactly one directed path."""
    if len(vector) != len(inst.arcs) or any(value not in (0, 1) for value in vector):
        return False
    for vertex in inst.nodes:
        divergence = sum(
            vector[a]
            for a, (tail, _) in enumerate(inst.arcs)
            if tail == vertex
        ) - sum(
            vector[a]
            for a, (_, head) in enumerate(inst.arcs)
            if head == vertex
        )
        wanted = (
            1
            if vertex == inst.source
            else -1
            if vertex == terminal
            else 0
        )
        if divergence != wanted:
            return False
    return True


def exact_witness_check(
    inst: Instance,
    data: Q2Data,
    paths: tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]],
) -> tuple[bool, str | None]:
    """Check the exact three-path form of Q2-09."""
    if not all(
        path_vector_is_valid(inst, paths[i], inst.terminals[i])
        for i in range(3)
    ):
        return False, "path divergence or binarity"

    c = data.chain[2]
    d2, d3 = inst.demands[1], inst.demands[2]
    for arc in range(len(inst.arcs)):
        p1, p2, p3 = (paths[i][arc] for i in range(3))
        multiplicity = p1 + p2 + p3
        if c * multiplicity < data.xp[arc] + data.ell[arc] - c:
            return False, f"lower window at arc {arc}"
        if data.total[arc] < d2 and p1 + p2 > 1:
            return False, f"P1/P2 sharing below d2 at arc {arc}"
        if data.total[arc] < d3 and p1 + p3 > 1:
            return False, f"P1/P3 sharing below d3 at arc {arc}"
        if data.total[arc] < d3 and p2 + p3 > 1:
            return False, f"P2/P3 sharing below d3 at arc {arc}"
    return True, None


def numerical_witness_violation(
    inst: Instance,
    data: Q2Data,
    paths: tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]],
) -> tuple[float, str | None]:
    """Return the largest numerical violation of the three-path rows.

    This helper is only for the floating-point best-response oracle used
    by ``pc2_adversary.py``.  Exact campaign instances continue through
    ``exact_witness_check`` with zero tolerance.
    """
    if not all(
        path_vector_is_valid(inst, paths[i], inst.terminals[i])
        for i in range(3)
    ):
        return np.inf, "path divergence or binarity"

    c = float(data.chain[2])
    d2, d3 = (float(inst.demands[i]) for i in (1, 2))
    largest = 0.0
    reason: str | None = None
    for arc in range(len(inst.arcs)):
        p1, p2, p3 = (paths[i][arc] for i in range(3))
        lower_violation = (
            float(data.xp[arc])
            + float(data.ell[arc])
            - c
            - c * (p1 + p2 + p3)
        )
        if lower_violation > largest:
            largest = lower_violation
            reason = f"lower window at arc {arc}"
        if float(data.total[arc]) < d2 and p1 + p2 > 1:
            sharing_violation = float(p1 + p2 - 1)
            if sharing_violation > largest:
                largest = sharing_violation
                reason = f"P1/P2 sharing below d2 at arc {arc}"
        if float(data.total[arc]) < d3 and p1 + p3 > 1:
            sharing_violation = float(p1 + p3 - 1)
            if sharing_violation > largest:
                largest = sharing_violation
                reason = f"P1/P3 sharing below d3 at arc {arc}"
        if float(data.total[arc]) < d3 and p2 + p3 > 1:
            sharing_violation = float(p2 + p3 - 1)
            if sharing_violation > largest:
                largest = sharing_violation
                reason = f"P2/P3 sharing below d3 at arc {arc}"
    return largest, reason


def path_tuple_to_vector(inst: Instance, path: tuple[int, ...]) -> tuple[int, ...]:
    path_set = set(path)
    return tuple(int(arc in path_set) for arc in range(len(inst.arcs)))


def exact_exhaustive_decision(
    inst: Instance,
    data: Q2Data,
    max_routings: int = 2_000_000,
    restrict_terminal_three_support: bool = False,
) -> tuple[bool | None, tuple[tuple[int, ...], ...] | None, int]:
    """Enumerate all path triples when the routing product is manageable."""
    path_lists = inst.paths()
    count = 1
    for paths in path_lists:
        count *= len(paths)
    if count > max_routings:
        return None, None, count

    vectors = [
        [path_tuple_to_vector(inst, path) for path in paths]
        for paths in path_lists
    ]
    for routing in itertools.product(*vectors):
        witness = tuple(routing)
        if (
            restrict_terminal_three_support
            and any(
                witness[2][arc] == 1 and data.commodity[2][arc] == 0
                for arc in range(len(inst.arcs))
            )
        ):
            continue
        ok, _ = exact_witness_check(inst, data, witness)
        if ok:
            return True, witness, count
    return False, None, count


def solve_q2_milp(
    inst: Instance,
    data: Q2Data,
    time_limit: float = 20.0,
    forbid_terminal_three: bool = False,
    restrict_terminal_three_support: bool = False,
    validation_tolerance: float = 0.0,
) -> tuple[str, tuple[tuple[int, ...], ...] | None]:
    """Decide the exact finite Q2 path system with HiGHS."""
    arc_count = len(inst.arcs)
    variable_count = 3 * arc_count
    rows: list[tuple[dict[int, float], float, float]] = []

    def add(coefficients: dict[int, float], lower: float, upper: float) -> None:
        rows.append((coefficients, lower, upper))

    for commodity, terminal in enumerate(inst.terminals):
        offset = commodity * arc_count
        for vertex in inst.nodes:
            coefficients: dict[int, float] = {}
            for arc, (tail, head) in enumerate(inst.arcs):
                if tail == vertex:
                    coefficients[offset + arc] = (
                        coefficients.get(offset + arc, 0.0) + 1.0
                    )
                if head == vertex:
                    coefficients[offset + arc] = (
                        coefficients.get(offset + arc, 0.0) - 1.0
                    )
            wanted = (
                1.0
                if vertex == inst.source
                else -1.0
                if vertex == terminal
                else 0.0
            )
            add(coefficients, wanted, wanted)

    c = data.chain[2]
    d2, d3 = inst.demands[1], inst.demands[2]
    for arc in range(arc_count):
        columns = {
            arc: float(c),
            arc_count + arc: float(c),
            2 * arc_count + arc: float(c),
        }
        add(
            columns,
            float(data.xp[arc] + data.ell[arc] - c),
            np.inf,
        )
        if data.total[arc] < d2:
            add({arc: 1.0, arc_count + arc: 1.0}, -np.inf, 1.0)
        if data.total[arc] < d3:
            add({arc: 1.0, 2 * arc_count + arc: 1.0}, -np.inf, 1.0)
            add(
                {arc_count + arc: 1.0, 2 * arc_count + arc: 1.0},
                -np.inf,
                1.0,
            )

    if forbid_terminal_three:
        for arc, (_, head) in enumerate(inst.arcs):
            if head == inst.terminals[2]:
                add({2 * arc_count + arc: 1.0}, 0.0, 0.0)
    if restrict_terminal_three_support:
        for arc in range(arc_count):
            if data.commodity[2][arc] == 0:
                add({2 * arc_count + arc: 1.0}, 0.0, 0.0)

    row_indices: list[int] = []
    column_indices: list[int] = []
    values: list[float] = []
    row_lower: list[float] = []
    row_upper: list[float] = []
    for row, (coefficients, lower, upper) in enumerate(rows):
        for column, value in coefficients.items():
            row_indices.append(row)
            column_indices.append(column)
            values.append(value)
        row_lower.append(lower)
        row_upper.append(upper)

    matrix = sparse.csr_matrix(
        (values, (row_indices, column_indices)),
        shape=(len(rows), variable_count),
    )
    status, solution, _bound = _solve_milp_highspy(
        np.zeros(variable_count),
        matrix,
        np.asarray(row_lower),
        np.asarray(row_upper),
        np.zeros(variable_count),
        np.ones(variable_count),
        np.ones(variable_count, dtype=int),
        time_limit,
    )
    if status == "infeasible":
        return "infeasible", None
    if status not in {"optimal", "target", "feasible"} or solution is None:
        return status, None

    witness = tuple(
        tuple(
            int(round(solution[commodity * arc_count + arc]))
            for arc in range(arc_count)
        )
        for commodity in range(3)
    )
    ok, reason = exact_witness_check(inst, data, witness)
    if not ok:
        violation = np.inf
        if validation_tolerance > 0:
            violation, numerical_reason = numerical_witness_violation(
                inst, data, witness
            )
            if violation <= validation_tolerance:
                return "feasible", witness
            reason = numerical_reason or reason
        return (
            f"numerical-witness-failed:{reason}:violation={violation:.9g}",
            None,
        )
    return "feasible", witness


def exact_flow_from_weights(
    inst: Instance,
    path_weights: list[list[F]],
) -> tuple[list[F], list[F], list[F]]:
    total, x1, x2 = flow_from_pw(inst, path_weights)
    x3 = [
        total[arc] - x1[arc] - x2[arc]
        for arc in range(len(inst.arcs))
    ]
    return x1, x2, x3


def decide_instance(
    inst: Instance,
    commodity: tuple[list[F], list[F], list[F]],
    exact_limit: int,
    restrict_terminal_three_support: bool = False,
) -> dict:
    data = q2_data(inst, commodity)
    for index, values in enumerate(data.commodity):
        if not exact_commodity_flow(inst, values, index):
            raise AssertionError(f"invalid commodity flow {index}")

    status, witness = solve_q2_milp(
        inst,
        data,
        restrict_terminal_three_support=restrict_terminal_three_support,
    )
    result = {
        "name": inst.name,
        "vertices": len(inst.nodes),
        "arcs": len(inst.arcs),
        "status": status,
        "max_lower": max(data.lower, default=0),
    }
    if status == "feasible":
        result["exact_witness"] = True
        return result

    if status == "infeasible":
        exact, exact_witness, routing_count = exact_exhaustive_decision(
            inst,
            data,
            exact_limit,
            restrict_terminal_three_support,
        )
        result["routing_count"] = routing_count
        result["exact_decision"] = exact
        if exact is True:
            result["status"] = "milp-false-negative"
            result["exact_witness"] = exact_witness is not None
        elif exact is False:
            result["status"] = (
                "exact-support-obstruction"
                if restrict_terminal_three_support
                else "exact-counterexample"
            )
            result["instance_json"] = inst.to_json()
            result["commodity"] = [
                [str(value) for value in row] for row in data.commodity
            ]
        return result

    return result


def known_hard_instances() -> list[
    tuple[Instance, tuple[list[F], list[F], list[F]]]
]:
    """Load the mandatory ferry and deficit-three positive controls."""
    import deficit_cluster_exact as deficit
    import nu3

    ferry, x1, x2, x3 = nu3.build()
    certificate = REPO_ROOT / (
        "research/K3/Q2/certificates/nu3-deficit3-flow.jsonl"
    )
    record = json.loads(certificate.read_text().strip())
    crossing = [
        tuple(F(value) for value in row)
        for row in record["crossing_flow"]
    ]
    deficit_three, flows, _crossing_arcs, _target = deficit.build_two_track(
        record, crossing
    )
    return [
        (ferry, (x1, x2, x3)),
        (deficit_three, tuple(list(row) for row in flows)),
    ]


def support_and_box_obstruction() -> tuple[
    Instance,
    tuple[list[F], list[F], list[F]],
]:
    """Exact obstruction to two tempting strengthenings of Q2.

    Q2 itself is feasible on this instance.  What fails is:

    * requiring the designated terminal-three path to stay in the
      positive support of the original third commodity; and
    * requiring the absorbed carrier to have the extra global upper
      bound ``carrier[a] <= ceil(x'[a] / c)``.

    The unrestricted witness must splice through arc 10, where the
    original third flow is zero and ``x'/c = 2``, with multiplicity
    three.  This is therefore a positive control against silently
    replacing graph reachability by third-commodity support reachability
    or against assuming the experimental BOX-G strengthening.
    """
    subsets = [
        {0, 1, 2},
        {0, 1},
        {0, 2},
        {0, 1},
        {0, 2},
        {0, 1, 2},
    ]
    inst = gen.design_gadget(
        subsets,
        (F(13), F(11), F(7)),
        name="q2-support-and-box-obstruction",
    )
    weights = [
        list(map(F, ("0", "13", "0", "0", "0", "0", "0", "0", "0"))),
        list(map(F, ("0", "0", "15/2", "7/2", "0", "0", "0", "0", "0"))),
        list(map(F, ("0", "19/6", "0", "0", "11/3", "0", "1/6", "0", "0"))),
    ]
    return inst, exact_flow_from_weights(inst, weights)


def all_marginals_must_move_control() -> tuple[
    Instance,
    tuple[list[F], list[F], list[F]],
]:
    """Exact positive control against frozen-marginal constructions.

    Each normalized commodity sends ``9/10`` through arc ``0 -> 1`` and
    ``1/10`` through ``0 -> 2``.  The literal lower window is three on
    ``0 -> 1`` and zero elsewhere, so every feasible labelled triple must
    move all three unit marginals to ``0 -> 1``.  Q2 itself is feasible.
    """
    inst = Instance(
        nodes=list(range(6)),
        arcs=[
            (0, 1),
            (0, 2),
            (1, 3),
            (2, 3),
            (1, 4),
            (2, 4),
            (1, 5),
            (2, 5),
        ],
        source=0,
        terminals=[3, 4, 5],
        demands=[9, 8, 5],
        name="q2-all-marginals-must-move-control",
    )
    commodity = (
        [
            F(81, 10), F(9, 10),
            F(81, 10), F(9, 10),
            F(0), F(0), F(0), F(0),
        ],
        [
            F(36, 5), F(4, 5),
            F(0), F(0), F(36, 5), F(4, 5),
            F(0), F(0),
        ],
        [
            F(9, 2), F(1, 2),
            F(0), F(0), F(0), F(0),
            F(9, 2), F(1, 2),
        ],
    )
    return inst, commodity


def verify_all_marginals_must_move_control() -> None:
    """Reconstruct and exhaustively verify the frozen-marginal control."""
    inst, commodity = all_marginals_must_move_control()
    data = q2_data(inst, commodity)
    if not all(
        exact_commodity_flow(inst, values, commodity_id)
        for commodity_id, values in enumerate(data.commodity)
    ):
        raise AssertionError("all-marginals control has an invalid flow")
    expected_lower = (3, 0, 0, 0, 0, 0, 0, 0)
    if not (
        data.total[0] == F(99, 5)
        and data.xp[0] == F(27, 2)
        and data.ell[0] == F(23, 10)
        and data.lower == expected_lower
    ):
        raise AssertionError(
            "all-marginals control did not reconstruct its exact window"
        )

    path_vectors = [
        [path_tuple_to_vector(inst, path) for path in paths]
        for paths in inst.paths()
    ]
    routing_count = 1
    for paths in path_vectors:
        routing_count *= len(paths)
    feasible = []
    for routing in itertools.product(*path_vectors):
        witness = tuple(routing)
        ok, _reason = exact_witness_check(inst, data, witness)
        if ok:
            feasible.append(witness)
    if not (
        routing_count == 8
        and len(feasible) == 1
        and all(feasible[0][commodity_id][0] == 1 for commodity_id in range(3))
        and all(
            data.commodity[commodity_id][0] / inst.demands[commodity_id]
            == F(9, 10)
            for commodity_id in range(3)
        )
    ):
        raise AssertionError(
            "all-marginals control does not force all three labels to move"
        )


def ceil_fraction(value: F) -> int:
    """Exact ceiling of a rational number."""
    return -((-value.numerator) // value.denominator)


def exact_box_g_decision(
    inst: Instance,
    data: Q2Data,
    max_routings: int = 2_000_000,
) -> tuple[bool | None, tuple[tuple[int, ...], ...] | None, int]:
    """Decide the experimental BOX-G carrier strengthening exactly.

    This ignores path labels after summing them: it asks only for an
    absorbed integral carrier satisfying

        lower[a] <= carrier[a] <= ceil(x'[a] / c).

    The helper is a falsification gate for that stronger auxiliary
    statement, not part of Q2 itself.
    """
    path_lists = inst.paths()
    count = 1
    for paths in path_lists:
        count *= len(paths)
    if count > max_routings:
        return None, None, count

    vectors = [
        [path_tuple_to_vector(inst, path) for path in paths]
        for paths in path_lists
    ]
    c = data.chain[2]
    for routing in itertools.product(*vectors):
        witness = tuple(routing)
        if all(
            data.lower[arc]
            <= sum(witness[i][arc] for i in range(3))
            <= ceil_fraction(data.xp[arc] / c)
            for arc in range(len(inst.arcs))
        ):
            return True, witness, count
    return False, None, count


def random_instances(
    rng: random.Random,
    count: int,
) -> list[Instance]:
    """Generate small dense, layered, and switch-network DAGs."""
    instances: list[Instance] = []
    attempt = 0
    while len(instances) < count:
        demands = tuple(F(value) for value in rng.choice(DEMANDS))
        family = attempt % 4
        attempt += 1
        if family == 0:
            inst = gen.random_dag_instance(
                rng,
                rng.randint(6, 11),
                rng.uniform(0.35, 0.8),
                3,
                demands=demands,
                name=f"q2-random-{len(instances)}",
            )
        elif family == 1:
            inst = gen.layered_instance(
                [rng.randint(2, 3), rng.randint(2, 4), rng.randint(2, 3)],
                demands,
                name=f"q2-layered-{len(instances)}",
            )
        elif family == 2:
            inst = gen.k33_instance(
                demands,
                name=f"q2-k33-{len(instances)}",
                extra_source_arcs=bool(rng.randrange(2)),
            )
        else:
            inst = gen.double_chain(
                rng.randint(3, 5),
                demands,
                rows=rng.choice((2, 3)),
                name=f"q2-switch-{len(instances)}",
            )
        if inst is None or len(set(inst.terminals)) < 3:
            continue
        try:
            inst.paths(max_paths_per_commodity=300)
        except RuntimeError:
            continue
        instances.append(inst)
    return instances


def run_campaign(
    seed: int,
    instance_count: int,
    flows_per_instance: int,
    exact_limit: int,
    restrict_terminal_three_support: bool = False,
) -> list[dict]:
    rng = random.Random(seed)
    results: list[dict] = []

    for inst, commodity in known_hard_instances():
        results.append(decide_instance(
            inst,
            commodity,
            exact_limit,
            restrict_terminal_three_support,
        ))

    for inst in random_instances(rng, instance_count):
        for _trial in range(flows_per_instance):
            _weights, total, x1, x2 = exact_flow(inst, rng)
            x3 = [
                total[arc] - x1[arc] - x2[arc]
                for arc in range(len(inst.arcs))
            ]
            results.append(
                decide_instance(
                    inst,
                    (x1, x2, x3),
                    exact_limit,
                    restrict_terminal_three_support,
                )
            )
    return results


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=20260725)
    parser.add_argument("--instances", type=int, default=80)
    parser.add_argument("--flows", type=int, default=4)
    parser.add_argument("--exact-limit", type=int, default=2_000_000)
    parser.add_argument(
        "--restrict-terminal-three-support",
        action="store_true",
    )
    args = parser.parse_args()

    hard = known_hard_instances()[0]
    hard_data = q2_data(hard[0], hard[1])
    control_status, _ = solve_q2_milp(
        hard[0], hard_data, forbid_terminal_three=True
    )
    if control_status != "infeasible":
        raise AssertionError(
            f"positive control failed: expected infeasible, got {control_status}"
        )

    verify_all_marginals_must_move_control()

    obstruction_inst, obstruction_commodity = support_and_box_obstruction()
    obstruction_data = q2_data(obstruction_inst, obstruction_commodity)
    unrestricted, unrestricted_witness, obstruction_count = (
        exact_exhaustive_decision(
            obstruction_inst,
            obstruction_data,
            max_routings=10_000,
        )
    )
    support_restricted, _, support_count = exact_exhaustive_decision(
        obstruction_inst,
        obstruction_data,
        max_routings=10_000,
        restrict_terminal_three_support=True,
    )
    box_g, _, box_count = exact_box_g_decision(
        obstruction_inst,
        obstruction_data,
        max_routings=10_000,
    )
    if not (
        unrestricted is True
        and unrestricted_witness is not None
        and support_restricted is False
        and box_g is False
        and obstruction_count == support_count == box_count == 729
    ):
        raise AssertionError(
            "support/BOX-G obstruction control did not reproduce exactly"
        )

    results = run_campaign(
        args.seed,
        args.instances,
        args.flows,
        args.exact_limit,
        args.restrict_terminal_three_support,
    )
    counts: dict[str, int] = {}
    for result in results:
        counts[result["status"]] = counts.get(result["status"], 0) + 1
        if result["status"] != "feasible":
            print(json.dumps(result, sort_keys=True))

    print(
        "Q2-09 falsifier: "
        f"{len(results)} exact-flow instances; statuses={counts}; "
        "positive control=infeasible; "
        "all-marginals-move control=verified; "
        "support restriction=false; BOX-G=false; Q2 control=feasible"
    )
    print("computational evidence only; zero failures would not prove Q2-09")
    if counts.get("exact-counterexample", 0):
        raise SystemExit(1)
    if any(
        status not in {"feasible"}
        for status in counts
    ):
        raise SystemExit(2)


if __name__ == "__main__":
    main()
