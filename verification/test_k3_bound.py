"""Exact validation of the k=3 Corollary D' accounting.

For random k=3 instances (d3 not dividing d2) and random exact flows:
build the q-chain (e3 = min(d3, d2/q), e2 = q*e3, e1 = floor(d1/e2)*e2) for
q in {floor(d2/d3), floor(d2/d3)+1}, take every routing satisfying the
divisible bounds |y' - x'| <= e1 w.r.t. x', and check the SAME routing
satisfies |y - x| <= d1 + R(q) w.r.t. the original instance, where
R(q) = (d2-e2) + (d3-e3).  Also checks R(q_best) <= d3/3 and that a
divisible-good routing exists (MS Theorem 4).
"""
import itertools
import random
import sys
from fractions import Fraction
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
LEGACY_CODE = REPO_ROOT / "experiments" / "legacy" / "code"
VERIFICATION_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(VERIFICATION_DIR))
sys.path.insert(0, str(LEGACY_CODE))
from usflow import Instance, routing_loads
from test_k2_theorem import random_commodity_flows
import gen

F = Fraction


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    n_inst = int(sys.argv[2]) if len(sys.argv) > 2 else 120
    demand_choices = [(4, 3, 2), (5, 3, 2), (5, 4, 3), (7, 5, 3), (6, 5, 3),
                      (7, 4, 3), (8, 5, 3), (F(9, 2), F(7, 2), F(5, 2))]
    made = checked = 0
    while made < n_inst:
        dp = rng.choice(demand_choices)
        inst = gen.random_dag_instance(rng, rng.randint(5, 8),
                                       rng.uniform(0.35, 0.8), 3, demands=dp)
        if inst is None:
            continue
        try:
            paths = inst.paths(max_paths_per_commodity=30)
        except RuntimeError:
            continue
        if inst.n_routings() > 3000:
            continue
        # sort commodities by demand desc
        order = sorted(range(3), key=lambda i: -inst.demands[i])
        inst = Instance(inst.nodes, inst.arcs, inst.source,
                        [inst.terminals[i] for i in order],
                        [inst.demands[i] for i in order], name=inst.name)
        paths = inst.paths()
        d1, d2, d3 = inst.demands
        made += 1
        r = d2 / d3
        q0 = r.numerator // r.denominator
        best = None
        for q in (q0, q0 + 1):
            e3 = min(d3, d2 / q)
            e2 = q * e3
            e1 = ((d1 / e2).numerator // (d1 / e2).denominator) * e2
            R = (d2 - e2) + (d3 - e3)
            if best is None or R < best[0]:
                best = (R, e1, e2, e3)
        R, e1, e2, e3 = best
        assert R <= d3 / 3 + F(1, 10**12), (dp, R, d3 / 3)
        es = [e1, e2, e3]
        for _ in range(2):
            xs = random_commodity_flows(rng, inst)
            x = [a + b + c for a, b, c in zip(*xs)]
            xp = [sum((es[i] / inst.demands[i]) * xs[i][j] for i in range(3))
                  for j in range(len(inst.arcs))]
            found = False
            for routing in itertools.product(*paths):
                yp = [F(0)] * len(inst.arcs)
                for i, p in enumerate(routing):
                    for a in p:
                        yp[a] += es[i]
                if all(abs(yp[j] - xp[j]) <= e1 for j in range(len(yp))):
                    found = True
                    y = routing_loads(inst, routing)
                    dev = max(abs(y[j] - x[j]) for j in range(len(y)))
                    assert dev <= d1 + R, (inst.name, dev, d1 + R)
                    checked += 1
            assert found, ("no divisible-good routing?!", inst.name, es)
    print(f"validated {made} instances / {checked} routings: "
          f"|y-x| <= dmax + R(q) always; R <= dmin/3 always")
    print("k=3 Corollary D' accounting: PASS")


if __name__ == "__main__":
    main()
