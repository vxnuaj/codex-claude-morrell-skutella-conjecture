#!/usr/bin/env python3
"""Exact finite adversarial gate for corrected Theorem F.

This script is computational evidence, not a proof.  The proof is
`../TheoremF.lean`; this gate independently enumerates small rational
leaf states, checks every membership case, and verifies that the known
false statements still fail as positive controls.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product


def window_values(rho1: F, rho2: F, p1: F, p2: F) -> tuple[F, F]:
    w = max(F(0), rho2 * (1 - p2) - rho1 * p1)
    ell = max(F(0), rho2 * p2 - rho1 * (1 - p1))
    return w, ell


def deviation(
    *,
    e1: F,
    rho1: F,
    rho2: F,
    p1: F,
    p2: F,
    alpha: F,
    beta: F,
    h: F,
    on_p1: bool,
    on_p2: bool,
) -> tuple[F, F]:
    sigma = alpha + beta
    divisible = sigma + (e1 if on_p1 else 0) - h
    true = (
        divisible
        + rho1 * (F(int(on_p1)) - p1)
        + rho2 * (F(int(on_p2)) - p2)
    )
    return sigma, true


def check_positive_controls() -> None:
    w, ell = window_values(F(1, 4), F(1, 2), F(0), F(0))
    assert w + ell > F(1, 2) - F(1, 4)

    w, _ = window_values(F(0), F(9, 10), F(0), F(0))
    f = F(4, 5)
    assert f < w
    assert 1 - f < f  # forced down, although the upper point is nearer

    assert abs(F(9, 5) - F(-6, 5)) > 3 - 1

    # e2=e3 boundary leaf: its fixed sigma misses the level-2 window,
    # but the arc is harmless because neither P1 nor P2 uses it.
    w, ell = window_values(F(1, 5), F(1, 5), F(0), F(0))
    sigma = F(9, 10)
    assert not (ell - 1 <= sigma <= 1 - w)
    _, delta = deviation(
        e1=F(1),
        rho1=F(1, 5),
        rho2=F(1, 5),
        p1=F(0),
        p2=F(0),
        alpha=F(9, 10),
        beta=F(0),
        h=F(0),
        on_p1=False,
        on_p2=False,
    )
    assert -F(6, 5) <= delta <= F(6, 5)


def main() -> None:
    check_positive_controls()

    unit = [F(i, 4) for i in range(5)]
    fractions = [F(i, 4) for i in range(4)]
    checked = 0
    upper_damage = 0
    lower_damage = 0

    for m, q in product(range(1, 4), repeat=2):
        e3 = F(1)
        e2 = F(m)
        e1 = F(q * m)
        beta_values = [F(i, 2) for i in range(-2 * (m - 1), 2 * (m - 1) + 1)]

        for rho2_num in range(4):
            rho2 = F(rho2_num, 4)
            for rho1_num in range(0, 4 * m):
                rho1 = F(rho1_num, 4)
                if e2 + rho2 > e1 + rho1:
                    continue

                for p1, p2, f in product(unit, unit, fractions):
                    w, ell = window_values(rho1, rho2, p1, p2)
                    assert w + ell <= rho2 < e3
                    assert 2 * e3 - (w + ell) > e3

                    down_safe = ell - e3 <= -f <= e3 - w
                    up_safe = ell - e3 <= e3 - f <= e3 - w
                    assert down_safe or up_safe
                    assert down_safe == (f <= e3 - ell)
                    assert up_safe == (w <= f)

                    alpha_values = [-f]
                    if f > 0:
                        alpha_values.append(e3 - f)

                    for alpha, beta, n, on_p1, on_p2 in product(
                        alpha_values,
                        beta_values,
                        range(q + 1),
                        (False, True),
                        (False, True),
                    ):
                        if on_p1 and n == 0:
                            continue
                        if n == q and not on_p1:
                            continue
                        h = F(n) * e2
                        sigma, delta = deviation(
                            e1=e1,
                            rho1=rho1,
                            rho2=rho2,
                            p1=p1,
                            p2=p2,
                            alpha=alpha,
                            beta=beta,
                            h=h,
                            on_p1=on_p1,
                            on_p2=on_p2,
                        )
                        checked += 1
                        d1 = e1 + rho1

                        if delta > d1:
                            upper_damage += 1
                            assert on_p1 and on_p2
                            assert w > 0
                            assert sigma > e2 - w
                            assert alpha > e3 - w

                        if delta < -d1:
                            lower_damage += 1
                            assert not on_p1 and not on_p2
                            assert ell > 0
                            assert sigma < ell - e2
                            assert alpha < ell - e3

                    for r_num in range(0, 4 * m):
                        r = F(r_num, 4)
                        lower = -r
                        upper = e2 - r
                        assert (
                            ell - e2 <= lower <= e2 - w
                            or ell - e2 <= upper <= e2 - w
                        )

    print(
        "Theorem F exact finite gate: "
        f"{checked:,} leaf states; "
        f"{upper_damage:,} upper-damage and {lower_damage:,} lower-damage "
        "states checked; zero failures."
    )
    print(
        "Positive controls: old window bound, nearest-grid gloss, "
        "joint-gap bound, and fixed-leaf level-2 claim all fail exactly."
    )
    print("Computational evidence only; the all-parameter proof is Lean-checked.")


if __name__ == "__main__":
    main()
