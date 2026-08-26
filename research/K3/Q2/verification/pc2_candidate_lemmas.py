"""Falsification gates for prospective Q2-09 proof lemmas.

Nothing in this file is used as a theorem.  Each candidate is stated
literally and any failure is emitted with exact rational cut data.

Current candidates:

``ENTRY-COUNT``
    On every finite-cap cut ``S``, the baseline deficit is at most the
    number of lower-positive entering arcs.

If true, ENTRY-COUNT would prove feasibility of the path-independent
two-unit residual box with lower bound ``max(L-1, 0)``.  It would not by
itself prove Q2, because the arcs on which that residual leaves one lower
unit uncovered would still have to lie on one admissible ``s``--``t3``
path.

``SINGLE-CUT-MAX-RELIEF``
    For every finite-cap cut ``S``, some ``s``--``t3`` path (allowed to
    depend on ``S``) has relief at least the baseline deficit of ``S``.

This is strictly weaker than Q2-09, which requires one common path for
all cuts.  Even a proof of this candidate would leave the simultaneous
selection problem open.
"""

from __future__ import annotations

import argparse
import itertools
import json
import random
from fractions import Fraction as F

import pc2_falsifier as q2


def cut_data(inst, data: q2.Q2Data):
    """Yield the exact data of every finite-cap vertex subset."""
    nodes = list(inst.nodes)
    node_index = {vertex: index for index, vertex in enumerate(nodes)}
    indexed_arcs = [
        (node_index[tail], node_index[head])
        for tail, head in inst.arcs
    ]
    source_bit = 1 << node_index[inst.source]
    terminal_one_bit = 1 << node_index[inst.terminals[0]]
    terminal_two_bit = 1 << node_index[inst.terminals[1]]
    for mask in range(1 << len(nodes)):
        entries: list[int] = []
        exits: list[int] = []
        finite_cap = True
        thin_exits: list[int] = []
        mid_exits: list[int] = []
        for arc, (tail, head) in enumerate(indexed_arcs):
            tail_in = bool(mask & (1 << tail))
            head_in = bool(mask & (1 << head))
            if not tail_in and head_in:
                entries.append(arc)
            elif tail_in and not head_in:
                exits.append(arc)
                if data.total[arc] >= inst.demands[1]:
                    finite_cap = False
                    break
                if data.total[arc] < inst.demands[2]:
                    thin_exits.append(arc)
                else:
                    mid_exits.append(arc)
        if not finite_cap:
            continue
        balance = (
            2 * int(bool(mask & source_bit))
            - int(bool(mask & terminal_one_bit))
            - int(bool(mask & terminal_two_bit))
        )
        lower_sum = sum(data.lower[arc] for arc in entries)
        deficit = (
            balance + lower_sum - len(thin_exits) - len(mid_exits)
        )
        selected = {
            nodes[index]
            for index in range(len(nodes))
            if mask & (1 << index)
        }
        yield {
            "mask": mask,
            "set": selected,
            "entries": entries,
            "exits": exits,
            "thin_exits": thin_exits,
            "mid_exits": mid_exits,
            "balance": balance,
            "lower_sum": lower_sum,
            "deficit": deficit,
        }


def entry_count_failures(
    inst,
    data: q2.Q2Data,
    stop_after: int = 1,
) -> list[dict]:
    """Return exact finite-cap violations of ENTRY-COUNT."""
    failures: list[dict] = []
    for cut in cut_data(inst, data):
        entries = cut["entries"]
        positive_entries = sum(
            data.lower[arc] >= 1 for arc in entries
        )
        deficit = cut["deficit"]
        if deficit > positive_entries:
            failures.append(
                {
                    "name": inst.name,
                    "set": sorted(map(str, cut["set"])),
                    "entries": entries,
                    "exits": cut["exits"],
                    "entry_lower": [data.lower[arc] for arc in entries],
                    "exit_total": [
                        str(data.total[arc]) for arc in cut["exits"]
                    ],
                    "balance": cut["balance"],
                    "deficit": deficit,
                    "positive_entries": positive_entries,
                }
            )
            if len(failures) >= stop_after:
                return failures
    return failures


def single_cut_max_relief_failures(
    inst,
    data: q2.Q2Data,
    stop_after: int = 1,
) -> list[dict]:
    """Return exact violations of SINGLE-CUT-MAX-RELIEF."""
    path_vectors = [
        q2.path_tuple_to_vector(inst, path)
        for path in inst.paths()[2]
    ]
    failures: list[dict] = []
    for cut in cut_data(inst, data):
        entries = cut["entries"]
        thin_exits = cut["thin_exits"]
        path_reliefs = [
            sum(
                vector[arc]
                for arc in entries
                if data.lower[arc] >= 1
            )
            - sum(vector[arc] for arc in thin_exits)
            for vector in path_vectors
        ]
        maximum = max(path_reliefs)
        if cut["deficit"] > maximum:
            best_path = path_vectors[path_reliefs.index(maximum)]
            failures.append(
                {
                    "name": inst.name,
                    "set": sorted(map(str, cut["set"])),
                    "entries": entries,
                    "exits": cut["exits"],
                    "entry_lower": [data.lower[arc] for arc in entries],
                    "thin_exits": thin_exits,
                    "balance": cut["balance"],
                    "deficit": cut["deficit"],
                    "maximum_path_relief": maximum,
                    "best_path_arc_ids": [
                        arc
                        for arc, used in enumerate(best_path)
                        if used
                    ],
                    "terminal_three_path_count": len(path_vectors),
                }
            )
            if len(failures) >= stop_after:
                return failures
    return failures


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=20260725)
    parser.add_argument("--instances", type=int, default=40)
    parser.add_argument("--flows", type=int, default=3)
    parser.add_argument(
        "--max-nodes",
        type=int,
        default=18,
        help="skip exhaustive-cut instances above this vertex count",
    )
    parser.add_argument(
        "--skip-hard",
        action="store_true",
        help="skip the two exact deficit controls",
    )
    parser.add_argument(
        "--candidate",
        choices=("entry-count", "single-cut", "all"),
        default="all",
    )
    args = parser.parse_args()

    rng = random.Random(args.seed)
    tested_cuts = 0
    tested_flows = 0
    cases = [
        case
        for case in ([] if args.skip_hard else q2.known_hard_instances())
        if len(case[0].nodes) <= args.max_nodes
    ]
    for inst in q2.random_instances(rng, args.instances):
        if len(inst.nodes) > args.max_nodes:
            continue
        for _trial in range(args.flows):
            _weights, total, x1, x2 = q2.exact_flow(inst, rng)
            x3 = [
                total[arc] - x1[arc] - x2[arc]
                for arc in range(len(inst.arcs))
            ]
            cases.append((inst, (x1, x2, x3)))

    for inst, commodity in cases:
        data = q2.q2_data(inst, commodity)
        failures: list[dict] = []
        failed_candidate = ""
        if args.candidate in ("entry-count", "all"):
            failures = entry_count_failures(inst, data)
            failed_candidate = "ENTRY-COUNT"
        if not failures and args.candidate in ("single-cut", "all"):
            failures = single_cut_max_relief_failures(inst, data)
            failed_candidate = "SINGLE-CUT-MAX-RELIEF"
        tested_flows += 1
        tested_cuts += 1 << len(inst.nodes)
        if failures:
            print(json.dumps(
                {
                    "status": f"{failed_candidate}-refuted",
                    "failure": failures[0],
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
        f"{args.candidate} candidates survived "
        f"{tested_flows} exact flows and {tested_cuts} enumerated subsets"
    )
    print("finite survival is computational evidence, not a proof")


if __name__ == "__main__":
    main()
