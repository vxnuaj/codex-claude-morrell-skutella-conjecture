"""Run-level falsifier for the proposed Coverage dichotomy.

For the hardest parameter reduction ``rho1=rho2=rho`` normalize
``c=1`` and put ``beta=rho/c``.  A best-mode c-frame window has
threshold ``C=3+2*beta``.  Entry-runs contain no exits.  Their
unadjusted c-frame score is

    p = target_mass + beta*(number_of_A + number_of_B2).

The independent-thread certificate adds

    beta * max(0, number_of_B + (1-beta)*number_of_A3 - 1)

on each run.  A thin exit costs one; a mid exit costs ``2+beta``.

The proposed certificate is now a c-frame window with the independent
run blocks added *inside that window*.  Thus a run's adjusted score is
``p + beta*H_run`` and the certificate exists exactly when some
contiguous run segment, net of its intervening exits, has adjusted
score greater than C.

This script enumerates every possible run type whose adjusted score is
at most C, then performs an exact dynamic program over arbitrarily
ordered run types and exit gaps.  It searches for a sequence with:

* target mass minus exit units at least four;
* no block-enhanced c-frame window of score greater than C.

Such a state would refute the proposed two-certificate Coverage
dichotomy.  Absence through a finite number of runs is computational
evidence only; the state graph is also intended to expose the finite
inequality needed for an all-length proof.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction as F


ENTRY_TYPES = (
    ("E1A", 1, 1, 0, 0),
    ("E2A", 2, 1, 0, 0),
    ("E3A", 3, 1, 0, 1),
    ("E1B", 1, 0, 0, 0),
    ("E2B", 2, 0, 1, 0),
)


def run_types(alpha, beta):
    threshold = 3 + alpha + beta
    out = {}
    # Every positive entry has score at least one, hence no admissible
    # run contains more than floor(C) <= 4 entries (five only in the
    # excluded beta=1 limit).
    for length in range(1, 5):
        for choices in itertools.combinations_with_replacement(
            range(len(ENTRY_TYPES)), length
        ):
            target = sum(ENTRY_TYPES[i][1] for i in choices)
            anchors = sum(ENTRY_TYPES[i][2] for i in choices)
            b2 = sum(ENTRY_TYPES[i][3] for i in choices)
            a3 = sum(ENTRY_TYPES[i][4] for i in choices)
            ferries = sum(
                1 for i in choices if ENTRY_TYPES[i][0].endswith("B")
            )
            score = target + alpha * anchors + beta * b2
            reward = F(ferries) + (1 - beta) * a3
            thread = max(F(0), reward - 1)
            if score + beta * thread > threshold:
                continue
            data = (
                score,
                target,
                beta * thread,
                tuple(ENTRY_TYPES[i][0] for i in choices),
            )
            # Identical numerical types need only one representative.
            out.setdefault(data[:3], data)
    return list(out.values())


def gaps(beta, max_units=8):
    out = []
    for thin in range(max_units + 1):
        for mid in range(max_units // 2 + 1):
            units = thin + 2 * mid
            if not 1 <= units <= max_units:
                continue
            score = thin + (2 + beta) * mid
            out.append((score, units, thin, mid))
    return out


def search(alpha, beta, max_runs=24, max_units=8):
    threshold = 3 + alpha + beta
    runs = run_types(alpha, beta)
    gap_types = gaps(beta, max_units)

    # key = (best adjusted window ending at current run, raw balance).
    # value = one realizing path.  The ending-window score is already
    # part of the key; no second total-score coordinate is needed.
    states = {}
    for score, target, thread, word in runs:
        adjusted = score + thread
        key = (adjusted, target)
        states.setdefault(key, [word])

    for count in range(1, max_runs + 1):
        bad = [
            (key, value)
            for key, value in states.items()
            if key[1] >= 4
        ]
        print(
            f"runs={count}: states={len(states)}, "
            f"max raw balance={max(key[1] for key in states)}, "
            f"counterexample states={len(bad)}"
        )
        if bad:
            return bad[0], runs

        next_states = {}
        for (last_window, balance), path in states.items():
            for gap_score, units, thin, mid in gap_types:
                for score, target, thread, word in runs:
                    adjusted_run = score + thread
                    new_window = max(
                        adjusted_run,
                        last_window - gap_score + adjusted_run,
                    )
                    if new_window > threshold:
                        continue
                    new_balance = balance - units + target
                    # Very negative balance cannot become a shortest
                    # counterexample within the remaining bounded search.
                    if new_balance < -max_units:
                        continue
                    key = (new_window, new_balance)
                    next_states.setdefault(
                        key, path + [("gap", thin, mid), word]
                    )
        states = next_states
    return None, runs


def main():
    numerator = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    denominator = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    alpha_numerator = int(sys.argv[3]) if len(sys.argv) > 3 else numerator
    alpha_denominator = (
        int(sys.argv[4]) if len(sys.argv) > 4 else denominator
    )
    max_runs = int(sys.argv[5]) if len(sys.argv) > 5 else 24
    beta = F(numerator, denominator)
    alpha = F(alpha_numerator, alpha_denominator)
    assert beta <= alpha < 1
    result, runs = search(alpha, beta, max_runs)
    print(f"alpha={alpha}; beta={beta}; run types={len(runs)}")
    if result is None:
        print("no counterexample state found")
    else:
        print("COUNTEREXAMPLE STATE:", result)


if __name__ == "__main__":
    main()
