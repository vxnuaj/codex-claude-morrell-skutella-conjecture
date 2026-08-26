# /// script
# requires-python = ">=3.13"
# dependencies = [
#   "highspy>=1.11",
#   "numpy>=2.2",
#   "scipy>=1.15",
#   "z3-solver>=4.15.3.0",
# ]
# ///
"""Exact fixed-graph counterexample search for Q2-09.

For a fixed finite DAG, commodity path weights are rational variables.
For every possible labelled path triple, the script asserts the exact
disjunction saying that this triple violates at least one Q2 row.
All constraints are quantifier-free linear rational arithmetic:

* the nonlinear lower-window expression is replaced by the proved exact
  identity ``x' + ell = max(x', total - rho1)``;
* a routing fails the lower row iff either linear branch is strictly too
  large;
* a routing fails a sharing row iff its selected paths share the arc and
  the corresponding exact total-load threshold is strict.

Consequently ``sat`` yields an exact rational Q2 counterexample on that
graph.  The model is independently reconstructed with ``Fraction`` and
every path triple is enumerated through ``pc2_falsifier.py``.  ``unsat``
certifies only the chosen finite graph/path system, not Q2 in general.
"""

from __future__ import annotations

import argparse
import itertools
import random
from fractions import Fraction as F

import z3

import pc2_adversary
import pc2_falsifier as q2
from usflow import Instance


def z3_fraction(value: F) -> z3.RatNumRef:
    """Embed a Python Fraction as an exact Z3 rational."""
    return z3.Q(value.numerator, value.denominator)


def model_fraction(model: z3.ModelRef, value: z3.ArithRef) -> F:
    """Read a linear-rational model value without decimal conversion."""
    exact = model.eval(value, model_completion=True)
    if not z3.is_rational_value(exact):
        raise TypeError(f"expected rational model value, got {exact}")
    return F(exact.numerator_as_long(), exact.denominator_as_long())


def exact_counterexample_formula(
    inst: Instance,
    restrict_terminal_three_support: bool = False,
) -> tuple[
    z3.Solver,
    list[list[z3.ArithRef]],
    int,
]:
    """Build the exact existential negation of Q2 on ``inst``."""
    paths = inst.paths()
    arc_count = len(inst.arcs)
    weights = [
        [
            z3.Real(f"w_{commodity}_{path_id}")
            for path_id in range(len(path_list))
        ]
        for commodity, path_list in enumerate(paths)
    ]
    solver = z3.Solver()

    for commodity, row in enumerate(weights):
        solver.add(*(weight >= 0 for weight in row))
        solver.add(z3.Sum(row) == z3_fraction(inst.demands[commodity]))

    arc_flow: list[list[z3.ArithRef]] = [
        [z3.RealVal(0) for _ in range(arc_count)]
        for _ in range(3)
    ]
    path_vectors: list[list[tuple[int, ...]]] = []
    for commodity, path_list in enumerate(paths):
        vectors: list[tuple[int, ...]] = []
        for path_id, path in enumerate(path_list):
            vector = q2.path_tuple_to_vector(inst, path)
            vectors.append(vector)
            for arc in path:
                arc_flow[commodity][arc] = (
                    arc_flow[commodity][arc] + weights[commodity][path_id]
                )
        path_vectors.append(vectors)

    d1, d2, c = inst.demands
    rho1 = d1 - c
    total = [
        z3.Sum(*(arc_flow[i][arc] for i in range(3)))
        for arc in range(arc_count)
    ]
    rounded = [
        z3_fraction(c / d1) * arc_flow[0][arc]
        + z3_fraction(c / d2) * arc_flow[1][arc]
        + arc_flow[2][arc]
        for arc in range(arc_count)
    ]

    routing_count = 0
    for routing in itertools.product(*path_vectors):
        routing_count += 1
        failures: list[z3.BoolRef] = []
        if restrict_terminal_three_support:
            failures.extend(
                arc_flow[2][arc] == 0
                for arc in range(arc_count)
                if routing[2][arc] == 1
            )
        for arc in range(arc_count):
            p1, p2, p3 = (routing[i][arc] for i in range(3))
            multiplicity = p1 + p2 + p3
            threshold = z3_fraction(c * (multiplicity + 1))

            # Exact two-branch lower-window failure.
            failures.append(rounded[arc] > threshold)
            failures.append(
                total[arc] - z3_fraction(rho1) > threshold
            )

            if p1 and p2:
                failures.append(total[arc] < z3_fraction(d2))
            if p3 and (p1 or p2):
                failures.append(total[arc] < z3_fraction(c))

        # The routing must fail somewhere.  Empty path lists were already
        # rejected by Instance.paths(), so this disjunction is nonempty.
        solver.add(z3.Or(*failures))

    return solver, weights, routing_count


def solve_graph(
    inst: Instance,
    timeout_seconds: float,
    random_seed: int,
    restrict_terminal_three_support: bool = False,
) -> dict:
    """Solve and independently validate one exact fixed-graph formula."""
    solver, weights, routing_count = exact_counterexample_formula(
        inst,
        restrict_terminal_three_support,
    )
    solver.set(timeout=max(1, round(timeout_seconds * 1000)))
    solver.set(random_seed=random_seed)
    status = solver.check()

    result = {
        "name": inst.name,
        "vertices": len(inst.nodes),
        "arcs": len(inst.arcs),
        "paths": [len(row) for row in inst.paths()],
        "routings": routing_count,
        "smt_status": str(status),
    }
    if status == z3.unsat:
        result["status"] = "holds-on-fixed-graph"
        return result
    if status == z3.unknown:
        result["status"] = "inconclusive"
        result["reason"] = solver.reason_unknown()
        return result

    model = solver.model()
    exact_weights = [
        [model_fraction(model, weight) for weight in row]
        for row in weights
    ]
    commodity = q2.exact_flow_from_weights(inst, exact_weights)
    data = q2.q2_data(inst, commodity)
    exact, witness, checked_routings = q2.exact_exhaustive_decision(
        inst,
        data,
        max_routings=routing_count,
        restrict_terminal_three_support=restrict_terminal_three_support,
    )
    if checked_routings != routing_count:
        raise AssertionError(
            f"routing count mismatch: SMT={routing_count}, "
            f"checker={checked_routings}"
        )
    if exact is not False or witness is not None:
        raise AssertionError(
            "SMT model did not survive independent Fraction enumeration"
        )

    result.update(
        {
            "status": (
                "exact-support-obstruction"
                if restrict_terminal_three_support
                else "exact-counterexample"
            ),
            "weights": [
                [str(value) for value in row] for row in exact_weights
            ],
            "commodity": [
                [str(value) for value in row] for row in data.commodity
            ],
            "instance_json": inst.to_json(),
        }
    )
    return result


def random_design_suite(
    seed: int,
    count: int,
    max_routings: int,
) -> list[Instance]:
    """Generate ordered pair/triple-sharing gadgets with bounded path count."""
    rng = random.Random(seed)
    atoms = (
        frozenset({0, 1}),
        frozenset({0, 2}),
        frozenset({1, 2}),
        frozenset({0, 1, 2}),
    )
    demands = [tuple(F(value) for value in row) for row in q2.DEMANDS]
    suite: list[Instance] = []
    seen: set[tuple[frozenset[int], ...]] = set()
    attempts = 0
    while len(suite) < count and attempts < 100 * max(count, 1):
        attempts += 1
        length = rng.randint(3, 8)
        word = tuple(rng.choice(atoms) for _ in range(length))
        if word in seen:
            continue
        seen.add(word)
        inst = q2.gen.design_gadget(
            list(word),
            rng.choice(demands),
            name="q2-smt-design-"
            + "-".join("".join(str(i + 1) for i in sorted(atom))
                       for atom in word),
        )
        try:
            routing_count = inst.n_routings()
        except RuntimeError:
            continue
        if routing_count <= max_routings:
            suite.append(inst)
    return suite


def path_built_suite(
    seed: int,
    count: int,
    max_routings: int,
) -> list[Instance]:
    """Generate non-series-like unions of random commodity paths."""
    rng = random.Random(seed)
    demands = [tuple(F(value) for value in row) for row in q2.DEMANDS]
    suite: list[Instance] = []
    attempts = 0
    while len(suite) < count and attempts < 200 * max(count, 1):
        attempts += 1
        inst = q2.gen.path_built_instance(
            rng,
            n_inner=rng.randint(4, 10),
            k=3,
            paths_per_commodity=rng.randint(2, 4),
            path_len=(2, 7),
            demands=rng.choice(demands),
            name=f"q2-smt-pathbuilt-{attempts}",
        )
        if inst is None or len(set(inst.terminals)) < 3:
            continue
        try:
            routing_count = inst.n_routings()
        except RuntimeError:
            continue
        if 2 <= routing_count <= max_routings:
            suite.append(inst)
    return suite


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=20260725)
    parser.add_argument("--graphs", type=int, default=20)
    parser.add_argument("--timeout", type=float, default=60.0)
    parser.add_argument("--max-routings", type=int, default=20_000)
    parser.add_argument(
        "--restrict-terminal-three-support",
        action="store_true",
    )
    parser.add_argument(
        "--suite",
        choices=("standard", "design", "pathbuilt"),
        default="standard",
    )
    args = parser.parse_args()

    if args.suite == "standard":
        suite = pc2_adversary.graph_suite(args.seed, args.graphs)
    elif args.suite == "design":
        suite = random_design_suite(
            args.seed,
            args.graphs,
            args.max_routings,
        )
    else:
        suite = path_built_suite(
            args.seed,
            args.graphs,
            args.max_routings,
        )

    counts: dict[str, int] = {}
    for index, inst in enumerate(suite):
        routing_count = inst.n_routings()
        if routing_count > args.max_routings:
            result = {
                "name": inst.name,
                "status": "skipped-routing-limit",
                "routings": routing_count,
            }
        else:
            result = solve_graph(
                inst,
                args.timeout,
                args.seed + index,
                args.restrict_terminal_three_support,
            )
        status = result["status"]
        counts[status] = counts.get(status, 0) + 1
        print(
            f"[{index + 1}/{len(suite)}] {result}",
            flush=True,
        )
        if status in {"exact-counterexample", "exact-support-obstruction"}:
            raise SystemExit(1)

    print(f"Q2 exact SMT fixed-graph summary: {counts}")
    print(
        "finite fixed-graph certifications are computational evidence, "
        "not a proof of Q2-09"
    )
    if any(
        status not in {"holds-on-fixed-graph", "skipped-routing-limit"}
        for status in counts
    ):
        raise SystemExit(2)


if __name__ == "__main__":
    main()
