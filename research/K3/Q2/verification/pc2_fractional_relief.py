"""Test the original normalized third flow against every Q2 relief cut.

The candidate fractional selector is

    p(a) = x^3(a) / d3.

It is a unit ``s``--``t3`` flow and a convex combination of terminal-three
paths.  If it satisfied every relief inequality, Q2-09 would reduce to an
integrality question for the relief polyhedron.  A single exact violation
refutes only this candidate fractional selector, not Q2.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import random
from fractions import Fraction as F

import pc2_falsifier as q2


CERTIFICATE = (
    pathlib.Path(__file__).resolve().parents[1]
    / "certificates"
    / "normalized-third-relief-obstruction.json"
)


def fractional_relief_failure(inst, data: q2.Q2Data) -> dict | None:
    nodes = list(inst.nodes)
    c = data.chain[2]
    for mask in range(1 << len(nodes)):
        selected = {
            nodes[index]
            for index in range(len(nodes))
            if mask & (1 << index)
        }
        entries = [
            arc
            for arc, (tail, head) in enumerate(inst.arcs)
            if tail not in selected and head in selected
        ]
        exits = [
            arc
            for arc, (tail, head) in enumerate(inst.arcs)
            if tail in selected and head not in selected
        ]
        if any(data.total[arc] >= inst.demands[1] for arc in exits):
            continue

        balance = (
            2 * int(inst.source in selected)
            - int(inst.terminals[0] in selected)
            - int(inst.terminals[1] in selected)
        )
        deficit = (
            balance
            + sum(data.lower[arc] for arc in entries)
            - len(exits)
        )
        relief = (
            sum(
                data.commodity[2][arc] / c
                for arc in entries
                if data.lower[arc] >= 1
            )
            - sum(
                data.commodity[2][arc] / c
                for arc in exits
                if data.total[arc] < inst.demands[2]
            )
        )
        if F(deficit) > relief:
            return {
                "set": sorted(map(str, selected)),
                "entries": entries,
                "exits": exits,
                "deficit": deficit,
                "fractional_relief": str(relief),
                "entry_lower": [data.lower[arc] for arc in entries],
                "entry_x3": [
                    str(data.commodity[2][arc]) for arc in entries
                ],
                "exit_total": [str(data.total[arc]) for arc in exits],
                "exit_x3": [
                    str(data.commodity[2][arc]) for arc in exits
                ],
            }
    return None


def verify_stored_obstruction() -> tuple[
    object,
    q2.Q2Data,
    dict,
    tuple[tuple[int, ...], ...],
]:
    """Independently reconstruct the exact stored selector obstruction."""
    raw = json.loads(CERTIFICATE.read_text())
    inst, _stored_aggregate = q2.Instance.from_json(
        json.dumps(raw["instance"])
    )
    commodity = tuple(
        [F(value) for value in row]
        for row in raw["commodity"]
    )
    for commodity_id, values in enumerate(commodity):
        if not q2.exact_commodity_flow(
            inst, tuple(values), commodity_id
        ):
            raise AssertionError(
                f"invalid stored commodity flow {commodity_id}"
            )
    data = q2.q2_data(inst, commodity)
    failure = fractional_relief_failure(inst, data)
    if failure is None:
        raise AssertionError("stored normalized-third obstruction vanished")
    if (
        failure["deficit"] != raw["baseline_deficit"]
        or failure["fractional_relief"] != raw["normalized_third_relief"]
        or failure["entries"] != raw["entering_arcs"]
        or failure["exits"] != raw["exiting_arcs"]
    ):
        raise AssertionError("stored obstruction fields disagree")

    # The witness refutes only p=x3/d3.  Q2 itself remains feasible.
    exact, witness, _routings = q2.exact_exhaustive_decision(
        inst, data, max_routings=2_000_000
    )
    if exact is not True or witness is None:
        raise AssertionError(
            "stored selector obstruction unexpectedly refutes Q2"
        )
    return inst, data, failure, witness


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=20260725)
    parser.add_argument("--instances", type=int, default=40)
    parser.add_argument("--flows", type=int, default=3)
    parser.add_argument("--max-nodes", type=int, default=18)
    parser.add_argument(
        "--search-more",
        action="store_true",
        help="continue random search after checking the stored refutation",
    )
    args = parser.parse_args()

    inst_control, _data_control, failure_control, witness_control = (
        verify_stored_obstruction()
    )
    print(
        "exact stored obstruction verified: "
        f"{inst_control.name}; deficit={failure_control['deficit']}; "
        f"x3/d3 relief={failure_control['fractional_relief']}; "
        "unrestricted Q2 remains feasible; "
        f"path vectors={witness_control}"
    )
    if not args.search_more:
        return

    rng = random.Random(args.seed)
    cases = [
        case
        for case in q2.known_hard_instances()
        if len(case[0].nodes) <= args.max_nodes
    ]
    for inst in q2.random_instances(rng, args.instances):
        if len(inst.nodes) > args.max_nodes:
            continue
        for _ in range(args.flows):
            _weights, total, x1, x2 = q2.exact_flow(inst, rng)
            x3 = [
                total[arc] - x1[arc] - x2[arc]
                for arc in range(len(inst.arcs))
            ]
            cases.append((inst, (x1, x2, x3)))

    checked = 0
    for inst, commodity in cases:
        data = q2.q2_data(inst, commodity)
        failure = fractional_relief_failure(inst, data)
        checked += 1
        if failure is not None:
            print(json.dumps(
                {
                    "status": "normalized-third-flow-refuted",
                    "name": inst.name,
                    "failure": failure,
                    "instance_json": inst.to_json(),
                    "commodity": [
                        [str(value) for value in row]
                        for row in data.commodity
                    ],
                },
                sort_keys=True,
            ))
            raise SystemExit(1)

    print(
        f"normalized third flow survived {checked} exact flows; "
        "finite survival is evidence only"
    )


if __name__ == "__main__":
    main()
