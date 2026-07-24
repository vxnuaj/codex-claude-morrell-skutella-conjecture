"""Exact verification of the Appendix instance of the problem statement.

Checks, in exact rational arithmetic:
  1. The graph is a DAG; the stated fractional routing is feasible and its
     aggregate arc loads match the table (and cost c(x) = 58).
  2. Each terminal has exactly two s->t_i paths (so exactly 8 routings).
  3. Goemans' cost conjecture fails: every unsplittable routing with
     y_a <= x_a + dmax on all arcs has cost >= 60 > 58, and 60 is attained.
  4. Conjecture 1 HOLDS on the instance: some routing (exactly four of the
     eight) satisfies the two-sided bounds; the specific routing of A.3
     has max deviation 10 < 15 = dmax.
"""
import itertools
import sys
from fractions import Fraction
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
LEGACY_CODE = REPO_ROOT / "experiments" / "legacy" / "code"
sys.path.insert(0, str(LEGACY_CODE))
from usflow import Instance, routing_loads, check_flow_conservation

F = Fraction

def main():
    nodes = ["s", "u", "v", "w", "t1", "t2", "t3"]
    arcs = [("s", "t1"), ("s", "t2"), ("s", "u"), ("u", "v"), ("u", "t3"),
            ("v", "t1"), ("v", "w"), ("w", "t2"), ("w", "t3")]
    inst = Instance(nodes, arcs, "s", ["t1", "t2", "t3"], [15, 10, 15],
                    name="appendix-cost-counterexample")
    ai = {a: i for i, a in enumerate(arcs)}
    cost = {ai[("s", "t1")]: F(2), ai[("s", "t2")]: F(3), ai[("u", "t3")]: F(2)}
    dmax = inst.dmax
    assert dmax == 15

    # --- 1. fractional routing and loads ---------------------------------
    x = [F(0)] * len(arcs)
    def add(path_nodes, amt):
        for uu, vv in zip(path_nodes, path_nodes[1:]):
            x[ai[(uu, vv)]] += F(amt)
    add(["s", "t1"], 10);            add(["s", "u", "v", "t1"], 5)
    add(["s", "t2"], 6);             add(["s", "u", "v", "w", "t2"], 4)
    add(["s", "u", "t3"], 10);       add(["s", "u", "v", "w", "t3"], 5)

    stated = {("s","t1"):10, ("s","t2"):6, ("s","u"):24, ("u","v"):14,
              ("u","t3"):10, ("v","t1"):5, ("v","w"):9, ("w","t2"):4,
              ("w","t3"):5}
    for a, v in stated.items():
        assert x[ai[a]] == v, (a, x[ai[a]], v)
    assert check_flow_conservation(inst, x)
    cx = sum(cost.get(i, F(0)) * x[i] for i in range(len(arcs)))
    assert cx == 58, cx
    print("1. fractional flow feasible; loads match table; c(x) = 58  [OK]")

    # --- 2. path counts ----------------------------------------------------
    paths = inst.paths()
    assert [len(p) for p in paths] == [2, 2, 2], [len(p) for p in paths]
    print("2. each terminal has exactly 2 paths; 8 routings total     [OK]")

    # --- 3 & 4. exhaustive routing analysis -------------------------------
    results = []
    for routing in itertools.product(*paths):
        y = routing_loads(inst, routing)
        cy = sum(cost.get(i, F(0)) * y[i] for i in range(len(arcs)))
        ub_ok = all(y[i] <= x[i] + dmax for i in range(len(arcs)))
        two_sided = ub_ok and all(y[i] >= x[i] - dmax for i in range(len(arcs)))
        maxdev = max(abs(y[i] - x[i]) for i in range(len(arcs)))
        results.append((routing, cy, ub_ok, two_sided, maxdev))

    ub_costs = sorted(cy for (_, cy, ub_ok, _, _) in results if ub_ok)
    assert min(cy for (_, cy, *_ ) in results) < 60  # cheaper routings exist...
    assert ub_costs[0] == 60, ub_costs                # ...but none within +dmax
    print("3. min cost among routings with y <= x + dmax is 60 > 58 = c(x)")
    print("   => Goemans' cost conjecture (and Conjecture 2) FAIL here [OK]")

    n_two_sided = sum(1 for (*_, ts, _) in results if ts)
    assert n_two_sided == 4, n_two_sided
    # the specific A.3 routing: commodities 1,2 paid, commodity 3 free
    p1 = next(p for p in paths[0] if p == (ai[("s", "t1")],))
    p2 = next(p for p in paths[1] if p == (ai[("s", "t2")],))
    p3 = next(p for p in paths[2] if len(p) == 4)  # s->u->v->w->t3
    a3 = next(r for r in results if r[0] == (p1, p2, p3))
    assert a3[3] and a3[4] == 10, a3
    best = min(mdev for (*_, ts, mdev) in results if ts)
    assert best == 6  # even better than the A.3 routing's 10
    print("4. exactly 4 of 8 routings satisfy the two-sided bounds;")
    print("   the A.3 routing has max-deviation 10 < 15 = dmax")
    print("   (best routing overall achieves max-deviation 6)")
    print("   => Conjecture 1 HOLDS on this instance                  [OK]")
    print("\nAll appendix claims verified exactly (Fraction arithmetic).")

if __name__ == "__main__":
    main()
