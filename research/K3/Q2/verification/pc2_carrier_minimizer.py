"""Exact finite gate for a fixed-carrier Q2-09 selector.

For a CAP-M1 carrier ``N``, the fixed-carrier red lower bound is one
exactly on mid arcs with ``N(a) = 2``.  Thus

    sum_a labelLower(N, a)

is the number of doubled mid arcs.  This script tests the candidate:

    some CAP-M1 carrier minimizing that number is t3-labelable.

All carriers and all path decompositions are enumerated in exact
integer/Fraction arithmetic when the routing product is within the
declared limit.  A labelable carrier is recognized only after an exact
Q2 witness check.

The stored positive-support tie obstruction independently refutes the
stronger claim that every minimizer is labelable: it has seven minimum
carriers, six labelable and one not, and every graph arc has positive
aggregate flow.

The second stored positive-support obstruction refutes another tempting
shortcut: minimizing the full pointwise L1 distance from ``p3`` to the
red box does not make every minimizer labelable.  It has twenty distance
minimizers, eighteen labelable and two not.  All of its minimum-doubled-
mid carriers are labelable, so it does not refute the primary
``Phi``-then-overlap selector.

The third stored positive-support obstruction refutes nearest normalized
aggregate load even as an existential selector: its unique carrier
minimizing the pointwise L1 distance from
``nstar = x1/d1 + x2/d2 + x3/d3`` is not labelable, while all of its
minimum-doubled-mid carriers are labelable and unrestricted Q2 is
feasible.

Finite survival is evidence only.  It does not prove the selector or
Q2-09.
"""

from __future__ import annotations

import argparse
import itertools
import json
import pathlib
import random
from fractions import Fraction as F

import pc2_falsifier as q2
import pc2_residual_completion as residual


CERTIFICATE = (
    pathlib.Path(__file__).resolve().parents[1]
    / "certificates"
    / "minimum-doubled-mid-tie-obstruction.json"
)
DISTANCE_CERTIFICATE = (
    pathlib.Path(__file__).resolve().parents[1]
    / "certificates"
    / "minimum-red-box-distance-tie-obstruction.json"
)
NSTAR_CERTIFICATE = (
    pathlib.Path(__file__).resolve().parents[1]
    / "certificates"
    / "nearest-normalized-aggregate-obstruction.json"
)


def carrier_census(
    inst,
    commodity,
    routing_limit: int,
):
    """Enumerate distinct CAP carriers and their Q2 labelability."""
    data = q2.q2_data(inst, commodity)
    path_lists = inst.paths()
    routing_count = 1
    for row in path_lists:
        routing_count *= len(row)
    if routing_count > routing_limit:
        return None, routing_count

    vectors = [
        [q2.path_tuple_to_vector(inst, path) for path in row]
        for row in path_lists
    ]
    carriers = {}
    for routing in itertools.product(*vectors):
        carrier = tuple(
            sum(routing[commodity_id][arc] for commodity_id in range(3))
            for arc in range(len(inst.arcs))
        )
        if any(
            carrier[arc] < data.lower[arc]
            for arc in range(len(inst.arcs))
        ):
            continue
        if any(
            data.total[arc] < inst.demands[2] and carrier[arc] > 1
            for arc in range(len(inst.arcs))
        ):
            continue
        if any(
            data.total[arc] < inst.demands[1] and carrier[arc] > 2
            for arc in range(len(inst.arcs))
        ):
            continue

        q2_ok, _reason = q2.exact_witness_check(inst, data, routing)
        doubled_mid = frozenset(
            arc
            for arc in range(len(inst.arcs))
            if inst.demands[2] <= data.total[arc] < inst.demands[1]
            and carrier[arc] == 2
        )
        current = carriers.get(carrier)
        if current is None:
            carriers[carrier] = (
                len(doubled_mid),
                q2_ok,
                doubled_mid,
                routing,
            )
        elif q2_ok and not current[1]:
            carriers[carrier] = (
                current[0],
                True,
                current[2],
                routing,
            )
    return carriers, routing_count


def third_support_score(carrier, commodity) -> F:
    """Original commodity-three mass on the positive carrier support."""
    return sum(
        commodity[2][arc]
        for arc, value in enumerate(carrier)
        if value > 0
    )


def third_red_box_overlap_score(inst, data, carrier, commodity) -> F:
    """p3 mass on support, counted again on every doubled mid arc.

    At fixed doubled-mid count, maximizing this quantity is exactly
    minimizing the pointwise L1 distance from ``p3 = x3 / d3`` to the
    fixed-carrier red box.  The omitted factor ``1 / d3`` is positive
    and common to every carrier.
    """
    return third_support_score(carrier, commodity) + sum(
        commodity[2][arc]
        for arc, value in enumerate(carrier)
        if (
            value == 2
            and inst.demands[2] <= data.total[arc] < inst.demands[1]
        )
    )


def normalized_aggregate_l1_distance(inst, carrier, commodity) -> F:
    """Pointwise L1 distance from a carrier to p1 + p2 + p3."""
    return sum(
        abs(
            F(value)
            - sum(
                commodity[commodity_id][arc]
                / inst.demands[commodity_id]
                for commodity_id in range(3)
            )
        )
        for arc, value in enumerate(carrier)
    )


def exact_cases(
    seed: int,
    instance_count: int,
    flows_per_instance: int,
    stress: bool,
):
    """Build the deterministic positive controls and optional campaign."""
    cases = list(q2.known_hard_instances())
    cases.append(residual.minimum_deficiency_tie_obstruction())
    cases.append(minimum_doubled_mid_tie_obstruction())
    cases.append(minimum_red_box_distance_tie_obstruction())
    cases.append(nearest_normalized_aggregate_obstruction())
    if not stress:
        return cases

    rng = random.Random(seed)
    for inst in q2.random_instances(rng, instance_count):
        for _ in range(flows_per_instance):
            _weights, total, x1, x2 = q2.exact_flow(inst, rng)
            x3 = [
                total[arc] - x1[arc] - x2[arc]
                for arc in range(len(inst.arcs))
            ]
            cases.append((inst, (x1, x2, x3)))
    return cases


def minimum_doubled_mid_tie_obstruction():
    """Load the exact obstruction to every minimizer being labelable."""
    raw = json.loads(CERTIFICATE.read_text())
    inst, _aggregate = q2.Instance.from_json(
        json.dumps(raw["instance"])
    )
    commodity = tuple(
        [F(value) for value in row]
        for row in raw["commodity"]
    )
    return inst, commodity


def minimum_red_box_distance_tie_obstruction():
    """Load the obstruction to every full-distance minimizer working."""
    raw = json.loads(DISTANCE_CERTIFICATE.read_text())
    inst, _aggregate = q2.Instance.from_json(
        json.dumps(raw["instance"])
    )
    commodity = tuple(
        [F(value) for value in row]
        for row in raw["commodity"]
    )
    return inst, commodity


def nearest_normalized_aggregate_obstruction():
    """Load the obstruction to the nearest-normalized-aggregate rule."""
    raw = json.loads(NSTAR_CERTIFICATE.read_text())
    inst, _aggregate = q2.Instance.from_json(
        json.dumps(raw["instance"])
    )
    commodity = tuple(
        [F(value) for value in row]
        for row in raw["commodity"]
    )
    return inst, commodity


def verify_minimum_doubled_mid_tie() -> None:
    """Reconstruct and exhaustively validate the stored tie obstruction."""
    raw = json.loads(CERTIFICATE.read_text())
    inst, commodity = minimum_doubled_mid_tie_obstruction()
    for commodity_id, flow in enumerate(commodity):
        if not q2.exact_commodity_flow(
            inst, tuple(flow), commodity_id
        ):
            raise AssertionError(
                f"invalid stored commodity {commodity_id}"
            )
    data = q2.q2_data(inst, commodity)
    if raw["positive_aggregate_support"] is not True:
        raise AssertionError("certificate does not claim positive support")
    if any(total <= 0 for total in data.total):
        raise AssertionError("stored obstruction has a zero-flow graph arc")
    if list(data.lower) != raw["expected_lower"]:
        raise AssertionError("stored lower counts disagree")

    carriers, routing_count = carrier_census(
        inst, commodity, routing_limit=10_000
    )
    if carriers is None or routing_count != raw["routing_count"]:
        raise AssertionError("stored routing census disagrees")
    if len(carriers) != raw["carrier_count"]:
        raise AssertionError("stored carrier census disagrees")
    minimum = min(row[0] for row in carriers.values())
    minimizers = [
        (carrier, row)
        for carrier, row in carriers.items()
        if row[0] == minimum
    ]
    bad = [
        (carrier, row)
        for carrier, row in minimizers
        if not row[1]
    ]
    if (
        minimum != raw["minimum_doubled_mid"]
        or len(minimizers) != raw["minimum_carrier_count"]
        or len(bad) != raw["bad_minimum_carrier_count"]
    ):
        raise AssertionError("stored minimum-carrier counts disagree")
    bad_carrier, bad_row = bad[0]
    if (
        list(bad_carrier) != raw["bad_carrier"]
        or sorted(bad_row[2]) != raw["bad_doubled_mid_arcs"]
    ):
        raise AssertionError("stored bad minimum carrier disagrees")
    overlap_scores = {
        carrier: third_red_box_overlap_score(
            inst, data, carrier, commodity
        )
        for carrier, _row in minimizers
    }
    maximum_overlap = max(overlap_scores.values())
    if any(
        not row[1] and overlap_scores[carrier] == maximum_overlap
        for carrier, row in minimizers
    ):
        raise AssertionError(
            "stored obstruction also defeats red-box-overlap tie-break"
        )

    exact, witness, _count = q2.exact_exhaustive_decision(inst, data)
    expected_witness = tuple(
        tuple(row) for row in raw["q2_witness"]
    )
    if exact is not True or witness is None:
        raise AssertionError("tie obstruction unexpectedly refutes Q2")
    ok, reason = q2.exact_witness_check(
        inst, data, expected_witness
    )
    if not ok:
        raise AssertionError(f"stored Q2 witness failed: {reason}")

    print(
        "exact positive-support minimum-doubled-mid tie obstruction "
        "verified: "
        f"minimum={minimum}; minimizers={len(minimizers)}; "
        f"labelable={len(minimizers) - len(bad)}; "
        f"nonlabelable={len(bad)}; unrestricted Q2 feasible"
    )


def verify_minimum_red_box_distance_tie() -> None:
    """Reconstruct the exact obstruction to global distance minimization."""
    raw = json.loads(DISTANCE_CERTIFICATE.read_text())
    inst, commodity = minimum_red_box_distance_tie_obstruction()
    for commodity_id, flow in enumerate(commodity):
        if not q2.exact_commodity_flow(
            inst, tuple(flow), commodity_id
        ):
            raise AssertionError(
                f"invalid distance-certificate commodity {commodity_id}"
            )
    data = q2.q2_data(inst, commodity)
    if raw["positive_aggregate_support"] is not True:
        raise AssertionError(
            "distance certificate does not claim positive support"
        )
    if any(total <= 0 for total in data.total):
        raise AssertionError(
            "distance obstruction has a zero-flow graph arc"
        )
    if list(data.lower) != raw["expected_lower"]:
        raise AssertionError(
            "distance-certificate lower counts disagree"
        )

    carriers, routing_count = carrier_census(
        inst, commodity, routing_limit=10_000
    )
    if carriers is None or routing_count != raw["routing_count"]:
        raise AssertionError(
            "distance-certificate routing census disagrees"
        )
    if len(carriers) != raw["carrier_count"]:
        raise AssertionError(
            "distance-certificate carrier census disagrees"
        )

    minimum_doubled = min(row[0] for row in carriers.values())
    doubled_minimizers = [
        (carrier, row)
        for carrier, row in carriers.items()
        if row[0] == minimum_doubled
    ]
    bad_doubled = [
        (carrier, row)
        for carrier, row in doubled_minimizers
        if not row[1]
    ]
    if (
        minimum_doubled != raw["minimum_doubled_mid"]
        or len(doubled_minimizers)
        != raw["minimum_doubled_mid_carrier_count"]
        or len(bad_doubled)
        != raw["bad_minimum_doubled_mid_carrier_count"]
    ):
        raise AssertionError(
            "distance-certificate doubled-mid counts disagree"
        )

    distance_scores = {
        carrier: (
            inst.demands[2] * row[0]
            - third_red_box_overlap_score(
                inst, data, carrier, commodity
            )
        )
        for carrier, row in carriers.items()
    }
    minimum_distance = min(distance_scores.values())
    distance_minimizers = [
        (carrier, row)
        for carrier, row in carriers.items()
        if distance_scores[carrier] == minimum_distance
    ]
    bad_distance = [
        (carrier, row)
        for carrier, row in distance_minimizers
        if not row[1]
    ]
    if (
        minimum_distance
        != F(raw["minimum_distance_score_without_constant"])
        or len(distance_minimizers)
        != raw["minimum_distance_carrier_count"]
        or len(distance_minimizers) - len(bad_distance)
        != raw["labelable_minimum_distance_carrier_count"]
        or len(bad_distance)
        != raw["bad_minimum_distance_carrier_count"]
    ):
        raise AssertionError(
            "distance-certificate minimum counts disagree"
        )
    bad_carrier = tuple(raw["bad_carrier"])
    if (
        bad_carrier not in carriers
        or carriers[bad_carrier][1]
        or distance_scores[bad_carrier] != minimum_distance
        or sorted(carriers[bad_carrier][2])
        != raw["bad_doubled_mid_arcs"]
    ):
        raise AssertionError(
            "stored bad distance-minimum carrier disagrees"
        )

    exact, witness, _count = q2.exact_exhaustive_decision(inst, data)
    stored_witness = tuple(
        tuple(row) for row in raw["q2_witness"]
    )
    if exact is not True or witness is None:
        raise AssertionError(
            "distance obstruction unexpectedly refutes Q2"
        )
    ok, reason = q2.exact_witness_check(
        inst, data, stored_witness
    )
    if not ok:
        raise AssertionError(
            f"stored distance-certificate Q2 witness failed: {reason}"
        )

    print(
        "exact positive-support full red-box-distance tie obstruction "
        "verified: "
        f"minimum_distance_carriers={len(distance_minimizers)}; "
        f"labelable={len(distance_minimizers) - len(bad_distance)}; "
        f"nonlabelable={len(bad_distance)}; "
        "all minimum-doubled-mid carriers labelable; "
        "unrestricted Q2 feasible"
    )


def verify_nearest_normalized_aggregate_obstruction() -> None:
    """Reconstruct the exact obstruction to the nstar-distance rule."""
    raw = json.loads(NSTAR_CERTIFICATE.read_text())
    inst, commodity = nearest_normalized_aggregate_obstruction()
    for commodity_id, flow in enumerate(commodity):
        if not q2.exact_commodity_flow(
            inst, tuple(flow), commodity_id
        ):
            raise AssertionError(
                f"invalid nstar-certificate commodity {commodity_id}"
            )
    data = q2.q2_data(inst, commodity)
    if raw["positive_aggregate_support"] is not True:
        raise AssertionError(
            "nstar certificate does not claim positive support"
        )
    if any(total <= 0 for total in data.total):
        raise AssertionError(
            "nstar obstruction has a zero-flow graph arc"
        )
    if list(data.lower) != raw["expected_lower"]:
        raise AssertionError("nstar-certificate lower counts disagree")

    carriers, routing_count = carrier_census(
        inst, commodity, routing_limit=10_000
    )
    if carriers is None or routing_count != raw["routing_count"]:
        raise AssertionError("nstar-certificate routing census disagrees")
    if len(carriers) != raw["carrier_count"]:
        raise AssertionError("nstar-certificate carrier census disagrees")

    minimum_doubled = min(row[0] for row in carriers.values())
    doubled_minimizers = [
        (carrier, row)
        for carrier, row in carriers.items()
        if row[0] == minimum_doubled
    ]
    bad_doubled = [
        (carrier, row)
        for carrier, row in doubled_minimizers
        if not row[1]
    ]
    if (
        minimum_doubled != raw["minimum_doubled_mid"]
        or len(doubled_minimizers)
        != raw["minimum_doubled_mid_carrier_count"]
        or len(bad_doubled)
        != raw["bad_minimum_doubled_mid_carrier_count"]
    ):
        raise AssertionError(
            "nstar-certificate doubled-mid counts disagree"
        )

    distance_scores = {
        carrier: normalized_aggregate_l1_distance(
            inst, carrier, commodity
        )
        for carrier in carriers
    }
    minimum_distance = min(distance_scores.values())
    distance_minimizers = [
        (carrier, row)
        for carrier, row in carriers.items()
        if distance_scores[carrier] == minimum_distance
    ]
    bad_distance = [
        (carrier, row)
        for carrier, row in distance_minimizers
        if not row[1]
    ]
    if (
        minimum_distance
        != F(raw["minimum_normalized_aggregate_l1_distance"])
        or len(distance_minimizers)
        != raw["minimum_normalized_aggregate_carrier_count"]
        or len(distance_minimizers) - len(bad_distance)
        != raw[
            "labelable_minimum_normalized_aggregate_carrier_count"
        ]
        or len(bad_distance)
        != raw["bad_minimum_normalized_aggregate_carrier_count"]
    ):
        raise AssertionError(
            "nstar-certificate minimum-distance counts disagree"
        )

    bad_carrier = tuple(raw["bad_carrier"])
    if (
        bad_carrier not in carriers
        or carriers[bad_carrier][1]
        or distance_scores[bad_carrier] != minimum_distance
        or carriers[bad_carrier][0]
        != raw["bad_carrier_doubled_mid_count"]
        or sorted(carriers[bad_carrier][2])
        != raw["bad_doubled_mid_arcs"]
    ):
        raise AssertionError(
            "stored bad nstar-distance carrier disagrees"
        )

    selected = set(raw["bad_hoffman_cut"])
    doubled = set(carriers[bad_carrier][2])
    support = {
        arc for arc, value in enumerate(bad_carrier) if value > 0
    }
    entering = {
        arc
        for arc, (tail, head) in enumerate(inst.arcs)
        if tail not in selected and head in selected
    }
    leaving = {
        arc
        for arc, (tail, head) in enumerate(inst.arcs)
        if tail in selected and head not in selected
    }
    red_supply = int(inst.source in selected) - int(
        inst.terminals[2] in selected
    )
    if red_supply + len(doubled & entering) <= len(support & leaving):
        raise AssertionError(
            "stored nstar bad cut is not a strict Hoffman violation"
        )

    exact, witness, _count = q2.exact_exhaustive_decision(inst, data)
    stored_witness = tuple(
        tuple(row) for row in raw["q2_witness"]
    )
    if exact is not True or witness is None:
        raise AssertionError(
            "nstar obstruction unexpectedly refutes Q2"
        )
    ok, reason = q2.exact_witness_check(
        inst, data, stored_witness
    )
    if not ok:
        raise AssertionError(
            f"stored nstar-certificate Q2 witness failed: {reason}"
        )

    print(
        "exact positive-support nearest-normalized-aggregate "
        "obstruction verified: unique nearest carrier is "
        "nonlabelable; all minimum-doubled-mid carriers labelable; "
        "unrestricted Q2 feasible"
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stress", action="store_true")
    parser.add_argument("--seed", type=int, default=20260725)
    parser.add_argument("--instances", type=int, default=80)
    parser.add_argument("--flows", type=int, default=2)
    parser.add_argument("--routing-limit", type=int, default=2_000_000)
    args = parser.parse_args()

    cases = exact_cases(
        args.seed,
        args.instances,
        args.flows,
        args.stress,
    )
    checked = 0
    skipped = 0
    total_carriers = 0
    for case_id, (inst, commodity) in enumerate(cases):
        carriers, routing_count = carrier_census(
            inst, commodity, args.routing_limit
        )
        if carriers is None:
            skipped += 1
            continue
        if not carriers:
            raise AssertionError(
                f"CAP-M1 positive control has no carrier: {inst.name}"
            )
        checked += 1
        total_carriers += len(carriers)
        minimum = min(row[0] for row in carriers.values())
        minimizers = [
            (carrier, row)
            for carrier, row in carriers.items()
            if row[0] == minimum
        ]
        good = [
            (carrier, row)
            for carrier, row in minimizers
            if row[1]
        ]
        if not good:
            carrier, row = minimizers[0]
            print(
                "exact obstruction to a labelable minimum carrier found: "
                f"case={case_id}; name={inst.name}; "
                f"routings={routing_count}; carriers={len(carriers)}; "
                f"minimum={minimum}; minimizers={len(minimizers)}; "
                f"doubled_mid={sorted(row[2])}; "
                f"carrier={carrier}; decomposition={row[3]}"
            )
            raise SystemExit(1)
        data = q2.q2_data(inst, commodity)
        overlap_scores = {
            carrier: third_red_box_overlap_score(
                inst, data, carrier, commodity
            )
            for carrier, _row in minimizers
        }
        maximum_overlap = max(overlap_scores.values())
        overlap_maximizers = [
            (carrier, row)
            for carrier, row in minimizers
            if overlap_scores[carrier] == maximum_overlap
        ]
        bad_overlap_maximizers = [
            (carrier, row)
            for carrier, row in overlap_maximizers
            if not row[1]
        ]
        if bad_overlap_maximizers:
            carrier, row = bad_overlap_maximizers[0]
            print(
                "exact obstruction to the red-box-overlap tie-break "
                "found: "
                f"case={case_id}; name={inst.name}; "
                f"minimum={minimum}; "
                f"maximum_overlap={maximum_overlap}; "
                f"doubled_mid={sorted(row[2])}; carrier={carrier}"
            )
            raise SystemExit(1)

    verify_minimum_doubled_mid_tie()
    verify_minimum_red_box_distance_tie()
    verify_nearest_normalized_aggregate_obstruction()
    print(
        "existence of a labelable minimum-doubled-mid carrier survived "
        "exact finite gate: "
        f"checked={checked}; skipped={skipped}; cases={len(cases)}; "
        f"distinct_carriers={total_carriers}"
    )
    print(
        "scope: finite survival is computational evidence only; "
        "the selector and Q2-09 remain open"
    )
    print(
        "secondary tie-break also survived: among minimum carriers, "
        "maximize p3 mass on support plus p3 mass on doubled mid arcs"
    )


if __name__ == "__main__":
    main()
