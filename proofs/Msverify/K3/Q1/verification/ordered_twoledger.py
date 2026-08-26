"""Placement-complete exact two-ledger model and Q1 certificate gate.

This module extends ``dual_verify.rows_exact`` in two ways:

* both source placements and all eight terminal placements are retained;
* the grouped conservation equalities are explicit.

It also implements the enhanced run-window certificates from
``Q1-COVERAGE.md`` in four boundary modes:

``prefix``
    From the beginning of the word through a positive entry.
``internal``
    From immediately after an exit through a positive entry.
``suffix``
    From immediately after an exit through the end of the word, closed
    with grouped conservation.
``global``
    The whole word, closed with grouped conservation.

All arithmetic used for a reported certificate is ``Fraction`` arithmetic.
Finite enumeration is a falsifier and regression gate, not a proof of the
all-length theorem.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction as F

from coverage_blocks import entry_runs, run_reward
from dichotomy_gate import LETTERS
from dual_scan import wname


def _add(weights, label, value):
    weights[label] = weights.get(label, F(0)) + value


def placement_data(c, r1, r2, sin, tin):
    """Return normalized boundary costs and grouped conservation RHSs."""
    d1, d2 = c + r1, c + r2
    i1, i2, i3 = (int(x) for x in tin)
    h12 = d1 * (i1 - int(sin)) + d2 * (i2 - int(sin))
    h3 = c * (i3 - int(sin))
    h_in = d1 * i1 + d2 * i2 + c * i3
    return {
        "D12": d1 + d2,
        "H12": h12,
        "H3": h3,
        "H": h12 + h3,
        "h_in": h_in,
    }


def rows_exact_general(word, c, r1, r2, sin, tin):
    """Build the placement-complete grouped two-ledger relaxation.

    Inequalities are returned as ``(label, coefficients, rhs)`` rows in
    ``A x <= b`` form.  Equalities are returned in the same format.
    """
    d1, d2 = c + r1, c + r2
    pdata = placement_data(c, r1, r2, sin, tin)
    D12 = pdata["D12"]
    rows = []
    K = len(word)

    for j, slot in enumerate(word):
        i12, i3 = 2 * j, 2 * j + 1
        rows.append((f"B12@{j}", {i12: F(1)}, D12))
        rows.append((f"B3@{j}", {i3: F(1)}, c))
        if slot[0] == "I":
            target, branch = slot[1], slot[2]
            if target == 0:
                continue
            if branch == "A":
                rows.append(
                    (
                        f"EA@{j}",
                        {i12: F(-1), i3: F(-1)},
                        -(target * c + r1),
                    )
                )
            else:
                rows.append(
                    (
                        f"EB2@{j}",
                        {i12: -c / d2, i3: F(-1)},
                        -(target * c),
                    )
                )
                rows.append(
                    (
                        f"EB1@{j}",
                        {i12: -c / d1, i3: F(-1)},
                        -(target * c) + c - c * d2 / d1,
                    )
                )
        else:
            bound = c if slot[1] == "thin" else 2 * c + r2
            rows.append(
                (f"XC@{j}", {i12: F(1), i3: F(1)}, bound)
            )

    for gi, supply, gname in ((0, D12, "12"), (1, c, "3")):
        pin_rhs = F(0) if sin else supply
        pout_rhs = supply if sin else F(0)
        for j in range(K):
            if word[j][0] == "I":
                coeffs = {}
                for jj in range(j + 1):
                    if word[jj][0] == "I":
                        col = 2 * jj + gi
                        coeffs[col] = coeffs.get(col, F(0)) + 1
                for jj in range(j):
                    if word[jj][0] == "O":
                        col = 2 * jj + gi
                        coeffs[col] = coeffs.get(col, F(0)) - 1
                rows.append((f"P{gname}i@{j}", coeffs, pin_rhs))
            else:
                coeffs = {}
                for jj in range(j + 1):
                    if word[jj][0] == "O":
                        col = 2 * jj + gi
                        coeffs[col] = coeffs.get(col, F(0)) + 1
                for jj in range(j):
                    if word[jj][0] == "I":
                        col = 2 * jj + gi
                        coeffs[col] = coeffs.get(col, F(0)) - 1
                rows.append((f"P{gname}o@{j}", coeffs, pout_rhs))

    equalities = []
    for gi, rhs, gname in (
        (0, pdata["H12"], "12"),
        (1, pdata["H3"], "3"),
    ):
        coeffs = {}
        for j, slot in enumerate(word):
            col = 2 * j + gi
            coeffs[col] = F(1) if slot[0] == "I" else F(-1)
        equalities.append((f"C{gname}", coeffs, rhs))
    return rows, equalities


def check_farkas_general(
    word, inequalities, equalities, c, r1, r2, sin, tin
):
    """Check an exact Farkas certificate with free equality weights."""
    rows, eqrows = rows_exact_general(word, c, r1, r2, sin, tin)
    by_ineq = {label: (coeffs, rhs) for label, coeffs, rhs in rows}
    by_eq = {label: (coeffs, rhs) for label, coeffs, rhs in eqrows}
    columns = {}
    total = F(0)

    for label, weight in inequalities.items():
        if weight < 0 or label not in by_ineq:
            return False, total, {label: weight}
        coeffs, rhs = by_ineq[label]
        for col, value in coeffs.items():
            columns[col] = columns.get(col, F(0)) + weight * value
        total += weight * rhs
    for label, weight in equalities.items():
        if label not in by_eq:
            return False, total, {label: weight}
        coeffs, rhs = by_eq[label]
        for col, value in coeffs.items():
            columns[col] = columns.get(col, F(0)) + weight * value
        total += weight * rhs

    bad = {col: value for col, value in columns.items() if value < 0}
    return (not bad and total < 0), total, bad


def positive_runs(word):
    """Return ``(run_start, last_positive)`` for every positive run."""
    result = []
    for start, end in entry_runs(word):
        positives = [
            j
            for j in range(start, end + 1)
            if word[j][0] == "I" and word[j][1] > 0
        ]
        if positives:
            result.append((start, max(positives)))
    return result


def run_score(word, start, end, c, r1, r2):
    """The adjusted score q_R of one (possibly clipped) entry-run."""
    alpha, beta = r1 / c, r2 / c
    target = F(0)
    anchors = 0
    b2 = 0
    for j in range(start, end + 1):
        slot = word[j]
        if slot[0] != "I" or slot[1] == 0:
            continue
        target += slot[1]
        anchors += int(slot[2] == "A")
        b2 += int(slot[2] == "B" and slot[1] == 2)
    reward, _ = run_reward(word, start, end, c, r2)
    return (
        target
        + alpha * anchors
        + beta * b2
        + beta * max(F(0), reward - 1)
    )


def segment_score(word, start, end, c, r1, r2):
    """Adjusted score of an aligned segment, before its boundary cost."""
    beta = r2 / c
    score = F(0)
    for run_start, run_end in entry_runs(word):
        if run_start < start or run_start > end:
            continue
        score += run_score(
            word, run_start, min(run_end, end), c, r1, r2
        )
    for slot in word[start : end + 1]:
        if slot[0] == "O":
            score -= 1 if slot[1] == "thin" else 2 + beta
    return score


def boundary_cost(kind, c, r1, r2, sin, tin):
    """Return the normalized fixed cost of one boundary mode."""
    alpha, beta = r1 / c, r2 / c
    C = 3 + alpha + beta
    i1, i2, i3 = (int(x) for x in tin)
    h = i1 * (1 + alpha) + i2 * (1 + beta) + i3
    if kind == "prefix":
        return F(0) if sin else C
    if kind == "internal":
        return C
    if kind == "suffix":
        return h
    if kind == "global":
        return h - (C if sin else 0)
    raise ValueError(kind)


def enhanced_frame_weights(
    word, c, r1, r2, sin, tin, kind, start, end
):
    """Construct the exact enhanced certificate for one aligned frame."""
    d2 = c + r2
    inequalities = {}
    equalities = {}
    upgraded = set()

    # Profitable group-3 blocks.  The extra B3 row in the one exceptional
    # boundary case deliberately charges the same c*rho2 interface cost
    # used by the uniform run score.
    for run_start, run_end in entry_runs(word):
        if run_start < start or run_start > end:
            continue
        clipped_end = min(run_end, end)
        reward, last_reward = run_reward(
            word, run_start, clipped_end, c, r2
        )
        if last_reward is None or reward <= 1:
            continue
        for j in range(run_start, last_reward + 1):
            slot = word[j]
            if slot[0] != "I" or slot[1] == 0:
                continue
            if slot[2] == "B":
                inequalities[f"EB2@{j}"] = d2
                upgraded.add(j)
            elif slot[1] == 3:
                inequalities[f"EA@{j}"] = d2
                inequalities[f"B12@{j}"] = r2
                upgraded.add(j)
        _add(inequalities, f"P3i@{last_reward}", r2)
        if run_start > 0:
            _add(inequalities, f"P3o@{run_start - 1}", r2)
        elif sin:
            # P3i has zero RHS when s is inside.  This harmless positive
            # box row restores the uniform beta interface charge.
            _add(inequalities, f"B3@{last_reward}", r2)

    for j in range(start, end + 1):
        slot = word[j]
        if slot[0] == "O":
            inequalities[f"XC@{j}"] = c
            continue
        if slot[1] == 0 or j in upgraded:
            continue
        if slot[2] == "A":
            inequalities[f"EA@{j}"] = c
        elif slot[1] == 2:
            inequalities[f"EB2@{j}"] = d2
            inequalities[f"B3@{j}"] = r2
        else:
            inequalities[f"EB2@{j}"] = c

    if kind == "prefix":
        _add(inequalities, f"P12i@{end}", c)
        _add(inequalities, f"P3i@{end}", c)
    elif kind == "internal":
        if start <= 0 or word[start - 1][0] != "O":
            raise ValueError("internal frame must immediately follow an exit")
        _add(inequalities, f"P12o@{start - 1}", c)
        _add(inequalities, f"P3o@{start - 1}", c)
        _add(inequalities, f"P12i@{end}", c)
        _add(inequalities, f"P3i@{end}", c)
    elif kind == "suffix":
        if start <= 0 or word[start - 1][0] != "O":
            raise ValueError("suffix frame must immediately follow an exit")
        _add(inequalities, f"P12o@{start - 1}", c)
        _add(inequalities, f"P3o@{start - 1}", c)
        equalities["C12"] = c
        equalities["C3"] = c
    elif kind == "global":
        equalities["C12"] = c
        equalities["C3"] = c
    else:
        raise ValueError(kind)
    return inequalities, equalities


def candidate_frames(word, c, r1, r2, sin, tin):
    """Yield ``(surplus, kind, start, end)`` for every theorem frame."""
    K = len(word)
    runs = positive_runs(word)
    for _, end in runs:
        value = segment_score(word, 0, end, c, r1, r2)
        yield (
            value - boundary_cost("prefix", c, r1, r2, sin, tin),
            "prefix",
            0,
            end,
        )

    for left, (start, _) in enumerate(runs):
        if start <= 0:
            continue
        for _, end in runs[left:]:
            value = segment_score(word, start, end, c, r1, r2)
            yield (
                value
                - boundary_cost("internal", c, r1, r2, sin, tin),
                "internal",
                start,
                end,
            )
        value = segment_score(word, start, K - 1, c, r1, r2)
        yield (
            value - boundary_cost("suffix", c, r1, r2, sin, tin),
            "suffix",
            start,
            K - 1,
        )

    value = segment_score(word, 0, K - 1, c, r1, r2)
    yield (
        value - boundary_cost("global", c, r1, r2, sin, tin),
        "global",
        0,
        K - 1,
    )


def best_frame(word, c, r1, r2, sin, tin):
    return max(
        candidate_frames(word, c, r1, r2, sin, tin),
        key=lambda item: item[0],
    )


def raw_balance(word):
    target = sum(
        slot[1] for slot in word if slot[0] == "I" and slot[1] > 0
    )
    units = sum(
        1 if slot[1] == "thin" else 2
        for slot in word
        if slot[0] == "O"
    )
    return target - units


def violation_threshold(sin, tin):
    return 1 - 3 * int(sin) + sum(int(x) for x in tin)


def main():
    max_len = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    formula_only = len(sys.argv) > 2 and sys.argv[2] == "formula"
    shard_index = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    shard_count = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    if shard_count <= 0 or not 0 <= shard_index < shard_count:
        raise ValueError("require 0 <= shard_index < shard_count")
    params = [
        (F(12), F(11), F(11)),
        (F(12), F(10), F(8)),
        (F(12), F(11), F(6)),
        (F(9), F(5), F(2)),
    ]
    placements = [
        (bool(sin), tuple(bool(mask & (1 << j)) for j in range(3)))
        for sin in (0, 1)
        for mask in range(8)
    ]
    checked = 0
    uncovered = []
    formula_failures = []
    column_failures = []

    for length in range(1, max_len + 1):
        for raw_index, raw in enumerate(
            itertools.product(LETTERS, repeat=length)
        ):
            if raw_index % shard_count != shard_index:
                continue
            word = list(raw)
            balance = raw_balance(word)
            for sin, tin in placements:
                if balance < violation_threshold(sin, tin):
                    continue
                for c, r1, r2 in params:
                    checked += 1
                    surplus, kind, start, end = best_frame(
                        word, c, r1, r2, sin, tin
                    )
                    if surplus <= 0:
                        if len(uncovered) < 30:
                            uncovered.append(
                                (
                                    wname(word),
                                    (sin, tin),
                                    (c, r1, r2),
                                    balance,
                                    (surplus, kind, start, end),
                                )
                            )
                        continue
                    if formula_only:
                        continue
                    inequalities, equalities = enhanced_frame_weights(
                        word,
                        c,
                        r1,
                        r2,
                        sin,
                        tin,
                        kind,
                        start,
                        end,
                    )
                    ok, total, bad = check_farkas_general(
                        word,
                        inequalities,
                        equalities,
                        c,
                        r1,
                        r2,
                        sin,
                        tin,
                    )
                    predicted = -(c * c) * surplus
                    if total != predicted and len(formula_failures) < 30:
                        formula_failures.append(
                            (
                                wname(word),
                                (sin, tin),
                                (c, r1, r2),
                                (kind, start, end),
                                total,
                                predicted,
                            )
                        )
                    if not ok and len(column_failures) < 30:
                        column_failures.append(
                            (
                                wname(word),
                                (sin, tin),
                                (c, r1, r2),
                                (kind, start, end),
                                total,
                                bad,
                            )
                        )

    print(
        f"checked {checked} violating word/placement/parameter cases "
        f"through length {max_len} "
        f"({'coverage formula only' if formula_only else 'exact columns'}); "
        f"word shard {shard_index}/{shard_count}"
    )
    if formula_only:
        print(
            f"uncovered={len(uncovered)}; "
            "exact Farkas formula/column checks not evaluated"
        )
    else:
        print(
            f"uncovered={len(uncovered)}; "
            f"formula failures={len(formula_failures)}; "
            f"column failures={len(column_failures)}"
        )
    for item in uncovered[:10]:
        print("UNCOVERED:", item)
    for item in formula_failures[:10]:
        print("FORMULA:", item)
    for item in column_failures[:10]:
        print("COLUMN:", item)
    assert not uncovered
    if not formula_only:
        assert not formula_failures
        assert not column_failures


if __name__ == "__main__":
    main()
