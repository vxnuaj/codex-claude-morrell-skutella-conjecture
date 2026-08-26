"""Exact certificate gate for the PC1(d) ordered crossing model.

The ordinary state is the enhanced run-frame construction, with PC1d
exit costs

    thin: 1,        mid/star: 1 + beta.

The second state is a terminal-closing group-3 thread.  It uses an
extra rho2 multiple of group-3 conservation (and an out-prefix row
when it starts after an exit), upgrades all B and A3 entries in its
suffix, and repairs every exit with a B3 box.  The designated star
has B3 RHS zero, which is exactly the saving needed by the proof.

Every reported certificate is checked in Fraction arithmetic against
``pc1d_ordered.rows_exact_pc1d``.  Enumeration is a falsifier, not the
all-length proof.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction as F

from coverage_blocks import entry_runs, run_reward
from dual_scan import wname
from pc1d_ordered import (
    LETTERS,
    check_farkas_pc1d,
    raw_balance,
)


def _add(weights, label, value):
    weights[label] = weights.get(label, F(0)) + value


def positive_runs(word):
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


def run_data(word, start, end, c, r1, r2):
    """Return (target, base score, feature w, ordinary score q)."""
    alpha, beta = r1 / c, r2 / c
    target = 0
    anchors = 0
    b2 = 0
    ferries = 0
    target3 = 0
    for j in range(start, end + 1):
        slot = word[j]
        if slot[0] != "I" or slot[1] == 0:
            continue
        target += slot[1]
        anchors += int(slot[2] == "A")
        b2 += int(slot[2] == "B" and slot[1] == 2)
        ferries += int(slot[2] == "B")
        target3 += int(slot[2] == "A" and slot[1] == 3)
    base = F(target) + alpha * anchors + beta * b2
    feature = F(ferries) + (1 - beta) * target3
    ordinary = base + beta * max(F(0), feature - 1)
    return target, base, feature, ordinary


def exit_cost(slot, beta):
    if slot[0] != "O":
        return F(0)
    return F(1) if slot[1] == "thin" else 1 + beta


def terminal_mass(tin, alpha, beta):
    i1, i2, i3 = (int(x) for x in tin)
    return i1 * (1 + alpha) + i2 * (1 + beta) + i3


def ordinary_score(word, start, end, c, r1, r2):
    score = F(0)
    beta = r2 / c
    for run_start, run_end in entry_runs(word):
        if run_start < start or run_start > end:
            continue
        _, _, _, q = run_data(
            word, run_start, min(run_end, end), c, r1, r2
        )
        score += q
    for slot in word[start : end + 1]:
        score -= exit_cost(slot, beta)
    return score


def terminal_thread_score(
    word, frame_start, thread_start, c, r1, r2
):
    """Score before h + beta*i3 for a terminal-thread frame."""
    beta = r2 / c
    score = F(0)
    for run_start, run_end in entry_runs(word):
        if run_start < frame_start:
            continue
        _, base, feature, ordinary = run_data(
            word, run_start, run_end, c, r1, r2
        )
        score += ordinary if run_start < thread_start else base + beta * feature
    for j in range(frame_start, len(word)):
        slot = word[j]
        score -= exit_cost(slot, beta)
        if (
            j >= thread_start
            and slot[0] == "O"
            and slot[1] != "star"
        ):
            score -= beta
    return score


def _ordinary_local_weights(
    word, c, r1, r2, start, end, block_stop=None
):
    """Base frame rows and local blocks before ``block_stop``."""
    d2 = c + r2
    inequalities = {}
    upgraded = set()

    for run_start, run_end in entry_runs(word):
        if run_start < start or run_start > end:
            continue
        if block_stop is not None and run_start >= block_stop:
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
    return inequalities, upgraded


def ordinary_weights(word, c, r1, r2, kind, start, end):
    inequalities, _ = _ordinary_local_weights(
        word, c, r1, r2, start, end
    )
    equalities = {}
    if kind == "prefix":
        _add(inequalities, f"P12i@{end}", c)
        _add(inequalities, f"P3i@{end}", c)
    elif kind == "internal":
        _add(inequalities, f"P12o@{start - 1}", c)
        _add(inequalities, f"P3o@{start - 1}", c)
        _add(inequalities, f"P12i@{end}", c)
        _add(inequalities, f"P3i@{end}", c)
    elif kind == "suffix":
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


def terminal_thread_weights(
    word, c, r1, r2, frame_start, thread_start
):
    """Construct a suffix/global base plus one terminal group-3 thread."""
    d2 = c + r2
    inequalities, upgraded = _ordinary_local_weights(
        word,
        c,
        r1,
        r2,
        frame_start,
        len(word) - 1,
        block_stop=thread_start,
    )
    equalities = {"C12": c, "C3": c + r2}
    if frame_start > 0:
        _add(inequalities, f"P12o@{frame_start - 1}", c)
        _add(inequalities, f"P3o@{frame_start - 1}", c)
    if thread_start > 0:
        _add(inequalities, f"P3o@{thread_start - 1}", r2)

    # Replace the base/local treatment in the open-thread suffix.
    for j in range(thread_start, len(word)):
        slot = word[j]
        if slot[0] == "O":
            _add(inequalities, f"B3@{j}", r2)
            continue
        if slot[1] == 0:
            continue
        # Remove a local target-2 upgrade installed by the base helper.
        # There are no local blocks at/after thread_start.
        if slot[2] == "B":
            inequalities[f"EB2@{j}"] = d2
            inequalities.pop(f"B3@{j}", None)
        elif slot[1] == 3:
            inequalities[f"EA@{j}"] = d2
            inequalities[f"B12@{j}"] = r2
        # A1/A2 retain their c base row.
    return inequalities, equalities


def candidate_frames(word, c, r1, r2, tin):
    """Yield (surplus, mode, frame_start, end_or_thread_start)."""
    alpha, beta = r1 / c, r2 / c
    C = 3 + alpha + beta
    h = terminal_mass(tin, alpha, beta)
    runs = positive_runs(word)
    K = len(word)

    for _, end in runs:
        yield ordinary_score(word, 0, end, c, r1, r2) - C, (
            "ordinary",
            "prefix",
            0,
            end,
        )
    for left, (start, _) in enumerate(runs):
        if start <= 0:
            continue
        for _, end in runs[left:]:
            yield ordinary_score(word, start, end, c, r1, r2) - C, (
                "ordinary",
                "internal",
                start,
                end,
            )
        yield ordinary_score(word, start, K - 1, c, r1, r2) - h, (
            "ordinary",
            "suffix",
            start,
            K - 1,
        )
    yield ordinary_score(word, 0, K - 1, c, r1, r2) - h, (
        "ordinary",
        "global",
        0,
        K - 1,
    )

    thread_cost = h + beta * int(tin[2])
    frame_starts = [0] + [start for start, _ in runs if start > 0]
    for frame_start in frame_starts:
        for thread_start, _ in runs:
            if thread_start < frame_start:
                continue
            value = terminal_thread_score(
                word, frame_start, thread_start, c, r1, r2
            )
            yield value - thread_cost, (
                "thread",
                "suffix" if frame_start > 0 else "global",
                frame_start,
                thread_start,
            )


def best_frame(word, c, r1, r2, tin):
    return max(candidate_frames(word, c, r1, r2, tin), key=lambda x: x[0])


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
        (F(15), F(10), F(9)),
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
            if sum(slot == ("O", "star") for slot in word) != 1:
                continue
            balance = raw_balance(word)
            for mask in range(8):
                tin = tuple(bool(mask & (1 << j)) for j in range(3))
                if balance < 1 + sum(tin):
                    continue
                for c, r1, r2 in params:
                    checked += 1
                    surplus, descriptor = best_frame(
                        word, c, r1, r2, tin
                    )
                    if surplus <= 0:
                        if len(uncovered) < 30:
                            uncovered.append(
                                (
                                    wname(word),
                                    tin,
                                    (c, r1, r2),
                                    balance,
                                    surplus,
                                    descriptor,
                                )
                            )
                        continue
                    if formula_only:
                        continue
                    mode, kind, first, last = descriptor
                    if mode == "ordinary":
                        inequalities, equalities = ordinary_weights(
                            word, c, r1, r2, kind, first, last
                        )
                    else:
                        inequalities, equalities = terminal_thread_weights(
                            word, c, r1, r2, first, last
                        )
                    ok, total, bad = check_farkas_pc1d(
                        word,
                        inequalities,
                        equalities,
                        c,
                        r1,
                        r2,
                        tin,
                    )
                    predicted = -(c * c) * surplus
                    if total != predicted and len(formula_failures) < 30:
                        formula_failures.append(
                            (
                                wname(word),
                                tin,
                                (c, r1, r2),
                                descriptor,
                                total,
                                predicted,
                            )
                        )
                    if not ok and len(column_failures) < 30:
                        column_failures.append(
                            (
                                wname(word),
                                tin,
                                (c, r1, r2),
                                descriptor,
                                total,
                                bad,
                            )
                        )

    print(
        f"checked {checked} violating PC1d "
        f"word/placement/parameter cases through length {max_len} "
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
