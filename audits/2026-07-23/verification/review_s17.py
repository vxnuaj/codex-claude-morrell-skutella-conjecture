"""Independent exact checks for the adversarial review of MANUSCRIPT §17.2–17.4.

This is a review harness, not evidence for an all-length theorem.  It checks:

* the stated and corrected column conditions for the threaded T1 rule;
* the repaired prefix/suffix position certificates;
* an explicit version of the master span certificate (T0 plus one
  rho_2-incremental block);
* positive controls obtained by deleting a row that is needed for column
  cancellation.

Every certificate decision uses Fraction arithmetic through rows_exact and
check_farkas.  Finite enumeration remains computational evidence only.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction as F
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
Q1_VERIFICATION = (
    REPO_ROOT / "proofs" / "Msverify" / "K3" / "Q1" / "verification"
)
sys.path.insert(0, str(Q1_VERIFICATION))

from dichotomy_gate import t0_weights
from dual_scan import wname
from dual_verify import rows_exact, rule_weights, structure
from dual_verify2 import check_farkas, t2_weights


LETTERS = [
    ("I", 1, "A"),
    ("I", 2, "A"),
    ("I", 3, "A"),
    ("I", 1, "B"),
    ("I", 2, "B"),
    ("I", 0, "F"),
    ("O", "thin"),
    ("O", "mid"),
]

POSITIVE_ENTRIES = LETTERS[:5]


def target_mass(word):
    return sum(s[1] for s in word if s[0] == "I" and s[1] > 0)


def exit_units(word):
    return sum(
        1 if s[1] == "thin" else 2 for s in word if s[0] == "O"
    )


def violating(word):
    return target_mass(word) >= exit_units(word) + 4


def add_weight(lam, label, value):
    lam[label] = lam.get(label, F(0)) + value


def stated_t1_prediction(word, c, r1, r2):
    """The iff criterion printed in Proposition T1, in its threaded scope."""
    exits, ferries, anchors = structure(word)
    if not exits or not ferries:
        return None
    if not any(word[j][1] == "mid" for j in exits):
        return None
    e1 = min(exits)
    fplus = max(ferries)
    c1 = all(j > e1 for j in ferries)
    c2 = all(not (j < e1 and j > fplus) for j in anchors)
    interior = sum(1 for j in exits if min(ferries) < j < fplus)
    na = len(anchors)
    tf = sum(word[j][1] for j in ferries)
    km = sum(1 for j in exits if word[j][1] == "mid")
    slack = target_mass(word) - exit_units(word) - 4
    rhs_ok = r2 * (km + interior + 2 - tf) < (
        c + r1 * (na - 1) + c * slack
    )
    return c1 and c2 and rhs_ok


def corrected_t1_prediction(word, c, r1, r2):
    """Exact criterion for rule_weights when its rho_2 thread is active.

    Proposition T1 omitted C3: no exit may lie strictly between the first
    exit and the first ferry.  Such an exit has an uncancelled -rho_2
    group-3 column.
    """
    exits, ferries, anchors = structure(word)
    if not exits or not ferries:
        return None
    if not any(word[j][1] == "mid" for j in exits):
        return None
    e1 = min(exits)
    fminus, fplus = min(ferries), max(ferries)
    c1 = all(j > e1 for j in ferries)
    c2 = all(not (j < e1 and j > fplus) for j in anchors)
    c3 = not any(e1 < j < fminus for j in exits)
    interior = sum(1 for j in exits if fminus < j < fplus)
    na = len(anchors)
    tf = sum(word[j][1] for j in ferries)
    km = sum(1 for j in exits if word[j][1] == "mid")
    slack = target_mass(word) - exit_units(word) - 4
    rhs_ok = r2 * (km + interior + 2 - tf) < (
        c + r1 * (na - 1) + c * slack
    )
    return c1 and c2 and c3 and rhs_ok


def best_prefix_weights(word, c, r1, r2):
    """A direct T4 certificate for target mass >= 4 before the first exit."""
    d2 = c + r2
    exits = [j for j, s in enumerate(word) if s[0] == "O"]
    stop = min(exits) if exits else len(word)
    entries = [
        j
        for j in range(stop)
        if word[j][0] == "I" and word[j][1] > 0
    ]
    if not entries:
        return None
    b = max(entries)
    lam = {}
    for j in entries:
        s = word[j]
        add_weight(lam, f"EA@{j}" if s[2] == "A" else f"EB2@{j}",
                   c if s[2] == "A" else d2)
    add_weight(lam, f"P12i@{b}", c)
    add_weight(lam, f"P3i@{b}", d2)
    return lam


def best_suffix_weights(word, c, r1, r2):
    """Repaired S4 certificate: a best-mode d2-frame suffix window.

    T1/T2 anchors use c-mode; T3 anchors use d2-mode plus their B12 box;
    ferries use d2-mode.  This is a member of the proved T5 window family,
    but is not the all-d2 T2' assignment used in the original S4 proof.
    """
    d2 = c + r2
    exits = [j for j, s in enumerate(word) if s[0] == "O"]
    start = max(exits) + 1 if exits else 0
    entries = [
        j
        for j in range(start, len(word))
        if word[j][0] == "I" and word[j][1] > 0
    ]
    if not entries:
        return None
    b = max(entries)
    lam = {}
    for j in entries:
        s = word[j]
        if s[2] == "B":
            add_weight(lam, f"EB2@{j}", d2)
        elif s[1] == 3:
            add_weight(lam, f"EA@{j}", d2)
            add_weight(lam, f"B12@{j}", r2)
        else:
            add_weight(lam, f"EA@{j}", c)
    add_weight(lam, f"P12i@{b}", c)
    add_weight(lam, f"P3i@{b}", d2)
    if start:
        add_weight(lam, f"P12o@{start - 1}", c)
        add_weight(lam, f"P3o@{start - 1}", d2)
    return lam


def master_span_weights(word, c, r1, r2):
    """Explicit master span: T0 plus one rho_2-incremental block.

    The block begins just after the last exit preceding the first ferry
    (or at slot zero) and ends at the last ferry.  It therefore contains
    every ferry.  Within the block it upgrades every ferry from c to d2
    and every enclosed t3-anchor from c to d2, repairs upgraded
    anchors with B12 boxes, repairs in-block exits with B3 boxes, and uses
    a paired group-3 prefix interface of weight rho_2.

    Returns (weights, data) where data supplies the quantities in criterion
    (M).  This precise assignment was absent from the reviewed manuscript.
    """
    ferries = [
        j
        for j, s in enumerate(word)
        if s[0] == "I" and s[1] > 0 and s[2] == "B"
    ]
    if not ferries:
        return None, None
    base = t0_weights(word, c, r1, r2)
    if base is None:
        return None, None
    exits = [j for j, s in enumerate(word) if s[0] == "O"]
    before = [j for j in exits if j < min(ferries)]
    start = max(before) + 1 if before else 0
    end = max(ferries)
    block_t3 = [
        j
        for j, s in enumerate(word)
        if start <= j <= end
        and s[0] == "I"
        and s[1] == 3
        and s[2] == "A"
    ]
    lam = dict(base)

    block_ferries = [j for j in ferries if start <= j <= end]
    block_exits = [j for j in exits if start <= j <= end]
    for j in block_ferries:
        add_weight(lam, f"EB2@{j}", r2)
    for j in block_t3:
        add_weight(lam, f"EA@{j}", r2)
        add_weight(lam, f"B12@{j}", r2)
    for j in block_exits:
        add_weight(lam, f"B3@{j}", r2)
    add_weight(lam, f"P3i@{end}", r2)
    if start:
        add_weight(lam, f"P3o@{start - 1}", r2)

    all_anchors = [
        j
        for j, s in enumerate(word)
        if s[0] == "I" and s[1] > 0 and s[2] == "A"
    ]
    data = {
        "N_A": len(all_anchors),
        "T_F": sum(word[j][1] for j in block_ferries),
        "N3in": len(block_t3),
        "I_S": len(block_exits),
        "k_m": sum(1 for j in exits if word[j][1] == "mid"),
        "slack": target_mass(word) - exit_units(word) - 4,
        "start": start,
        "end": end,
    }
    return lam, data


def add_incremental_span(word, lam, start, end, r2):
    """Add one rho_2 block to an existing T0 certificate."""
    for j in range(start, end + 1):
        s = word[j]
        if s[0] == "I" and s[1] > 0 and s[2] == "B":
            add_weight(lam, f"EB2@{j}", r2)
        elif s[0] == "I" and s[1] == 3 and s[2] == "A":
            add_weight(lam, f"EA@{j}", r2)
            add_weight(lam, f"B12@{j}", r2)
        elif s[0] == "O":
            add_weight(lam, f"B3@{j}", r2)
    add_weight(lam, f"P3i@{end}", r2)
    if start:
        add_weight(lam, f"P3o@{start - 1}", r2)


def master_rhs_formula(c, r1, r2, data):
    """lambda^T b / c for master_span_weights."""
    return (
        r2 * (data["k_m"] + data["I_S"] + 2)
        - c
        - c * data["slack"]
        - r1 * (data["N_A"] - 1)
        - r2 * data["T_F"]
        - data["N3in"] * r2 * (c - r2) / c
    )


def weighted_rhs(word, lam, c, r1, r2):
    rows, _ = rows_exact(word, c, r1, r2)
    by_label = {label: rhs for label, _, rhs in rows}
    return sum(weight * by_label[label] for label, weight in lam.items())


def test_named_counterexamples():
    c, r1, r2 = F(12), F(11), F(11)
    A = lambda t: ("I", t, "A")
    B = lambda t: ("I", t, "B")
    X = ("O", "mid")

    # Proposition T1's stated C1/C2/(star) conditions all hold, but the
    # second exit has an uncancelled -rho_2 group-3 column.
    t1_word = [A(3), X, X, B(2), A(3)]
    assert stated_t1_prediction(t1_word, F(12), F(11), F(6)) is True
    assert corrected_t1_prediction(t1_word, F(12), F(11), F(6)) is False
    assert check_farkas(
        t1_word, rule_weights(t1_word, F(12), F(11), F(6)),
        F(12), F(11), F(6)
    )[0] is False

    # S4's all-d2 T2' assignment fails, while the repaired best-mode suffix
    # window is an exact certificate.
    s4_word = [A(3), A(3), X, A(1), A(1), A(1), A(1)]
    old = t2_weights(s4_word, c, r1, r2)
    old_ok, old_rhs = check_farkas(s4_word, old, c, r1, r2)
    new = best_suffix_weights(s4_word, c, r1, r2)
    new_ok, new_rhs = check_farkas(s4_word, new, c, r1, r2)
    assert not old_ok and old_rhs == 736
    assert new_ok and new_rhs == -276

    # The §17.4 split-cost threshold says this two-exit gap is too short
    # to pay: 2*rho2 = 6 < 3c+rho1+2rho2 = 24.  For the actual
    # incremental master span, however, splitting lowers the exact RHS by
    # c*rho2 = 15 and turns both T0 and the one-span assignment (+5) into
    # a certificate (-10).  In general the change is c*rho2*(1-g).
    split_word = [X, B(1), X, X, B(2), A(1), A(3), A(3)]
    one, _ = master_span_weights(split_word, F(5), F(3), F(3))
    base = t0_weights(split_word, F(5), F(3), F(3))
    base_ok, base_rhs = check_farkas(
        split_word, base, F(5), F(3), F(3)
    )
    split = dict(base)
    add_incremental_span(split_word, split, 1, 1, F(3))
    add_incremental_span(split_word, split, 4, 4, F(3))
    one_ok, one_rhs = check_farkas(
        split_word, one, F(5), F(3), F(3)
    )
    split_ok, split_rhs = check_farkas(
        split_word, split, F(5), F(3), F(3)
    )
    assert not base_ok and base_rhs == 5
    assert not one_ok and split_ok
    assert one_rhs == 5 and split_rhs == -10
    assert split_rhs - one_rhs == -15

    return t1_word, s4_word, split_word


def test_t1_characterization(max_len, params):
    stated_mismatches = []
    corrected_mismatches = []
    checked = 0
    for length in range(2, max_len + 1):
        for word in itertools.product(LETTERS, repeat=length):
            word = list(word)
            if not violating(word):
                continue
            for c, r1, r2 in params:
                stated = stated_t1_prediction(word, c, r1, r2)
                corrected = corrected_t1_prediction(word, c, r1, r2)
                if stated is None:
                    continue
                actual, _ = check_farkas(
                    word, rule_weights(word, c, r1, r2), c, r1, r2
                )
                checked += 1
                if stated != actual and len(stated_mismatches) < 10:
                    stated_mismatches.append(
                        (wname(word), (c, r1, r2), stated, actual)
                    )
                if corrected != actual and len(corrected_mismatches) < 10:
                    corrected_mismatches.append(
                        (wname(word), (c, r1, r2), corrected, actual)
                    )
    return checked, stated_mismatches, corrected_mismatches


def test_position_lemmas(max_tail_len, params):
    prefix_checked = 0
    suffix_checked = 0
    failures = []
    thin = ("O", "thin")
    mid = ("O", "mid")
    for length in range(2, max_tail_len + 1):
        for entries in itertools.product(POSITIVE_ENTRIES, repeat=length):
            if target_mass(entries) < 4:
                continue
            for c, r1, r2 in params:
                prefix_word = list(entries) + [mid]
                prefix_lam = best_prefix_weights(prefix_word, c, r1, r2)
                prefix_ok, _ = check_farkas(
                    prefix_word, prefix_lam, c, r1, r2
                )
                prefix_checked += 1
                if not prefix_ok and len(failures) < 10:
                    failures.append(("P4", wname(prefix_word),
                                     (c, r1, r2)))

                # Include a nontrivial prefix and both possible last-exit
                # classes.  The suffix certificate must cancel that prefix.
                for last_exit in (thin, mid):
                    suffix_word = [("I", 3, "A"), last_exit] + list(entries)
                    suffix_lam = best_suffix_weights(
                        suffix_word, c, r1, r2
                    )
                    suffix_ok, _ = check_farkas(
                        suffix_word, suffix_lam, c, r1, r2
                    )
                    suffix_checked += 1
                    if not suffix_ok and len(failures) < 10:
                        failures.append(("S4-repaired", wname(suffix_word),
                                         (c, r1, r2)))
    return prefix_checked, suffix_checked, failures


def test_master_span(max_len, params):
    checked = 0
    formula_mismatches = []
    column_failures = []
    control_passes = 0
    for length in range(2, max_len + 1):
        for word in itertools.product(LETTERS, repeat=length):
            word = list(word)
            if not violating(word):
                continue
            if not any(
                s[0] == "I" and s[1] > 0 and s[2] == "B" for s in word
            ):
                continue
            for c, r1, r2 in params:
                lam, data = master_span_weights(word, c, r1, r2)
                if lam is None:
                    continue
                actual_rhs = weighted_rhs(word, lam, c, r1, r2)
                predicted_rhs = c * master_rhs_formula(c, r1, r2, data)
                if actual_rhs != predicted_rhs and len(formula_mismatches) < 10:
                    formula_mismatches.append(
                        (wname(word), (c, r1, r2), actual_rhs,
                         predicted_rhs, data)
                    )
                ok, _ = check_farkas(word, lam, c, r1, r2)
                if (actual_rhs < 0) != ok and len(column_failures) < 10:
                    column_failures.append(
                        (wname(word), (c, r1, r2), actual_rhs, data)
                    )

                # Positive control: when the block contains an exit and the
                # exact certificate is valid, deleting one required B3 repair
                # must expose a negative group-3 column.
                if ok and data["I_S"] > 0:
                    labels = [
                        label for label in lam
                        if label.startswith("B3@")
                    ]
                    if labels:
                        broken = dict(lam)
                        del broken[labels[0]]
                        broken_ok, _ = check_farkas(
                            word, broken, c, r1, r2
                        )
                        if not broken_ok:
                            control_passes += 1
                checked += 1
    return checked, formula_mismatches, column_failures, control_passes


def main():
    max_len = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    params = [
        (F(12), F(11), F(11)),
        (F(12), F(10), F(8)),
        (F(12), F(11), F(6)),
        (F(6), F(5), F(4)),
        (F(9), F(5), F(2)),
    ]

    t1_word, s4_word, split_word = test_named_counterexamples()
    print("named T1 counterexample:", wname(t1_word))
    print("named S4 counterexample/repair:", wname(s4_word))
    print("named split-cost counterexample:", wname(split_word))

    checked, old_bad, new_bad = test_t1_characterization(max_len, params)
    print(
        f"T1 threaded cases checked: {checked}; "
        f"stated mismatches retained: {len(old_bad)}; "
        f"corrected mismatches: {len(new_bad)}"
    )
    for item in old_bad[:3]:
        print("  stated-T1 mismatch:", item)
    for item in new_bad[:3]:
        print("  corrected-T1 mismatch:", item)

    pcount, scount, position_bad = test_position_lemmas(max_len, params)
    print(
        f"position certificates: P4={pcount}, repaired-S4={scount}; "
        f"failures: {len(position_bad)}"
    )
    for item in position_bad[:3]:
        print("  position failure:", item)

    mcount, formula_bad, column_bad, controls = test_master_span(
        max_len, params
    )
    print(
        f"master spans checked: {mcount}; formula mismatches: "
        f"{len(formula_bad)}; column/sign mismatches: {len(column_bad)}; "
        f"broken-box controls passed: {controls}"
    )
    for item in formula_bad[:3]:
        print("  master formula mismatch:", item)
    for item in column_bad[:3]:
        print("  master column/sign mismatch:", item)

    assert old_bad, "The harness must detect the stated T1 defect."
    assert not new_bad
    assert not position_bad
    assert not formula_bad
    assert not column_bad
    assert controls > 0


if __name__ == "__main__":
    main()
