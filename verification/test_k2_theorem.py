"""End-to-end numerical validation of the k=2 theorem's accounting.

Theorem (this work): for k = 2 commodities with demands d1 >= d2, Conjecture 1
holds.  Proof route: d1' = floor(d1/d2)*d2, x' = (d1'/d1) x^1 + x^2 is a flow
for the chain-divisible demands (d1', d2); MS Theorem 4 gives a routing
(P1, P2) with |y' - x'| <= d1' arcwise; riding the residual rho = d1 - d1'
on P1 gives |y - x| <= d1' + rho = d1 = d_max.

This script does NOT re-prove MS Theorem 4; it validates the *reduction*:
for random instances and random commodity flows (exact rationals), it takes
EVERY routing that satisfies the divisible bounds w.r.t. (x', (d1', d2)) and
checks that the same routing satisfies the Conjecture-1 bounds w.r.t.
(x, (d1, d2)).  It also confirms (via MS Theorem 4's truth on these
instances, checked exhaustively) that at least one such routing exists.
"""
import itertools
import random
import sys
from fractions import Fraction
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
LEGACY_CODE = REPO_ROOT / "experiments" / "legacy" / "code"
sys.path.insert(0, str(LEGACY_CODE))
from usflow import Instance, routing_loads
import gen

F = Fraction


def random_commodity_flows(rng, inst):
    """Random exact path-flow decomposition per commodity."""
    paths = inst.paths()
    xs = []
    for i, pl in enumerate(paths):
        w = [F(rng.randint(0, 10)) for _ in pl]
        if sum(w) == 0:
            w[rng.randrange(len(pl))] = F(1)
        tot = sum(w)
        xi = [F(0)] * len(inst.arcs)
        for p, wp in zip(pl, w):
            for a in p:
                xi[a] += wp * inst.demands[i] / tot
        xs.append(xi)
    return xs


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    n_inst = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    checked = existed = 0
    demand_choices = [(3, 2), (5, 2), (5, 3), (7, 3), (7, 2), (4, 3),
                      (F(7, 2), F(3, 2)), (F(9, 4), 1)]
    made = 0
    while made < n_inst:
        n = rng.randint(5, 9)
        p = rng.uniform(0.3, 0.8)
        d1, d2 = rng.choice(demand_choices)
        inst = gen.random_dag_instance(rng, n, p, 2, demands=(d1, d2))
        if inst is None:
            continue
        try:
            paths = inst.paths(max_paths_per_commodity=40)
        except RuntimeError:
            continue
        if inst.n_routings() > 4000:
            continue
        made += 1
        d1, d2 = inst.demands
        if d1 < d2:
            d1, d2 = d2, d1
            # reorder commodities so commodity 0 has the max demand
            inst = Instance(inst.nodes, inst.arcs, inst.source,
                            [inst.terminals[1], inst.terminals[0]],
                            [d1, d2], name=inst.name)
            paths = inst.paths()
        q = d1 / d2
        d1p = (q.numerator // q.denominator) * d2      # floor(d1/d2)*d2
        rho = d1 - d1p
        assert 0 <= rho < d2 <= d1p
        for _ in range(3):  # several random x per instance
            x1, x2 = random_commodity_flows(rng, inst)
            x = [a + b for a, b in zip(x1, x2)]
            xp = [(d1p / d1) * a + b for a, b in zip(x1, x2)]
            found = False
            for routing in itertools.product(*paths):
                # y' loads under rounded demands
                yp = [F(0)] * len(inst.arcs)
                for a in routing[0]:
                    yp[a] += d1p
                for a in routing[1]:
                    yp[a] += d2
                if all(abs(yp[i] - xp[i]) <= d1p for i in range(len(yp))):
                    found = True
                    # the SAME routing under original demands:
                    y = routing_loads(inst, routing)
                    dev = max(abs(y[i] - x[i]) for i in range(len(y)))
                    assert dev <= d1, (
                        f"ACCOUNTING FAILURE on {inst.name}: dev={dev} > "
                        f"d1={d1}")
                    checked += 1
            assert found, (f"MS Theorem 4 exhaustively FALSE?! on "
                           f"{inst.name} demands {(d1p, d2)}")
            existed += 1
    print(f"validated: {made} instances, {existed} flows, "
          f"{checked} divisible-good routings -- all satisfy |y-x| <= d_max")
    print("k=2 reduction accounting: PASS")


if __name__ == "__main__":
    main()
