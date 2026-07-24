"""Exact gate for the Q2-04--Q2-08 deficit-bound audit.

This script performs no optimization and uses no floating point.

1. It rechecks the existing ``nu3-ferry`` flow, its deficit-two cut,
   and an explicit feasible (pi, nu) certificate for PC2.
2. It reads the rationalized deficit-three ordered certificate, verifies
   every ordered-model inequality (including strict rows), realizes it as
   a genuine three-commodity flow on a deterministic two-track DAG, and
   verifies the target cut has baseline deficit exactly three.

The deficit-three certificate refutes the universal bound ``v0 <= 2``.
It is one finite example and gives no unbounded-deficit family.
"""

from __future__ import annotations

import json
import pathlib
import sys
from fractions import Fraction as F

REPO_ROOT = pathlib.Path(__file__).resolve().parents[4]
LEGACY_CODE = REPO_ROOT / "experiments" / "legacy" / "code"
AUDIT_VERIFICATION = REPO_ROOT / "audits" / "2026-07-23" / "verification"
Q2_VERIFICATION = pathlib.Path(__file__).resolve().parent
CERTIFICATES = Q2_VERIFICATION.parent / "certificates"
sys.path.insert(0, str(LEGACY_CODE))
sys.path.insert(0, str(AUDIT_VERIFICATION))
sys.path.insert(0, str(Q2_VERIFICATION))

from e1 import make_chain  # noqa: E402
from fc_check import nlo_vec  # noqa: E402
from nu3 import build as build_ferry  # noqa: E402
from sstar import window_data  # noqa: E402
from usflow import Instance  # noqa: E402


def parse_fraction(value: str | int) -> F:
    return F(value)


def check_commodity_flow(inst, values, terminal, demand):
    """Check nonnegativity and every vertex conservation equation."""
    if any(value < 0 or value > demand for value in values):
        return False
    for vertex in inst.nodes:
        outflow = sum(
            values[a] for a, (tail, _) in enumerate(inst.arcs)
            if tail == vertex
        )
        inflow = sum(
            values[a] for a, (_, head) in enumerate(inst.arcs)
            if head == vertex
        )
        expected = (
            demand if vertex == inst.source
            else -demand if vertex == terminal
            else F(0)
        )
        if outflow - inflow != expected:
            return False
    return True


def lower_data(inst, flows):
    """Return total load, floor chain, window data, and exact lower counts."""
    x1, x2, x3 = flows
    total = [x1[a] + x2[a] + x3[a] for a in range(len(inst.arcs))]
    chain = make_chain(list(inst.demands), "floor")
    xp, _, ell, _, _ = window_data(inst, chain, total, x1, x2)
    nlo = nlo_vec(inst, chain, xp, ell)
    return total, chain, xp, ell, nlo


def all_paths(inst, source, target):
    outgoing = {vertex: [] for vertex in inst.nodes}
    for arc, (tail, head) in enumerate(inst.arcs):
        outgoing[tail].append((arc, head))
    paths = []

    def visit(vertex, path):
        if vertex == target:
            paths.append(path)
            return
        for arc, head in outgoing[vertex]:
            visit(head, path + [arc])

    visit(source, [])
    return paths


def fixed_path_clears_all_cuts(inst, total, nlo, path):
    """Exact Hoffman cut test for the fixed-path nu system."""
    d2, d3 = inst.demands[1], inst.demands[2]
    on_path = set(path)
    lower = [
        max(0, nlo[a] - (1 if a in on_path else 0))
        for a in range(len(inst.arcs))
    ]
    upper = []
    for arc, load in enumerate(total):
        if load < d3:
            upper.append(1 - (1 if arc in on_path else 0))
        elif load < d2:
            upper.append(1)
        else:
            upper.append(None)

    nodes = list(inst.nodes)
    index = {vertex: i for i, vertex in enumerate(nodes)}
    supply = {vertex: 0 for vertex in nodes}
    supply[inst.source] = 2
    supply[inst.terminals[0]] = -1
    supply[inst.terminals[1]] = -1

    for mask in range(1, (1 << len(nodes)) - 1):
        b_set = sum(
            supply[vertex]
            for vertex in nodes
            if mask >> index[vertex] & 1
        )
        lower_in = 0
        capacity_out = 0
        has_uncapped_exit = False
        for arc, (tail, head) in enumerate(inst.arcs):
            tail_in = mask >> index[tail] & 1
            head_in = mask >> index[head] & 1
            if tail_in and not head_in:
                if upper[arc] is None:
                    has_uncapped_exit = True
                    break
                capacity_out += upper[arc]
            elif head_in and not tail_in:
                lower_in += lower[arc]
        if not has_uncapped_exit and b_set + lower_in > capacity_out:
            return False
    return True


def validate_fixed_path_solution(inst, total, nlo, path, nu):
    """Directly validate one integral nu certificate for a fixed path."""
    on_path = set(path)
    lower = [
        max(0, nlo[a] - (1 if a in on_path else 0))
        for a in range(len(inst.arcs))
    ]
    upper = []
    for arc, load in enumerate(total):
        if load < inst.demands[2]:
            upper.append(1 - (1 if arc in on_path else 0))
        elif load < inst.demands[1]:
            upper.append(1)
        else:
            upper.append(None)
    if len(nu) != len(inst.arcs):
        return False
    for arc, value in enumerate(nu):
        if value < lower[arc]:
            return False
        if upper[arc] is not None and value > upper[arc]:
            return False

    supply = {vertex: 0 for vertex in inst.nodes}
    supply[inst.source] = 2
    supply[inst.terminals[0]] = -1
    supply[inst.terminals[1]] = -1
    for vertex in inst.nodes:
        divergence = sum(
            nu[a] for a, (tail, _) in enumerate(inst.arcs)
            if tail == vertex
        ) - sum(
            nu[a] for a, (_, head) in enumerate(inst.arcs)
            if head == vertex
        )
        if divergence != supply[vertex]:
            return False
    return True


def check_ferry():
    """Verify Q2-05 and Q2-06 on the existing ferry instance."""
    inst, x1, x2, x3 = build_ferry()
    rank = {vertex: index for index, vertex in enumerate(inst.nodes)}
    assert all(rank[tail] < rank[head] for tail, head in inst.arcs)
    flows = (x1, x2, x3)
    assert check_commodity_flow(inst, x1, "t1", F(9))
    assert check_commodity_flow(inst, x2, "t2", F(8))
    assert check_commodity_flow(inst, x3, "t3", F(5))
    total, chain, xp, ell, nlo = lower_data(inst, flows)
    assert chain == (F(5), F(5), F(5))

    target = {"v0", "v2", "v4", "v6", "t3"}
    supply = {vertex: 0 for vertex in inst.nodes}
    supply["s"], supply["t1"], supply["t2"] = 2, -1, -1
    b_set = sum(supply[vertex] for vertex in target)
    entering = [
        arc for arc, (tail, head) in enumerate(inst.arcs)
        if tail not in target and head in target
    ]
    exiting = [
        arc for arc, (tail, head) in enumerate(inst.arcs)
        if tail in target and head not in target
    ]
    assert entering == [0, 2, 4, 6]
    assert [nlo[a] for a in entering] == [3, 1, 1, 1]
    assert all(inst.demands[2] <= total[a] < inst.demands[1] for a in exiting)
    deficit = b_set + sum(nlo[a] for a in entering) - len(exiting)
    assert deficit == 2
    assert xp[0] == F(1945, 144)
    assert ell[0] == F(287, 144)

    paths = all_paths(inst, "s", "t3")
    good_paths = [
        path for path in paths
        if fixed_path_clears_all_cuts(inst, total, nlo, path)
    ]
    assert len(paths) == 4
    assert len(good_paths) == 3

    path = [8, 0, 1, 2, 3, 4, 5, 6, 15]
    nu = [2, 1, 0, 1, 0, 0, 0, 0, 2, 0, 0, 0,
          1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0]
    assert path in good_paths
    assert validate_fixed_path_solution(inst, total, nlo, path, nu)
    path1 = [8, 0, 1, 16]
    path2 = [8, 0, 12, 3, 19]
    assert path1 in all_paths(inst, inst.source, inst.terminals[0])
    assert path2 in all_paths(inst, inst.source, inst.terminals[1])
    assert all(
        nu[arc]
        == (1 if arc in path1 else 0) + (1 if arc in path2 else 0)
        for arc in range(len(inst.arcs))
    )
    tilde = [
        nu[arc] + (1 if arc in path else 0)
        for arc in range(len(inst.arcs))
    ]
    assert all(tilde[arc] >= nlo[arc] for arc in range(len(inst.arcs)))
    assert all(
        tilde[arc] <= 1
        for arc in range(len(inst.arcs))
        if total[arc] < inst.demands[2]
    )
    assert all(
        tilde[arc] <= 2
        for arc in range(len(inst.arcs))
        if inst.demands[2] <= total[arc] < inst.demands[1]
    )
    assert all(
        arc in path
        for arc in range(len(inst.arcs))
        if inst.demands[2] <= total[arc] < inst.demands[1]
        and tilde[arc] == 2
    )
    broken = list(nu)
    broken[8] = 1
    assert not validate_fixed_path_solution(inst, total, nlo, path, broken)

    return {
        "deficit": deficit,
        "path_count": len(paths),
        "good_path_count": len(good_paths),
    }


def ordered_violations(record, crossing):
    """Return every failed exact ordered-model constraint."""
    demands = tuple(parse_fraction(value) for value in record["demands"])
    d1, d2, d3 = demands
    c = d3
    rho1, rho2 = d1 - c, d2 - c
    sequence = [tuple(slot) for slot in record["sequence"]]
    branches = record["branches"]
    source_in = record["source_in_cut"]
    terminals_in = record["terminals_in_cut"]
    failures = []

    branch_index = 0
    for slot_index, ((kind, parameter), values) in enumerate(
        zip(sequence, crossing, strict=True)
    ):
        x1, x2, x3 = values
        for commodity, (value, demand) in enumerate(
            zip(values, demands, strict=True), start=1
        ):
            if not 0 <= value <= demand:
                failures.append(f"slot {slot_index}: commodity {commodity} box")
        if kind == "I":
            t = int(parameter)
            if t >= 1:
                branch = branches[branch_index]
                branch_index += 1
                if branch == "A":
                    if not rho1 * x1 / d1 + rho2 * x2 / d2 >= rho1:
                        failures.append(f"slot {slot_index}: A row")
                    if not x1 + x2 + x3 > t * c + rho1:
                        failures.append(f"slot {slot_index}: A mass")
                elif branch == "B":
                    if not c * x1 / d1 + c * x2 / d2 + x3 > t * c:
                        failures.append(f"slot {slot_index}: B row")
                else:
                    failures.append(f"slot {slot_index}: unknown branch")
        elif kind == "O":
            if parameter not in {"thin", "mid"}:
                failures.append(f"slot {slot_index}: unknown exit class")
                continue
            limit = c if parameter == "thin" else d2
            if not x1 + x2 + x3 < limit:
                failures.append(f"slot {slot_index}: exit class")
        else:
            failures.append(f"slot {slot_index}: unknown crossing kind")

    if branch_index != len(branches):
        failures.append("branch list length")

    for commodity, demand in enumerate(demands):
        initial_outside = F(0) if source_in else demand
        for slot_index, (kind, _) in enumerate(sequence):
            if kind == "I":
                entered = sum(
                    crossing[j][commodity]
                    for j in range(slot_index + 1)
                    if sequence[j][0] == "I"
                )
                exited = sum(
                    crossing[j][commodity]
                    for j in range(slot_index)
                    if sequence[j][0] == "O"
                )
                if entered - exited > initial_outside:
                    failures.append(
                        f"slot {slot_index}: commodity {commodity + 1} entry prefix"
                    )
            else:
                exited = sum(
                    crossing[j][commodity]
                    for j in range(slot_index + 1)
                    if sequence[j][0] == "O"
                )
                entered = sum(
                    crossing[j][commodity]
                    for j in range(slot_index)
                    if sequence[j][0] == "I"
                )
                if exited - entered > demand - initial_outside:
                    failures.append(
                        f"slot {slot_index}: commodity {commodity + 1} exit prefix"
                    )
        net = sum(
            crossing[j][commodity]
            * (1 if sequence[j][0] == "I" else -1)
            for j in range(len(sequence))
        )
        expected = (
            -demand * (0 if terminals_in[commodity] else 1)
            if source_in
            else demand * (1 if terminals_in[commodity] else 0)
        )
        if net != expected:
            failures.append(f"commodity {commodity + 1}: crossing conservation")
    return failures


def build_two_track(record, crossing):
    """Realize an ordered crossing word as a layered two-track DAG."""
    sequence = [tuple(slot) for slot in record["sequence"]]
    demands = tuple(parse_fraction(value) for value in record["demands"])
    count = len(sequence)
    outside = [f"o{j}" for j in range(count + 1)]
    inside = [f"i{j}" for j in range(count + 1)]
    terminals = ["t1", "t2", "t3"]
    nodes = outside + inside + terminals
    arcs = []
    flows = [[], [], []]
    crossing_arcs = []

    def add_arc(tail, head, values):
        arc = len(arcs)
        arcs.append((tail, head))
        for commodity in range(3):
            flows[commodity].append(F(values[commodity]))
        return arc

    outside_stock = list(demands)
    inside_stock = [F(0), F(0), F(0)]
    for index, ((kind, _), values) in enumerate(
        zip(sequence, crossing, strict=True)
    ):
        if kind == "I":
            assert all(values[i] <= outside_stock[i] for i in range(3))
            crossing_arcs.append(
                add_arc(outside[index], inside[index + 1], values)
            )
            add_arc(
                outside[index],
                outside[index + 1],
                [outside_stock[i] - values[i] for i in range(3)],
            )
            add_arc(inside[index], inside[index + 1], inside_stock)
            outside_stock = [
                outside_stock[i] - values[i] for i in range(3)
            ]
            inside_stock = [inside_stock[i] + values[i] for i in range(3)]
        else:
            assert all(values[i] <= inside_stock[i] for i in range(3))
            crossing_arcs.append(
                add_arc(inside[index], outside[index + 1], values)
            )
            add_arc(
                inside[index],
                inside[index + 1],
                [inside_stock[i] - values[i] for i in range(3)],
            )
            add_arc(outside[index], outside[index + 1], outside_stock)
            inside_stock = [inside_stock[i] - values[i] for i in range(3)]
            outside_stock = [
                outside_stock[i] + values[i] for i in range(3)
            ]

    assert outside_stock == [F(0), F(0), F(0)]
    assert inside_stock == list(demands)
    for commodity, terminal in enumerate(terminals):
        values = [F(0), F(0), F(0)]
        values[commodity] = demands[commodity]
        add_arc(inside[count], terminal, values)

    inst = Instance(
        nodes=nodes,
        arcs=arcs,
        source=outside[0],
        terminals=terminals,
        demands=list(demands),
        name=record["instance"],
    )
    target = set(inside + terminals)
    return inst, tuple(flows), crossing_arcs, target


def check_deficit_three():
    """Verify the exact ordered and flow-level Q2-07 counterexample."""
    certificate = CERTIFICATES / "nu3-deficit3-flow.jsonl"
    with certificate.open() as handle:
        record = json.loads(handle.readline())
        assert not handle.read().strip()
    assert record["q"] == record["m"] == 1
    crossing = [
        tuple(parse_fraction(value) for value in row)
        for row in record["crossing_flow"]
    ]
    assert not ordered_violations(record, crossing)
    corrupted = list(crossing)
    corrupted[0] = (F(0), F(0), F(1))
    assert ordered_violations(record, corrupted)

    inst, flows, crossing_arcs, target = build_two_track(record, crossing)
    layer_count = len(record["sequence"])
    rank = {
        vertex: (
            int(vertex[1:])
            if vertex[0] in {"o", "i"}
            else layer_count + 1
        )
        for vertex in inst.nodes
    }
    assert all(rank[tail] < rank[head] for tail, head in inst.arcs)
    for commodity, terminal in enumerate(inst.terminals):
        assert check_commodity_flow(
            inst, flows[commodity], terminal, inst.demands[commodity]
        )
    total, chain, _, _, nlo = lower_data(inst, flows)
    assert chain == tuple(parse_fraction(value) for value in record["chain"])

    sequence = [tuple(slot) for slot in record["sequence"]]
    entering = [
        arc for slot, arc in zip(sequence, crossing_arcs, strict=True)
        if slot[0] == "I"
    ]
    exiting = [
        arc for slot, arc in zip(sequence, crossing_arcs, strict=True)
        if slot[0] == "O"
    ]
    actual_entering = [
        arc for arc, (tail, head) in enumerate(inst.arcs)
        if tail not in target and head in target
    ]
    actual_exiting = [
        arc for arc, (tail, head) in enumerate(inst.arcs)
        if tail in target and head not in target
    ]
    assert actual_entering == entering
    assert actual_exiting == exiting
    assert [nlo[arc] for arc in entering] == record["entering_nlo"]
    assert all(
        inst.demands[2] <= total[arc] < inst.demands[1]
        for arc in exiting
    )
    assert not [
        arc for arc, (tail, head) in enumerate(inst.arcs)
        if tail in target and head not in target
        and total[arc] >= inst.demands[1]
    ]

    supply = {vertex: 0 for vertex in inst.nodes}
    supply[inst.source], supply["t1"], supply["t2"] = 2, -1, -1
    b_set = sum(supply[vertex] for vertex in target)
    deficit = b_set + sum(nlo[arc] for arc in entering) - len(exiting)
    assert b_set == record["b_of_cut"] == -2
    assert deficit == record["v0"] == 3
    return {
        "vertices": len(inst.nodes),
        "arcs": len(inst.arcs),
        "entering_nlo": [nlo[arc] for arc in entering],
        "mid_exits": len(exiting),
        "deficit": deficit,
    }


def main():
    ferry = check_ferry()
    deficit_three = check_deficit_three()
    print(
        "Q2 exact gate PASS: "
        f"ferry v0={ferry['deficit']}, "
        f"PC2 good paths={ferry['good_path_count']}/{ferry['path_count']}; "
        f"deficit-three realization={deficit_three['vertices']} vertices/"
        f"{deficit_three['arcs']} arcs, entering nlo="
        f"{deficit_three['entering_nlo']}, mid exits="
        f"{deficit_three['mid_exits']}, v0={deficit_three['deficit']}."
    )
    print(
        "Scope: the exact v0=3 witness refutes uniform bounds 1 and 2; "
        "it does not prove that deficits are unbounded."
    )


if __name__ == "__main__":
    main()
