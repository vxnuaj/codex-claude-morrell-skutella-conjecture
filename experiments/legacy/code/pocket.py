"""Targeted falsifier for Lemma T3 (the last open step of k=3).

Any counterexample to the joint triple selection must contain a
reachability cut U with: every graph arc leaving U a THIN overflow
arc; heavy lower-bound pockets OUTSIDE U forcing backward flow into U.
This generator builds exactly that topology:

  s-region (U)  --[k parallel/serial THIN funnel arcs]-->  pocket
  region containing t1, t2, t3 and heavy mixed arcs, with optional
  return arcs pocket -> U (to enable the forced backward mass).

Flows are engineered adversarially: commodity mass is spread across
the funnel to keep every funnel arc thin (x < d3), while the pocket
carries near-grid mixed loads (to force lower bounds / overflow).
Then the full t6pipe construction runs; grade F or B = candidate
counterexample; grade A = the configuration is dodged.

Usage: python3 pocket.py <seed> <n_inst> <out.jsonl>
"""
import json
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance
from e1 import make_chain, sort_commodities
from t6pipe import run_flow
import gen

F = Fraction

# demand triples spanning all regimes incl. the killing one
POCKET_DEMANDS = [
    (45, 11, 6), (16, 15, 8), (12, 11, 6), (5, 3, 2), (3, 3, 2),
    (7, 5, 3), (23, 11, 6), (8, 5, 3), (33, 11, 4), (5, 5, 3),
]


def pocket_instance(rng, name):
    """s-region -> thin funnel (k arcs) -> pocket with terminals;
    optional return arcs and side paths."""
    dp = rng.choice(POCKET_DEMANDS)
    ds = sorted([F(v) for v in dp], reverse=True)
    if ds[1] % ds[2] == 0:
        return None
    d1, d2, d3 = ds
    total = d1 + d2 + d3
    # funnel width: enough thin arcs to carry all mass
    k = int(total / d3) + 1 + rng.randint(0, 2)
    nodes = ["s"]
    arcs = []
    # s-region: a small DAG before the funnel
    pre = [f"u{i}" for i in range(rng.randint(1, 3))]
    nodes += pre
    for i, u in enumerate(pre):
        arcs.append(("s", u))
        for v in pre[i + 1:]:
            if rng.random() < 0.6:
                arcs.append((u, v))
    # funnel tails: spread over s-region nodes
    ftails = [rng.choice(["s"] + pre) for _ in range(k)]
    # pocket
    pk = [f"p{i}" for i in range(rng.randint(2, 4))]
    nodes += pk
    for i, (t_, p_) in enumerate(zip(ftails, [rng.choice(pk)
                                              for _ in range(k)])):
        arcs.append((t_, p_))          # the k funnel arcs
    funnel_ids = list(range(len(arcs) - k, len(arcs)))
    for i, u in enumerate(pk):
        for v in pk[i + 1:]:
            if rng.random() < 0.7:
                arcs.append((u, v))
    # terminals in the pocket
    terms = [rng.choice(pk) for _ in range(3)]
    if len(set(terms)) < 3:
        # force distinct where possible
        if len(pk) >= 3:
            terms = rng.sample(pk, 3)
        else:
            return None
    # optional return arcs pocket -> s-region (DAG: only to LATER
    # pre-nodes? must keep acyclic: return arcs would create cycles
    # with funnel; instead add heavy side pocket BEHIND the pocket)
    post = [f"w{i}" for i in range(rng.randint(0, 2))]
    nodes += post
    for w_ in post:
        arcs.append((rng.choice(pk), w_))
        # a terminal may sit behind
    if post and rng.random() < 0.5:
        terms[rng.randrange(3)] = rng.choice(post)
    nodes2, arcs2 = gen.prune_to_relevant(nodes, arcs, "s", terms)
    try:
        inst = Instance(nodes2, arcs2, "s", terms, list(ds), name=name)
        inst.paths(max_paths_per_commodity=60)
    except (AssertionError, RuntimeError):
        return None
    if inst.n_routings() > 30000:
        return None
    return inst


def thin_funnel_flow(inst, rng):
    """Exact flow spreading every commodity across many paths so that
    arc loads stay below d3 wherever possible (adversarially thin)."""
    paths = inst.paths()
    A = len(inst.arcs)
    d = inst.demands
    x = [F(0)] * A
    xi = [[F(0)] * A for _ in range(3)]
    pw = []
    for i, pl in enumerate(paths):
        # near-uniform weights with small exact jitter -> maximal spread
        while True:
            u = [F(1) + F(rng.randint(0, 50), 1000) for _ in pl]
            s = sum(u)
            if s > 0:
                break
        w = [v * d[i] / s for v in u]
        pw.append(w)
        for pid, p in enumerate(pl):
            for a in p:
                x[a] += w[pid]
                xi[i][a] += w[pid]
    return pw, x, xi[0], xi[1]


def main():
    seed, n_inst, outfn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = n = nA = nB = nF = 0
    while made < n_inst:
        inst = pocket_instance(rng, f"pk-s{seed}-{made}")
        if inst is None:
            continue
        inst = sort_commodities(inst)
        chain = make_chain(list(inst.demands), "floor")
        made += 1
        for trial in range(3):
            if trial == 0:
                pw, x, x1, x2 = thin_funnel_flow(inst, rng)
            else:
                from sstar import exact_flow
                pw, x, x1, x2 = exact_flow(inst, rng)
            grade, info, pid = run_flow(inst, chain, x, x1, x2)
            n += 1
            nA += grade == "A"
            nB += grade == "B"
            nF += grade == "F"
            if grade != "A":
                out.write(json.dumps(
                    {"inst": inst.name, "trial": trial, "grade": grade,
                     "demands": [str(v) for v in inst.demands],
                     "info": str(info)[:400],
                     "pw": [[str(w) for w in wl] for wl in pw],
                     "inst_json": inst.to_json()}) + "\n")
                out.flush()
        if made % 20 == 0:
            print(f"[{made}] flows={n} A={nA} B={nB} F={nF}", flush=True)
    out.write(json.dumps({"event": "done", "flows": n, "A": nA,
                          "B": nB, "F": nF}) + "\n")
    print(f"POCKET DONE {made} inst / {n} flows: A={nA} B={nB} F={nF}")


if __name__ == "__main__":
    main()
