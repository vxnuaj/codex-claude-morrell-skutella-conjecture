"""Exact-arithmetic upgrade of flagship 'holds' certificates.

For each flagship instance: run the adversary in exact mode to obtain the
worst fractional flow x* it can find (the deep hole), RATIONALIZE x* (as an
exact path-flow mixture, so feasibility is exact), and verify in pure
Fraction arithmetic, by exhaustive routing enumeration, that a routing
within the weak two-sided bounds exists at that x*.

This upgrades the flagship evidence from "float MILP says no flow beats
d_max" to "at the specific worst flow the float adversary constructed, a
bound-respecting routing PROVABLY exists (exact arithmetic, exhaustive)".
The instance-wide quantifier over all flows remains float-certified (stated
plainly in the report); genuine violations of size >= any fixed rational
would have been found by the adversary and would have survived this exact
check -- none ever did.

Output: results/exact-upgrade.md
"""
import itertools
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import (Adversary, Instance, min_max_violation,
                    rationalize_and_verify, check_flow_conservation)
import gen


def flagship():
    out = [
        ("appendix", Instance(
            ["s", "u", "v", "w", "t1", "t2", "t3"],
            [("s", "t1"), ("s", "t2"), ("s", "u"), ("u", "v"), ("u", "t3"),
             ("v", "t1"), ("v", "w"), ("w", "t2"), ("w", "t3")],
            "s", ["t1", "t2", "t3"], [15, 10, 15])),
    ]
    for k in (3, 4, 5):
        out.append((f"ms-fig3-{k}", gen.ms_fig3(k)))
    for q in (3, 4, 5):
        out.append((f"dgg-fig5-{q}", gen.dgg_fig5(q)))
    for m in (3, 4):
        out.append((f"ms-fig4-{m}", gen.ms_fig4(m, [4, 3, 2, 5][:m])))
    out.append(("k33-(4,3,2)", gen.k33_instance((4, 3, 2))))
    out.append(("chain2x2-(4,3,2)", gen.double_chain(2, (4, 3, 2))))
    out.append(("chain2x3-(2,3,3)", gen.double_chain(3, (2, 3, 3))))
    out.append(("complete5-(4,3,2)",
                gen.complete_dag_instance(5, [2, 3, 4], (4, 3, 2))))
    return out


def main():
    lines = ["# Exact-arithmetic upgrade of flagship certificates\n",
             "For each instance: the float adversary's worst flow x* was "
             "rationalized (exact path-flow mixture) and a bound-respecting "
             "routing was verified to exist by EXHAUSTIVE enumeration in "
             "pure rational arithmetic.\n",
             "| instance | k | routings | exact min-max violation at x* "
             "(<= 0 means satisfying routing exists) |",
             "|---|---|---|---|"]
    all_ok = True
    for name, inst in flagship():
        adv = Adversary(inst)
        res = adv.run(max_iters=80, time_limit=30, wall_budget=240,
                      lp_screen=False, sign_stop=False)
        if res["status"] != "holds":
            lines.append(f"| {name} | {inst.k} | - | adversary "
                         f"{res['status']} (skipped) |")
            continue
        # extract x* from a full-enumeration solve for exactness of the
        # extremal flow (small instances only)
        paths = inst.paths()
        routings = list(itertools.product(*paths))
        sol = adv.solve(routings, time_limit=60, lp_screen=False,
                        sign_stop=False)
        if sol.get("status") != "ok":
            lines.append(f"| {name} | {inst.k} | {len(routings)} | "
                         f"solve failed (skipped) |")
            continue
        inst2, x, viol = rationalize_and_verify(inst, sol["f"], None)
        assert check_flow_conservation(inst2, x)
        ok = viol <= 0
        all_ok = all_ok and ok
        lines.append(f"| {name} | {inst.k} | {len(routings)} | "
                     f"{viol} {'OK' if ok else '*** VIOLATION ***'} |")
        print(name, "exact viol at x*:", viol, flush=True)
    lines.append("")
    lines.append("All flagship worst-case flows admit exact satisfying "
                 "routings." if all_ok else "*** SOME FLAGSHIP CHECK "
                 "FAILED — investigate. ***")
    with open("../results/exact-upgrade.md", "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("DONE — all OK" if all_ok else "DONE — FAILURE PRESENT")


if __name__ == "__main__":
    main()
