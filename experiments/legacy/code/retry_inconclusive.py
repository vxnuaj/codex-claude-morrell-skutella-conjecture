"""Re-run inconclusive adversary runs from a campaign log with the direct
HiGHS solver and larger budgets.  Instances are replayed deterministically
from their generator seeds (encoded in instance names).

Usage: python3 retry_inconclusive.py <log.jsonl> <out.jsonl>
"""
import json
import random
import sys

from usflow import Adversary
from campaign import run_one, RESULTS
import gen
import os


def replay_instances(names):
    """Rebuild named instances (k2-s<seed>-<t>, rand-s<seed>-<t>,
    k3f-s<seed>-<t>, pb-s<seed>-<t>) by replaying the generator."""
    need = {}
    for nm in names:
        kind, s, t = nm.split("-")
        need.setdefault((kind, int(s[1:])), set()).add(nm)
    out = {}
    for (kind, seed), want in need.items():
        rng = random.Random(seed)
        tried = 0
        # replicate the exact generation loop of campaign.main
        while tried < 20000 and want:
            tried += 1
            if kind == "rand":
                # both rand campaigns used defaults 6..11 except seed 2
                lo, hi = (8, 13) if seed == 2 else (6, 11)
                n = rng.randint(lo, hi)
                p = rng.uniform(0.25, 0.7)
                k = rng.choice([2, 3, 3, 3, 4, 4, 5])
                inst = gen.random_dag_instance(rng, n, p, k,
                                               name=f"rand-s{seed}-{tried}")
            elif kind == "pb":
                k = rng.choice([3, 3, 3, 4, 4, 5])
                inst = gen.path_built_instance(
                    rng, rng.randint(5, 10), k,
                    paths_per_commodity=rng.choice([2, 2, 2, 3]),
                    name=f"pb-s{seed}-{tried}")
            elif kind == "k3f":
                n = rng.randint(6, 11)
                p = rng.uniform(0.25, 0.7)
                dp = rng.choice([(4, 3, 2), (5, 3, 2), (3, 3, 2),
                                 (6, 4, 3), (5, 4, 3), (7, 5, 3),
                                 (5, 5, 3), (7, 4, 3), (9, 7, 5),
                                 (5, 3, 3), (7, 5, 2), (8, 5, 3)])
                inst = gen.random_dag_instance(rng, n, p, 3, demands=dp,
                                               name=f"k3f-s{seed}-{tried}")
            else:  # k2
                n = rng.randint(6, 11)
                p = rng.uniform(0.3, 0.8)
                inst = gen.random_dag_instance(rng, n, p, 2, demands=(2, 3),
                                               name=f"k2-s{seed}-{tried}")
            if inst is not None and inst.name in want:
                out[inst.name] = inst
                want.discard(inst.name)
    return out


def main():
    logfn, outfn = sys.argv[1], sys.argv[2]
    names = set()
    for line in open(logfn):
        d = json.loads(line)
        if d["status"] == "inconclusive":
            names.add(d["name"])
    print(f"{len(names)} inconclusive instances")
    insts = replay_instances(names)
    print(f"replayed {len(insts)}")
    counts = {}
    with open(outfn, "a") as fh:
        for nm, inst in sorted(insts.items()):
            vard = nm.startswith("k2")
            logs = run_one(inst, vard=vard, time_limit=60,
                           max_iters=150, wall_budget=600)
            for lg in logs:
                fh.write(json.dumps(lg) + "\n")
                counts[lg["status"]] = counts.get(lg["status"], 0) + 1
            fh.flush()
    print("RETRY DONE", counts)


if __name__ == "__main__":
    main()
