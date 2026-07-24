"""Independent exact falsifier for the PC1D two-state induction.

This script does not construct Farkas multipliers.  It recomputes the
ordinary/open max-plus states directly from words and checks every
inequality in Q1-PC1D (12)--(15), including the pre/post-star
disjunctions.  It is a regression/falsification check, not a proof.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction as F

from coverage_blocks import entry_runs
from pc1d_ordered import LETTERS


def gap_data(slots, beta):
    raw = 0
    ordinary = F(0)
    nonstar = 0
    stars = 0
    for slot in slots:
        if slot[0] != "O":
            continue
        if slot[1] == "thin":
            raw += 1
            ordinary += 1
            nonstar += 1
        elif slot[1] == "mid":
            raw += 2
            ordinary += 1 + beta
            nonstar += 1
        else:
            raw += 1
            ordinary += 1 + beta
            stars += 1
    return raw, ordinary, ordinary + beta * nonstar, stars


def run_data(word, start, end, alpha, beta):
    positives = [
        j
        for j in range(start, end + 1)
        if word[j][0] == "I" and word[j][1] > 0
    ]
    target = sum(word[j][1] for j in positives)
    anchors = sum(word[j][2] == "A" for j in positives)
    b2 = sum(
        word[j][1] == 2 and word[j][2] == "B" for j in positives
    )
    ferries = sum(word[j][2] == "B" for j in positives)
    target3 = sum(
        word[j][1] == 3 and word[j][2] == "A" for j in positives
    )
    base = F(target) + alpha * anchors + beta * b2
    feature = F(ferries) + (1 - beta) * target3
    q = base + beta * max(F(0), feature - 1)
    r = base + beta * feature
    return target, q, r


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


def check_word(word, alpha, beta):
    C = 3 + alpha + beta
    mu = min(alpha, 2 * beta)
    L = F(0)
    R = None
    V = 0
    used_star = False
    previous_end = -1

    for start, end in positive_runs(word):
        U, g, G, stars = gap_data(
            word[previous_end + 1 : start], beta
        )
        used_star = used_star or bool(stars)
        V -= U
        target, q, r = run_data(word, start, end, alpha, beta)
        V += target
        old_L, old_R = L, R
        L = max(q, old_L - g + q)
        options = [r, old_L - g + r]
        if old_R is not None:
            options.append(old_R - G + r)
        R = max(options)

        # An ordinary certificate has already closed this prefix.
        if L > C:
            return True, None

        if V <= 0:
            good = True
        elif V == 1:
            good = L >= 1 and R >= 1 + beta
        elif V == 2:
            lbound = 2 + beta if not used_star else F(2)
            good = L >= lbound and R >= 2 + mu
        elif V == 3:
            lbound = 3 + beta if not used_star else F(3)
            good = L >= lbound and R >= 3 + beta
            if not used_star:
                good = good and (
                    L >= 3 + mu or R >= 3 + mu + beta
                )
            else:
                good = good and (
                    L >= 3 + mu - beta or R >= 3 + mu + beta
                )
        else:
            good = False
        if not good:
            return False, {
                "word": word,
                "alpha": alpha,
                "beta": beta,
                "run": (start, end),
                "used_star": used_star,
                "V": V,
                "L": L,
                "R": R,
                "old_L": old_L,
                "old_R": old_R,
                "gap": (U, g, G, stars),
                "run_data": (target, q, r),
            }
        previous_end = end
    return True, None


def main():
    max_len = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    params = [
        (F(11, 12), F(11, 12)),
        (F(5, 6), F(2, 3)),
        (F(11, 12), F(1, 2)),
        (F(5, 9), F(2, 9)),
        (F(2, 3), F(3, 5)),
    ]
    checked = 0
    for length in range(1, max_len + 1):
        for raw in itertools.product(LETTERS, repeat=length):
            word = list(raw)
            if sum(slot == ("O", "star") for slot in word) > 1:
                continue
            for alpha, beta in params:
                checked += 1
                ok, failure = check_word(word, alpha, beta)
                if not ok:
                    print("STATE FAILURE:", failure)
                    raise AssertionError(failure)
    print(
        f"checked {checked} word/parameter state recurrences "
        f"through length {max_len}; zero invariant failures"
    )


if __name__ == "__main__":
    main()
