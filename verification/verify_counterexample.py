"""Standalone exact verifier for a claimed Conjecture-1 counterexample.

Usage: python3 verify_counterexample.py <instance.json>

The JSON must contain nodes, arcs, source, terminals, demands, and the
fractional flow x (see usflow.Instance.to_json).  This script uses ONLY
exact rational arithmetic and exhaustive enumeration:
  1. checks the graph is a DAG and x is a feasible fractional flow;
  2. enumerates every s->t_i path for every commodity;
  3. enumerates every routing (one path per commodity) and reports the
     minimum over routings of the maximum arc violation
     max(y_a - x_a - dmax, x_a - y_a - dmax).
Verdict COUNTEREXAMPLE iff that minimum is > 0.
"""
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
LEGACY_CODE = REPO_ROOT / "experiments" / "legacy" / "code"
sys.path.insert(0, str(LEGACY_CODE))
from usflow import Instance, check_flow_conservation, min_max_violation


def main():
    inst, x = Instance.from_json(open(sys.argv[1]).read())
    assert x is not None, "JSON lacks the fractional flow x"
    print(f"instance {inst.name}: |V|={len(inst.nodes)} |A|={len(inst.arcs)} "
          f"k={inst.k} demands={[str(d) for d in inst.demands]}")
    assert check_flow_conservation(inst, x), "x is NOT a feasible flow"
    print("flow conservation: OK (exact)")
    print(f"paths per commodity: {[len(p) for p in inst.paths()]}; "
          f"routings: {inst.n_routings()}")
    viol, routing = min_max_violation(inst, x, return_routing=True)
    print(f"min over all routings of max violation = {viol} "
          f"(dmax = {inst.dmax})")
    if viol > 0:
        print("VERDICT: genuine COUNTEREXAMPLE to Conjecture 1 "
              "(every routing violates the two-sided bounds)")
    else:
        print("VERDICT: NOT a counterexample (a satisfying routing exists):")
        for i, p in enumerate(routing):
            print(f"  commodity {i}: arcs {list(p)}")


if __name__ == "__main__":
    main()
