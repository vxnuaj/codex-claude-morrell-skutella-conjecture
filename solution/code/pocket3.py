"""J* >= q adversary: hand-built Case-A configurations with forced
excursion volume.

Topology per instance:
  s -> bypass nodes -> t1, t2          (clean inside routes)
  s -> k thin funnel arcs -> W region  (heavy mixed pocket)
  W -> return nodes -> t1, t2          (excursion returns)
  W -> t3                              (t3 behind the funnel)

Flows (exact Fractions): commodities 1,2 send excursion mass gamma_i
through W (creating x' + l > c there => outside lower bounds) and the
rest via bypass; commodity 3 through the funnel. gamma is swept up to
near-maximal (J* ~ q and beyond), funnel arcs kept thin (x < d3).

Any grade F/B = candidate refutation of Lemma T3 / the pipeline;
escalate to exact min_max_violation for Conjecture-1 status.

Usage: python3 pocket3.py <out.jsonl>
"""
import itertools
import json
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance, min_max_violation
from e1 import make_chain, sort_commodities
from t6pipe import run_flow

F = Fraction

DEMS = [(45, 11, 6), (16, 15, 8), (12, 11, 6), (5, 3, 2), (5, 5, 3),
        (23, 11, 6), (7, 5, 3), (8, 5, 3)]


def build(dp, k, nW, split_w):
    """Instance: bypass + k-arc funnel + W-chain of nW nodes + returns."""
    d1, d2, d3 = [F(v) for v in dp]
    nodes = ["s", "b", "r", "t1", "t2", "t3"]
    W = [f"w{i}" for i in range(nW)]
    nodes += W
    arcs = [("s", "b"), ("b", "t1"), ("b", "t2")]
    # funnel: k parallel thin arcs s->w0 (via distinct tails to allow
    # arc-multiplicity: parallel arcs are supported by Instance)
    for i in range(k):
        arcs.append(("s", W[0]))
    fun0 = 3
    for i in range(nW - 1):
        arcs.append((W[i], W[i + 1]))          # heavy pocket chain
        if split_w and i == 0:
            arcs.append((W[i], W[i + 1]))      # parallel pocket arc
    arcs.append((W[-1], "t3"))
    arcs.append((W[-1], "r"))
    arcs.append(("r", "t1"))
    arcs.append(("r", "t2"))
    return Instance(nodes, arcs, "s", ["t1", "t2", "t3"],
                    [d1, d2, d3], name=f"pk3-{dp}-{k}-{nW}-{split_w}")


def flows(inst, dp, k, gamma1, gamma2):
    """Exact flow: gamma_i excursion mass for commodities 1,2 through
    W; commodity 3 entirely through the funnel; funnel spread evenly."""
    d1, d2, d3 = [F(v) for v in dp]
    A = len(inst.arcs)
    arcs = inst.arcs
    aid = {}
    for i, (u, v) in enumerate(arcs):
        aid.setdefault((u, v), []).append(i)
    x = [F(0)] * A
    x1 = [F(0)] * A
    x2 = [F(0)] * A

    def add(path_nodes, amt, which, spread_funnel=False):
        for u, v in zip(path_nodes, path_nodes[1:]):
            ids = aid[(u, v)]
            if spread_funnel and len(ids) > 1:
                for j in ids:
                    x[j] += amt / len(ids)
                    if which == 1:
                        x1[j] += amt / len(ids)
                    if which == 2:
                        x2[j] += amt / len(ids)
            else:
                j = ids[0]
                x[j] += amt
                if which == 1:
                    x1[j] += amt
                if which == 2:
                    x2[j] += amt

    W = [v for v in inst.nodes if str(v).startswith("w")]
    Wpath = ["s"] + W + ["r"]
    # commodity 1: bypass + excursion
    add(["s", "b", "t1"], d1 - gamma1, 1)
    add(Wpath + ["t1"], gamma1, 1, spread_funnel=True)
    # commodity 2
    add(["s", "b", "t2"], d2 - gamma2, 2)
    add(Wpath + ["t2"], gamma2, 2, spread_funnel=True)
    # commodity 3: funnel to t3
    add(["s"] + W + ["t3"], d3, 3, spread_funnel=True)
    return x, x1, x2


def main():
    outfn = sys.argv[1]
    out = open(outfn, "a")
    n = nA = nB = nF = 0
    for dp in DEMS:
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0:
            continue
        chain = make_chain(ds, "floor")
        e1v, e2v, e3v = chain
        q = int(e1v / e2v)
        total = sum(ds)
        for k in (int(total / ds[2]) + 1, int(total / ds[2]) + 3):
            for nW in (2, 3):
                for split_w in (False, True):
                    inst0 = build(dp, k, nW, split_w)
                    inst = sort_commodities(inst0)
                    # gamma sweep: excursion mass up to near-max
                    for g1n in (1, 2, 3):
                        gamma1 = ds[0] * F(g1n, 4)      # d1/4, d1/2, 3d1/4
                        for g2n in (1, 2):
                            gamma2 = ds[1] * F(g2n, 3)
                            x, x1, x2 = flows(inst, dp, k, gamma1, gamma2)
                            # thinness check on funnel arcs (else skip:
                            # not the target configuration)
                            grade, info, pid = run_flow(inst, chain,
                                                        x, x1, x2)
                            n += 1
                            nA += grade == "A"
                            nB += grade == "B"
                            nF += grade == "F"
                            if grade != "A":
                                viol = min_max_violation(inst, x)
                                rec = {"inst": inst.name, "grade": grade,
                                       "gamma": [str(gamma1), str(gamma2)],
                                       "exact_minmax_viol": str(viol),
                                       "conjecture_ok": viol <= 0,
                                       "info": str(info)[:300],
                                       "inst_json": inst.to_json(),
                                       "x": [str(v) for v in x],
                                       "x1": [str(v) for v in x1],
                                       "x2": [str(v) for v in x2]}
                                out.write(json.dumps(rec) + "\n")
                                out.flush()
                                print(f"!! {inst.name} g=({gamma1},"
                                      f"{gamma2}): {grade} "
                                      f"conj_ok={viol <= 0}", flush=True)
    print(f"POCKET3 DONE: {n} engineered flows: A={nA} B={nB} F={nF}")


if __name__ == "__main__":
    main()
