"""Exact grouped ordered model for the PC1(d) crossing profile.

This is initially a falsifier/dual-decoding harness.  It deliberately
keeps only the universally available z-free fact at the designated
exit ``X*``.  Additional U3 z-free flags can only strengthen the model.

Exit letters:

* ``Xt``: ordinary thin exit, unit cap 1 and mass bound c;
* ``Xm``: ordinary mid exit, unit cap 2 and mass bound d2;
* ``X*``: the designated exit, unit cap 1, mass bound d2, and m3=0.

The source is outside the Hoffman witness in the only PC1 case not
already closed in MANUSCRIPT §12.  All terminal placements are accepted
here; restricting them is unnecessary for falsification.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction as F

import numpy as np
from scipy.optimize import linprog

from dual_scan import wname
from ordered_twoledger import check_farkas_general


ENTRIES = [
    ("I", 1, "A"),
    ("I", 2, "A"),
    ("I", 3, "A"),
    ("I", 1, "B"),
    ("I", 2, "B"),
    ("I", 0, "F"),
]
EXITS = [("O", "thin"), ("O", "mid"), ("O", "star")]
LETTERS = ENTRIES + EXITS


def placement_data(c, r1, r2, tin):
    d1, d2 = c + r1, c + r2
    i1, i2, i3 = (int(x) for x in tin)
    return {
        "D12": d1 + d2,
        "H12": d1 * i1 + d2 * i2,
        "H3": c * i3,
    }


def rows_exact_pc1d(word, c, r1, r2, tin):
    """Return inequality and equality rows for the PC1d relaxation."""
    d1, d2 = c + r1, c + r2
    pdata = placement_data(c, r1, r2, tin)
    D12 = pdata["D12"]
    rows = []
    for j, slot in enumerate(word):
        i12, i3 = 2 * j, 2 * j + 1
        rows.append((f"B12@{j}", {i12: F(1)}, D12))
        zbound = F(0) if slot == ("O", "star") else c
        rows.append((f"B3@{j}", {i3: F(1)}, zbound))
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
            bound = c if slot[1] == "thin" else d2
            rows.append(
                (f"XC@{j}", {i12: F(1), i3: F(1)}, bound)
            )

    K = len(word)
    for gi, supply, gname in ((0, D12, "12"), (1, c, "3")):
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
                rows.append((f"P{gname}i@{j}", coeffs, supply))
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
                rows.append((f"P{gname}o@{j}", coeffs, F(0)))

    equalities = []
    for gi, rhs, gname in (
        (0, pdata["H12"], "12"),
        (1, pdata["H3"], "3"),
    ):
        coeffs = {
            2 * j + gi: F(1) if slot[0] == "I" else F(-1)
            for j, slot in enumerate(word)
        }
        equalities.append((f"C{gname}", coeffs, rhs))
    return rows, equalities


def check_farkas_pc1d(word, inequalities, equalities, c, r1, r2, tin):
    rows, eqrows = rows_exact_pc1d(word, c, r1, r2, tin)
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
    return not bad and total < 0, total, bad


def weak_feasible(word, c, r1, r2, tin):
    """Float LP feasibility of the exact weak relaxation (evidence only)."""
    rows, eqrows = rows_exact_pc1d(word, c, r1, r2, tin)
    nvars = 2 * len(word)
    A = np.zeros((len(rows), nvars))
    b = np.zeros(len(rows))
    for row_index, (_, coeffs, rhs) in enumerate(rows):
        for col, value in coeffs.items():
            A[row_index, col] = float(value)
        b[row_index] = float(rhs)
    Aeq = np.zeros((len(eqrows), nvars))
    beq = np.zeros(len(eqrows))
    for row_index, (_, coeffs, rhs) in enumerate(eqrows):
        for col, value in coeffs.items():
            Aeq[row_index, col] = float(value)
        beq[row_index] = float(rhs)
    result = linprog(
        np.zeros(nvars),
        A_ub=A,
        b_ub=b,
        A_eq=Aeq,
        b_eq=beq,
        bounds=[(0, None)] * nvars,
        method="highs",
    )
    return result


def raw_balance(word):
    target = sum(
        slot[1] for slot in word if slot[0] == "I" and slot[1] > 0
    )
    units = sum(
        1 if slot[1] in ("thin", "star") else 2
        for slot in word
        if slot[0] == "O"
    )
    return target - units


def main():
    max_len = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    params = [
        (F(12), F(11), F(11)),
        (F(12), F(10), F(8)),
        (F(12), F(11), F(6)),
        (F(9), F(5), F(2)),
    ]
    tested = 0
    feasible = []
    for length in range(1, max_len + 1):
        for raw in itertools.product(LETTERS, repeat=length):
            word = list(raw)
            if sum(slot == ("O", "star") for slot in word) != 1:
                continue
            balance = raw_balance(word)
            for mask in range(8):
                tin = tuple(bool(mask & (1 << j)) for j in range(3))
                if balance < 1 + sum(tin):
                    continue
                for c, r1, r2 in params:
                    tested += 1
                    result = weak_feasible(word, c, r1, r2, tin)
                    if result.status == 0:
                        feasible.append(
                            (
                                wname(word),
                                tin,
                                (c, r1, r2),
                                balance,
                                result.x.tolist(),
                            )
                        )
                        print("FEASIBLE:", feasible[-1], flush=True)
                        if len(feasible) >= 20:
                            print(f"stopped after {tested} cases")
                            return
    print(
        f"checked {tested} violating PC1d cases through length {max_len}; "
        f"weak-feasible={len(feasible)}"
    )


if __name__ == "__main__":
    main()
