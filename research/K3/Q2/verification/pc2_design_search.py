"""Systematic shared-arc topology search for Q2-09.

The search enumerates ordered words over the three pair labels and the
triple label.  ``gen.design_gadget`` turns a word into a DAG in which each
labelled shared arc can be reached by exactly the named commodities (subject
to the gadget's documented mixed continuations).  For every graph, the
shared-pattern adversary optimizes over *all* fractional path weights and
requires every integral path triple to fail.

This is a topology falsifier, not a proof.  Only an exact rational candidate
surviving enumeration of every path triple is a Q2-09 counterexample.
"""

from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as F

import pc2_falsifier as q2
from pc2_pattern_adversary import PatternAdversary


LABELS = (
    frozenset((0, 1)),
    frozenset((0, 2)),
    frozenset((1, 2)),
    frozenset((0, 1, 2)),
)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--length", type=int, default=4)
    parser.add_argument("--demands", default="9,8,5")
    parser.add_argument("--shard-index", type=int, default=0)
    parser.add_argument("--shard-count", type=int, default=1)
    parser.add_argument("--time-limit", type=float, default=20.0)
    parser.add_argument("--max-routings", type=int, default=50_000)
    parser.add_argument("--exact-limit", type=int, default=2_000_000)
    parser.add_argument("--denominator", type=int, default=1_000_000)
    args = parser.parse_args()

    if args.length <= 0:
        raise ValueError("length must be positive")
    if (
        args.shard_count <= 0
        or not 0 <= args.shard_index < args.shard_count
    ):
        raise ValueError("require 0 <= shard-index < shard-count")
    demand_values = tuple(F(value) for value in args.demands.split(","))
    if len(demand_values) != 3:
        raise ValueError("demands must contain three comma-separated values")

    counts: dict[str, int] = {}
    tested = 0
    for word_index, word in enumerate(
        itertools.product(range(len(LABELS)), repeat=args.length)
    ):
        if word_index % args.shard_count != args.shard_index:
            continue
        subsets = [LABELS[index] for index in word]
        inst = q2.gen.design_gadget(
            subsets,
            demand_values,
            name=f"q2-word-{''.join(str(index) for index in word)}",
        )
        adversary = PatternAdversary(inst)
        result = adversary.solve(args.time_limit, args.max_routings)
        result = adversary.certify(
            result,
            args.denominator,
            args.exact_limit,
            args.time_limit,
        )
        status = result["status"]
        counts[status] = counts.get(status, 0) + 1
        tested += 1
        if status != "holds-on-graph":
            printable = {
                key: value
                for key, value in result.items()
                if key not in {"weights", "commodity"}
            }
            print(
                f"{inst.name}: {json.dumps(printable, sort_keys=True)}",
                flush=True,
            )
        if status == "exact-counterexample":
            print(json.dumps(result, sort_keys=True))
            raise SystemExit(1)

    print(
        "Q2 design search: "
        f"length={args.length}; demands={demand_values}; "
        f"shard={args.shard_index}/{args.shard_count}; "
        f"tested={tested}; statuses={counts}"
    )
    print(
        "computational evidence only unless an exact counterexample is emitted"
    )
    if any(status != "holds-on-graph" for status in counts):
        raise SystemExit(2)


if __name__ == "__main__":
    main()
