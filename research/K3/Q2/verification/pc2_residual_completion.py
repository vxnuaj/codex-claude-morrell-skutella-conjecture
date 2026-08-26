"""Exact obstructions to residual-first Q2-09 selection.

Q2-09a supplies an integral two-unit residual ``nu`` with lower
``(L - 1)^+`` and cap one on every thin or mid arc.  A tempting shortcut
is to choose any such residual and then add a terminal-three path.

This script checks, entirely in integer/Fraction arithmetic, two
residual-first shortcuts:

* on the existing exact deficit-three positive control, eight of twenty
  shifted residual path pairs have no completing terminal-three path;
* on a five-vertex exact rational flow, the two shifted residuals tie
  for minimum forced-arc cardinality, but only one completes.

Unrestricted Q2 is feasible on both instances.  The results refute only
universal completion of an arbitrary residual and the claim that every
cardinality-minimizing residual completes.  They are not Q2
counterexamples.
"""

from __future__ import annotations

import itertools
from fractions import Fraction as F

import pc2_falsifier as q2


BAD_P1_ARCS = frozenset((0, 4, 6, 9, 13, 16, 20, 23, 24))
BAD_P2_ARCS = frozenset((0, 3, 8, 9, 13, 15, 18, 23, 25))


def arc_vector(arc_count: int, used: frozenset[int]) -> tuple[int, ...]:
    """Return the literal zero-one incidence vector of ``used``."""
    return tuple(int(arc in used) for arc in range(arc_count))


def shifted_residual_valid(
    inst,
    data: q2.Q2Data,
    p1: tuple[int, ...],
    p2: tuple[int, ...],
) -> bool:
    """Check exactly the Q2-09a shifted lower and thin/mid cap."""
    nu = tuple(
        p1[arc] + p2[arc] for arc in range(len(inst.arcs))
    )
    return all(
        nu[arc] >= max(data.lower[arc] - 1, 0)
        and (
            data.total[arc] >= inst.demands[1]
            or nu[arc] <= 1
        )
        for arc in range(len(inst.arcs))
    )


def completion_data(
    inst,
    data: q2.Q2Data,
    p1: tuple[int, ...],
    p2: tuple[int, ...],
    terminal_three_paths: list[tuple[int, ...]] | None = None,
) -> tuple[frozenset[int], frozenset[int], list[tuple[int, ...]]]:
    """Return forced arcs, blocked thin arcs, and exact completions."""
    nu = tuple(
        p1[arc] + p2[arc] for arc in range(len(inst.arcs))
    )
    forced = frozenset(
        arc
        for arc in range(len(inst.arcs))
        if nu[arc] < data.lower[arc]
    )
    blocked = frozenset(
        arc
        for arc in range(len(inst.arcs))
        if data.total[arc] < inst.demands[2] and nu[arc] == 1
    )
    if terminal_three_paths is None:
        terminal_three_paths = [
            q2.path_tuple_to_vector(inst, path)
            for path in inst.paths()[2]
        ]
    completions = [
        p3
        for p3 in terminal_three_paths
        if all(p3[arc] == 1 for arc in forced)
        and all(p3[arc] == 0 for arc in blocked)
    ]
    return forced, blocked, completions


def residual_census(inst, data: q2.Q2Data, pair_limit: int | None = None):
    """Enumerate every shifted residual path pair when within the limit."""
    path_lists = inst.paths()
    pair_count = len(path_lists[0]) * len(path_lists[1])
    if pair_limit is not None and pair_count > pair_limit:
        return None, pair_count
    blue_vectors = [
        [q2.path_tuple_to_vector(inst, path) for path in path_lists[i]]
        for i in range(2)
    ]
    red_vectors = [
        q2.path_tuple_to_vector(inst, path)
        for path in path_lists[2]
    ]
    shifted = []
    for p1, p2 in itertools.product(*blue_vectors):
        if not shifted_residual_valid(inst, data, p1, p2):
            continue
        forced, blocked, completions = completion_data(
            inst, data, p1, p2, red_vectors
        )
        shifted.append((p1, p2, forced, blocked, bool(completions)))
    return shifted, pair_count


def minimum_deficiency_tie_obstruction():
    """Build an exact five-vertex obstruction to arbitrary tie-breaking."""
    inst = q2.Instance(
        nodes=[0, 1, 2, 3, 4],
        arcs=[
            (0, 1),
            (0, 2),
            (1, 3),
            (1, 4),
            (2, 3),
        ],
        source=0,
        terminals=[2, 3, 4],
        demands=[5, 4, 3],
        name="q2-minimum-deficiency-tie-obstruction",
    )
    commodity = (
        [F(0), F(5), F(0), F(0), F(0)],
        [F(1, 2), F(7, 2), F(1, 2), F(0), F(7, 2)],
        [F(3), F(0), F(0), F(3), F(0)],
    )
    return inst, commodity


def verify_minimum_deficiency_tie() -> None:
    """Check that equal-cardinality residuals need not both complete."""
    inst, commodity = minimum_deficiency_tie_obstruction()
    for commodity_id, flow in enumerate(commodity):
        if not q2.exact_commodity_flow(
            inst, tuple(flow), commodity_id
        ):
            raise AssertionError(f"invalid exact commodity {commodity_id}")
    data = q2.q2_data(inst, commodity)
    if data.total != (
        F(7, 2),
        F(17, 2),
        F(1, 2),
        F(3),
        F(7, 2),
    ):
        raise AssertionError("minimum-deficiency total flow changed")
    if data.lower != (1, 2, 0, 0, 0):
        raise AssertionError("minimum-deficiency lower counts changed")

    shifted, pair_count = residual_census(inst, data)
    if shifted is None or pair_count != 2 or len(shifted) != 2:
        raise AssertionError("minimum-deficiency residual census changed")
    if {len(row[2]) for row in shifted} != {1}:
        raise AssertionError("residuals no longer tie at minimum one")
    good = [row for row in shifted if row[4]]
    bad = [row for row in shifted if not row[4]]
    if len(good) != 1 or len(bad) != 1:
        raise AssertionError("minimum-deficiency completion tie changed")
    if good[0][2] != frozenset((0,)) or good[0][3]:
        raise AssertionError("good minimum residual changed")
    if (
        bad[0][2] != frozenset((1,))
        or bad[0][3] != frozenset((2,))
    ):
        raise AssertionError("bad minimum residual changed")

    exact, witness, routing_count = q2.exact_exhaustive_decision(
        inst, data
    )
    if exact is not True or witness is None or routing_count != 2:
        raise AssertionError("minimum-deficiency Q2 control changed")
    ok, reason = q2.exact_witness_check(inst, data, witness)
    if not ok:
        raise AssertionError(f"exact Q2 witness failed: {reason}")

    print(
        "exact minimum-deficiency tie obstruction verified: "
        f"{inst.name}; two residuals force one arc each; "
        "one completable and one noncompletable"
    )
    print(
        "bad minimum residual: forced=[1]; blocked=[2]; "
        "positive control: unrestricted Q2 feasible"
    )


def main() -> None:
    inst, commodity = q2.known_hard_instances()[1]
    if inst.name != "nu3-deficit3-two-track":
        raise AssertionError("deficit-three positive control changed")
    data = q2.q2_data(inst, commodity)

    shifted, _pair_count = residual_census(inst, data)
    if shifted is None:
        raise AssertionError("unlimited census unexpectedly skipped")

    good = [row for row in shifted if row[4]]
    bad = [row for row in shifted if not row[4]]
    if (len(shifted), len(good), len(bad)) != (20, 12, 8):
        raise AssertionError("shifted-residual census changed")

    p1 = arc_vector(len(inst.arcs), BAD_P1_ARCS)
    p2 = arc_vector(len(inst.arcs), BAD_P2_ARCS)
    if not q2.path_vector_is_valid(inst, p1, inst.terminals[0]):
        raise AssertionError("stored P1 is not a source-terminal path")
    if not q2.path_vector_is_valid(inst, p2, inst.terminals[1]):
        raise AssertionError("stored P2 is not a source-terminal path")
    if not shifted_residual_valid(inst, data, p1, p2):
        raise AssertionError("stored pair is not a Q2-09a residual")

    forced, blocked, completions = completion_data(inst, data, p1, p2)
    expected_forced = frozenset((0, 9, 17, 18, 19, 21))
    expected_blocked = frozenset((16, 20))
    if forced != expected_forced or blocked != expected_blocked:
        raise AssertionError("stored forced/blocked arc sets changed")
    if completions:
        raise AssertionError("stored residual unexpectedly completes")

    # Arcs 18 and 19 leave the same vertex toward different heads, so no
    # directed path can contain both.  This independently witnesses the
    # incompatibility already established by exhaustive path checking.
    tail18, head18 = inst.arcs[18]
    tail19, head19 = inst.arcs[19]
    if tail18 != tail19 or head18 == head19:
        raise AssertionError("forced branching obstruction changed")

    exact, witness, routing_count = q2.exact_exhaustive_decision(
        inst, data, max_routings=2_000_000
    )
    if exact is not True or witness is None:
        raise AssertionError("positive control unexpectedly refutes Q2")
    ok, reason = q2.exact_witness_check(inst, data, witness)
    if not ok:
        raise AssertionError(f"positive-control witness failed: {reason}")

    forced_sizes = {}
    for _p1, _p2, row_forced, _blocked, completable in shifted:
        key = (len(row_forced), completable)
        forced_sizes[key] = forced_sizes.get(key, 0) + 1
    if forced_sizes != {(4, True): 12, (6, False): 8}:
        raise AssertionError("forced-arc distribution changed")

    print(
        "exact arbitrary-residual obstruction verified: "
        f"{inst.name}; shifted=20; completable=12; noncompletable=8"
    )
    print(
        "stored bad residual: "
        f"forced={sorted(forced)}; blocked={sorted(blocked)}; "
        "forced arcs 18 and 19 branch at one tail"
    )
    print(
        "positive control: unrestricted Q2 feasible; "
        f"routing product={routing_count}"
    )
    print(
        "scope: refutes only completion of every Q2-09a residual; "
        "Q2 remains open"
    )
    verify_minimum_deficiency_tie()
    print(
        "scope: forced-arc cardinality alone cannot select the residual; "
        "joint residual/path selection and Q2 remain open"
    )


if __name__ == "__main__":
    main()
