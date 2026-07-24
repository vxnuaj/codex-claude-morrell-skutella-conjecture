"""Exact run-block certificates for the Q1 Coverage Theorem.

Scope: the two-ledger ordered model for the S2X profile in the
``s notin S / all terminals in S`` placement, with ``m=q=1``.

Start from the full-word T0 certificate.  There are two independent
rho_2 improvements:

* a target-2 branch-B entry can be upgraded locally from weight ``c`` to
  ``d2`` and repaired with its own ``B3`` box, gaining ``c*rho2`` in
  the negative-RHS direction;
* on any entry-run between consecutive exits, add a rho_2 group-3
  prefix block, upgrade every branch-B entry and every target-3
  branch-A entry in the run, and repair the latter with ``B12`` boxes.

For a run containing ``F`` positive branch-B entries and ``N3``
target-3 branch-A entries, the second improvement has normalized gain

    H_run = max(0, F + (1-rho2/c)*N3 - 1).

There are no exits inside such a block.  The ``-1`` is its terminal
prefix-interface cost.  Target-2 branch-B entries in a selected run use
the block upgrade rather than the local upgrade; relative to taking all
local upgrades first, every branch-B entry in the block contributes one
additional unit.  Thus the exact normalized certificate surplus is

    1 + slack + (rho1/c)(N_A-1)
      + (rho2/c)(N_B2-k_m-1 + sum_run H_run).

Positive surplus is exactly negative Farkas RHS.  This module checks both
the formula and every column in Fraction arithmetic.  Finite enumeration
is a falsifier, not an all-length proof.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction as F

from dichotomy_gate import LETTERS, t0_weights, violation
from dual_scan import wname
from dual_verify import rows_exact
from dual_verify2 import check_farkas


def _add(lam, label, value):
    lam[label] = lam.get(label, F(0)) + value


def entry_runs(word):
    """Return maximal slot intervals containing no exit."""
    runs = []
    start = 0
    for j, slot in enumerate(word):
        if slot[0] == "O":
            if start < j:
                runs.append((start, j - 1))
            start = j + 1
    if start < len(word):
        runs.append((start, len(word) - 1))
    return runs


def run_reward(word, start, end, c, r2):
    ferries = 0
    target3 = 0
    last_reward = None
    for j in range(start, end + 1):
        slot = word[j]
        if slot[0] != "I" or slot[1] == 0:
            continue
        if slot[2] == "B":
            ferries += 1
            last_reward = j
        elif slot[1] == 3:
            target3 += 1
            last_reward = j
    reward = F(ferries) + (F(1) - r2 / c) * target3
    return reward, last_reward


def run_block_weights(word, c, r1, r2):
    """Return the exact optimal independent-run certificate."""
    lam = t0_weights(word, c, r1, r2)
    if lam is None:
        return None

    selected = set()
    for start, end in entry_runs(word):
        reward, last_reward = run_reward(word, start, end, c, r2)
        if last_reward is None or reward <= 1:
            continue
        selected.update(range(start, last_reward + 1))
        for j in range(start, last_reward + 1):
            slot = word[j]
            if slot[0] != "I" or slot[1] == 0:
                continue
            if slot[2] == "B":
                _add(lam, f"EB2@{j}", r2)
            elif slot[1] == 3:
                _add(lam, f"EA@{j}", r2)
                _add(lam, f"B12@{j}", r2)
        _add(lam, f"P3i@{last_reward}", r2)
        if start > 0:
            # start-1 is the exit separating this entry-run.
            _add(lam, f"P3o@{start - 1}", r2)

    # Outside selected blocks, every target-2 ferry takes the profitable
    # local c-frame upgrade.  Inside a selected block its block upgrade
    # already changes c to d2, so it must not be added again.
    for j, slot in enumerate(word):
        if (
            j not in selected
            and slot[0] == "I"
            and slot[1] == 2
            and slot[2] == "B"
        ):
            _add(lam, f"EB2@{j}", r2)
            _add(lam, f"B3@{j}", r2)
    return lam


def enhanced_window_weights(word, c, r1, r2, start, end):
    """c-frame window plus every profitable independent run block.

    ``start`` is zero or immediately follows an exit.  ``end`` is the
    last positive entry of one of the entry-runs met by the window.
    """
    d2 = c + r2
    lam = {}
    upgraded = set()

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
                lam[f"EB2@{j}"] = d2
                upgraded.add(j)
            elif slot[1] == 3:
                lam[f"EA@{j}"] = d2
                lam[f"B12@{j}"] = r2
                upgraded.add(j)
        _add(lam, f"P3i@{last_reward}", r2)
        if run_start > 0:
            _add(lam, f"P3o@{run_start - 1}", r2)

    for j in range(start, end + 1):
        slot = word[j]
        if slot[0] == "O":
            lam[f"XC@{j}"] = c
            continue
        if slot[1] == 0 or j in upgraded:
            continue
        if slot[2] == "A":
            lam[f"EA@{j}"] = c
        elif slot[1] == 2:
            lam[f"EB2@{j}"] = d2
            lam[f"B3@{j}"] = r2
        else:
            lam[f"EB2@{j}"] = c

    _add(lam, f"P12i@{end}", c)
    _add(lam, f"P3i@{end}", c)
    if start > 0:
        _add(lam, f"P12o@{start - 1}", c)
        _add(lam, f"P3o@{start - 1}", c)
    return lam


def aligned_windows(word):
    """Yield windows spanning consecutive nonempty entry-runs."""
    positive_runs = []
    for start, end in entry_runs(word):
        positives = [
            j
            for j in range(start, end + 1)
            if word[j][0] == "I" and word[j][1] > 0
        ]
        if positives:
            positive_runs.append((start, max(positives)))
    for left in range(len(positive_runs)):
        for right in range(left, len(positive_runs)):
            yield positive_runs[left][0], positive_runs[right][1]


def enhanced_window_surplus(word, c, r1, r2, start, end):
    alpha = r1 / c
    beta = r2 / c
    score = F(0)
    for run_start, run_end in entry_runs(word):
        if run_start < start or run_start > end:
            continue
        clipped_end = min(run_end, end)
        target = F(0)
        anchors = 0
        b2 = 0
        for j in range(run_start, clipped_end + 1):
            slot = word[j]
            if slot[0] != "I" or slot[1] == 0:
                continue
            target += slot[1]
            anchors += int(slot[2] == "A")
            b2 += int(slot[2] == "B" and slot[1] == 2)
        reward, _ = run_reward(
            word, run_start, clipped_end, c, r2
        )
        score += (
            target
            + alpha * anchors
            + beta * b2
            + beta * max(F(0), reward - 1)
        )
    for slot in word[start : end + 1]:
        if slot[0] == "O":
            score -= 1 if slot[1] == "thin" else 2 + beta
    return score - (3 + alpha + beta)


def best_enhanced_window(word, c, r1, r2):
    best = None
    witness = None
    for start, end in aligned_windows(word):
        value = enhanced_window_surplus(
            word, c, r1, r2, start, end
        )
        if best is None or value > best:
            best = value
            witness = (start, end)
    return best, witness


def normalized_surplus(word, c, r1, r2):
    target = sum(
        slot[1] for slot in word if slot[0] == "I" and slot[1] > 0
    )
    exit_units = sum(
        1 if slot[1] == "thin" else 2
        for slot in word
        if slot[0] == "O"
    )
    slack = target - exit_units - 4
    n_anchor = sum(
        1
        for slot in word
        if slot[0] == "I" and slot[1] > 0 and slot[2] == "A"
    )
    n_b2 = sum(
        1
        for slot in word
        if slot[0] == "I" and slot[1] == 2 and slot[2] == "B"
    )
    k_mid = sum(
        1 for slot in word if slot[0] == "O" and slot[1] == "mid"
    )
    h = F(0)
    for start, end in entry_runs(word):
        reward, _ = run_reward(word, start, end, c, r2)
        h += max(F(0), reward - 1)
    return (
        1
        + slack
        + (r1 / c) * (n_anchor - 1)
        + (r2 / c) * (n_b2 - k_mid - 1 + h)
    )


def window_surplus(word, start, end, c, r1, r2, frame):
    """Exact best-mode normalized surplus of one c- or d2-frame window."""
    alpha = r1 / c
    beta = r2 / c
    credit = F(0)
    cost = F(0)
    for slot in word[start : end + 1]:
        if slot[0] == "O":
            units = 1 if slot[1] == "thin" else 2
            if frame == "c":
                cost += units + (beta if slot[1] == "mid" else 0)
            else:
                cost += (1 + beta) * units
            continue
        if slot[1] == 0:
            continue
        target = slot[1]
        if frame == "c":
            if slot[2] == "A":
                credit += target + alpha
            else:
                credit += target + beta * (target - 1)
        else:
            if slot[2] == "B":
                credit += (1 + beta) * target
            elif target == 3:
                credit += 3 + alpha + beta - beta * beta
            else:
                credit += target + alpha
    fixed = 3 + alpha + (beta if frame == "c" else 2 * beta)
    return credit - cost - fixed


def best_window_surplus(word, c, r1, r2):
    starts = [0] + [
        j + 1 for j, slot in enumerate(word) if slot[0] == "O"
    ]
    ends = [
        j
        for j, slot in enumerate(word)
        if slot[0] == "I" and slot[1] > 0
    ]
    best = None
    witness = None
    for start in starts:
        for end in ends:
            if end < start:
                continue
            for frame in ("c", "d2"):
                value = window_surplus(
                    word, start, end, c, r1, r2, frame
                )
                if best is None or value > best:
                    best = value
                    witness = (start, end, frame)
    return best, witness


def weighted_rhs(word, lam, c, r1, r2):
    rows, _ = rows_exact(word, c, r1, r2)
    rhs = {label: value for label, _, value in rows}
    return sum(weight * rhs[label] for label, weight in lam.items())


def main():
    max_len = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    exact_columns = not (len(sys.argv) > 2 and sys.argv[2] == "formula")
    params = [
        (F(12), F(11), F(11)),
        (F(12), F(10), F(8)),
        (F(12), F(11), F(6)),
        (F(6), F(5), F(4)),
        (F(9), F(5), F(2)),
    ]
    words = 0
    formula_failures = []
    column_failures = []
    enhanced_formula_failures = []
    enhanced_column_failures = []
    uncovered = []
    union_uncovered = []
    uncovered_count = 0
    union_uncovered_count = 0
    enhanced_uncovered_count = 0
    for length in range(1, max_len + 1):
        for raw in itertools.product(LETTERS, repeat=length):
            word = list(raw)
            if violation(word) < 0:
                continue
            words += 1
            for c, r1, r2 in params:
                enhanced, enhanced_witness = best_enhanced_window(
                    word, c, r1, r2
                )
                if enhanced is None or enhanced <= 0:
                    enhanced_uncovered_count += 1
                surplus = normalized_surplus(word, c, r1, r2)
                if surplus <= 0:
                    uncovered_count += 1
                    if len(uncovered) < 100:
                        uncovered.append(
                            (wname(word), (c, r1, r2), surplus)
                        )
                    best_window, _ = best_window_surplus(
                        word, c, r1, r2
                    )
                    if best_window is None or best_window <= 0:
                        union_uncovered_count += 1
                        if len(union_uncovered) < 100:
                            union_uncovered.append(
                                (
                                    wname(word),
                                    (c, r1, r2),
                                    surplus,
                                    best_window,
                                )
                            )
                if not exact_columns:
                    continue
                if enhanced_witness is not None:
                    estart, eend = enhanced_witness
                    elam = enhanced_window_weights(
                        word, c, r1, r2, estart, eend
                    )
                    eactual = weighted_rhs(word, elam, c, r1, r2)
                    epredicted = -(c * c) * enhanced
                    if (
                        eactual != epredicted
                        and len(enhanced_formula_failures) < 20
                    ):
                        enhanced_formula_failures.append(
                            (
                                wname(word),
                                (c, r1, r2),
                                enhanced_witness,
                                eactual,
                                epredicted,
                            )
                        )
                    eok, _ = check_farkas(word, elam, c, r1, r2)
                    if (
                        (eactual < 0) != eok
                        and len(enhanced_column_failures) < 20
                    ):
                        enhanced_column_failures.append(
                            (
                                wname(word),
                                (c, r1, r2),
                                enhanced_witness,
                                eactual,
                            )
                        )
                lam = run_block_weights(word, c, r1, r2)
                if lam is None:
                    continue
                actual = weighted_rhs(word, lam, c, r1, r2)
                predicted = -(c * c) * normalized_surplus(
                    word, c, r1, r2
                )
                if actual != predicted and len(formula_failures) < 20:
                    formula_failures.append(
                        (wname(word), (c, r1, r2), actual, predicted)
                    )
                ok, _ = check_farkas(word, lam, c, r1, r2)
                if (actual < 0) != ok and len(column_failures) < 20:
                    column_failures.append(
                        (wname(word), (c, r1, r2), actual)
                    )

    print(
        f"checked {words} violating words through length {max_len} "
        f"at {len(params)} parameter points "
        f"({'exact columns' if exact_columns else 'formula only'})"
    )
    print(
        f"formula failures={len(formula_failures)}; "
        f"column/sign failures={len(column_failures)}; "
        f"run-block uncovered={uncovered_count}; "
        f"run-block+window uncovered={union_uncovered_count}; "
        f"enhanced-window uncovered={enhanced_uncovered_count}; "
        f"enhanced formula/column failures="
        f"{len(enhanced_formula_failures)}/"
        f"{len(enhanced_column_failures)}"
    )
    for item in formula_failures[:5]:
        print("FORMULA:", item)
    for item in column_failures[:5]:
        print("COLUMN:", item)
    for item in uncovered[:20]:
        print("UNCOVERED:", item)
    for item in union_uncovered[:20]:
        print("UNION-UNCOVERED:", item)
    for item in enhanced_formula_failures[:5]:
        print("ENHANCED-FORMULA:", item)
    for item in enhanced_column_failures[:5]:
        print("ENHANCED-COLUMN:", item)
    assert not formula_failures
    assert not column_failures
    assert not enhanced_formula_failures
    assert not enhanced_column_failures


if __name__ == "__main__":
    main()
