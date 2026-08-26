"""Exact adversarial gate for Q2-01--Q2-04.

This script is computational evidence, not an all-instance proof.  The
general proofs are in ``proofs/Msverify/K3/Q2/Foundation.lean``.

Checks:

1. all 16 source/terminal placements in the Q2-03 no-entry arithmetic;
2. the pointwise Q2-01/Q2-02 change-of-variables identities;
3. the terminal arithmetic of Q2-04 over a broad exact integer box;
4. every path/cut pair of the exact ``nu3-ferry`` positive-control
   instance, comparing the direct Hoffman inequality with the relief
   formula.
"""

from __future__ import annotations

import itertools
import pathlib
import sys


REPO_ROOT = pathlib.Path(__file__).resolve().parents[4]
LEGACY_CODE = REPO_ROOT / "experiments" / "legacy" / "code"
AUDIT_VERIFICATION = REPO_ROOT / "audits" / "2026-07-23" / "verification"
THIS_DIR = pathlib.Path(__file__).resolve().parent

sys.path.insert(0, str(LEGACY_CODE))
sys.path.insert(0, str(AUDIT_VERIFICATION))
sys.path.insert(0, str(THIS_DIR))

from e1 import make_chain  # noqa: E402
from fc_check import nlo_vec  # noqa: E402
from nu3 import build  # noqa: E402
from sstar import window_data  # noqa: E402


def all_paths(nodes, arcs, source, terminal):
    outgoing = {v: [] for v in nodes}
    for arc_id, (u, v) in enumerate(arcs):
        outgoing[u].append((arc_id, v))
    paths = []

    def visit(vertex, used):
        if vertex == terminal:
            paths.append(tuple(used))
            return
        for arc_id, nxt in outgoing[vertex]:
            visit(nxt, used + (arc_id,))

    visit(source, ())
    return paths


def check_placement_table():
    rows = []
    for source_in, t1_in, t2_in, t3_in in itertools.product((0, 1), repeat=4):
        balance = 2 * source_in - t1_in - t2_in
        possible_exits = tuple(k for k in range(5) if balance - k > 0)
        rows.append((source_in, t1_in, t2_in, t3_in, possible_exits))

        expected = ()
        if source_in and not t1_in and not t2_in:
            expected = (0, 1)
        elif source_in and (t1_in + t2_in == 1):
            expected = (0,)
        assert possible_exits == expected

    assert len(rows) == 16
    return rows


def check_pointwise_identities():
    checks = 0
    for lower in range(13):
        for path_use in (0, 1):
            residual = max(lower - path_use, 0)
            usable = path_use if lower >= 1 else 0
            assert residual == lower - usable
            checks += 1

    for arc_class in ("thin", "mid"):
        for path_use in (0, 1):
            upper = 1 - path_use if arc_class == "thin" else 1
            baseline_cap = 1
            thin_cost = path_use if arc_class == "thin" else 0
            assert upper == baseline_cap - thin_cost
            checks += 1
    return checks


def check_q2_04_arithmetic():
    checks = 0
    for source_in, t1_in, t2_in, t3_in in itertools.product((0, 1), repeat=4):
        residual_balance = 2 * source_in - t1_in - t2_in
        absorbed_balance = 3 * source_in - t1_in - t2_in - t3_in
        assert residual_balance == absorbed_balance - source_in + t3_in
        for thin_count in range(9):
            for mid_count in range(9):
                for lower_in in range(25):
                    carrier_cut = (
                        absorbed_balance + lower_in
                        <= thin_count + 2 * mid_count
                    )
                    if carrier_cut:
                        deficit = (
                            residual_balance
                            + lower_in
                            - thin_count
                            - mid_count
                        )
                        bound = mid_count + t3_in - source_in
                        assert deficit <= bound
                    checks += 1
    return checks


def check_ferry_all_paths_all_cuts():
    inst, x1, x2, x3 = build()
    d1, d2, d3 = inst.demands
    arc_count = len(inst.arcs)
    load = [x1[a] + x2[a] + x3[a] for a in range(arc_count)]
    chain = make_chain([d1, d2, d3], "floor")
    rounded, _upper, lower_window, _p1, _p2 = window_data(
        inst, chain, load, x1, x2
    )
    lower = nlo_vec(inst, chain, rounded, lower_window)

    nodes = tuple(inst.nodes)
    node_index = {v: i for i, v in enumerate(nodes)}
    indexed_arcs = tuple((node_index[u], node_index[v]) for u, v in inst.arcs)
    balance = {v: 0 for v in nodes}
    balance["s"], balance["t1"], balance["t2"] = 2, -1, -1

    paths = all_paths(nodes, inst.arcs, "s", "t3")
    comparisons = 0
    baseline_nonpositive_failures = 0

    for path in paths:
        path_set = set(path)
        for mask in range(1 << len(nodes)):
            inside = lambda idx: bool(mask >> idx & 1)
            balance_sum = sum(
                balance[v] for v in nodes if inside(node_index[v])
            )
            lower_in = 0
            residual_lower_in = 0
            thin_count = 0
            mid_count = 0
            direct_upper = 0
            usable_entries = 0
            thin_path_exits = 0
            finite_cap = True

            for arc_id, (u, v) in enumerate(indexed_arcs):
                exits = inside(u) and not inside(v)
                enters = inside(v) and not inside(u)
                used = int(arc_id in path_set)
                if enters:
                    lower_in += lower[arc_id]
                    residual_lower_in += max(lower[arc_id] - used, 0)
                    if lower[arc_id] >= 1:
                        usable_entries += used
                elif exits:
                    if load[arc_id] < d3:
                        thin_count += 1
                        direct_upper += 1 - used
                        thin_path_exits += used
                    elif load[arc_id] < d2:
                        mid_count += 1
                        direct_upper += 1
                    else:
                        finite_cap = False
                        break

            if not finite_cap:
                continue

            baseline = balance_sum + lower_in - thin_count - mid_count
            net_relief = usable_entries - thin_path_exits
            direct_ok = balance_sum + residual_lower_in <= direct_upper
            relief_ok = baseline <= net_relief
            assert direct_ok == relief_ok
            comparisons += 1

            if baseline <= 0 and not direct_ok:
                baseline_nonpositive_failures += 1

    return {
        "paths": len(paths),
        "comparisons": comparisons,
        "baseline_nonpositive_failures": baseline_nonpositive_failures,
    }


def main():
    rows = check_placement_table()
    pointwise = check_pointwise_identities()
    q2_04 = check_q2_04_arithmetic()
    ferry = check_ferry_all_paths_all_cuts()

    print("Q2 foundation exact gate PASS")
    print(f"  placement rows: {len(rows)} / 16")
    print(f"  pointwise identities: {pointwise}")
    print(f"  Q2-04 integer cases: {q2_04}")
    print(
        "  nu3-ferry path/cut comparisons: "
        f"{ferry['comparisons']} across {ferry['paths']} paths"
    )
    print(
        "  baseline-nonpositive fixed-path failures: "
        f"{ferry['baseline_nonpositive_failures']}"
    )
    print("  computational evidence only; general proof is Lean-verified")


if __name__ == "__main__":
    main()
