"""Case-A adversary: t1,t2 INSIDE the s-region, t3 behind a thin
funnel, heavy mixed arcs OUTSIDE (beyond the funnel) with return arcs
impossible (DAG) -- the one blocking-cut topology not yet targeted:
forces n-excursions... on a DAG, excursions need return arcs, so we
build interleaved double-funnels: U -> pocket -> U' -> pocket2, with
t1,t2 in U', t3 at the end: paths to t1,t2 must cross thin funnel 1,
and heavy pocket arcs sit between the funnels.

Usage: python3 pocket2.py <seed> <n_inst> <out.jsonl>
"""
import json, random, sys
from fractions import Fraction
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance
from e1 import make_chain, sort_commodities
from t6pipe import run_flow
from pocket import thin_funnel_flow
import gen
F = Fraction
DEMS = [(45,11,6),(16,15,8),(12,11,6),(5,3,2),(3,3,2),(7,5,3),(5,5,3),(8,5,3)]

def inst2(rng, name):
    dp = rng.choice(DEMS)
    ds = sorted([F(v) for v in dp], reverse=True)
    if ds[1] % ds[2] == 0: return None
    total = ds[0]+ds[1]+ds[2]
    k1 = int(total/ds[2]) + 1 + rng.randint(0,1)   # funnel 1 width
    nodes = ["s"]; arcs = []
    mid = [f"m{i}" for i in range(rng.randint(2,3))]   # heavy pocket
    nodes += mid
    for i in range(k1):                                # thin funnel 1
        arcs.append(("s", rng.choice(mid)))
    for i,u in enumerate(mid):
        for v in mid[i+1:]:
            if rng.random() < .7: arcs.append((u,v))
    u2 = [f"u{i}" for i in range(rng.randint(2,3))]    # region with t1,t2
    nodes += u2
    k2 = int(total/ds[2]) + 1
    for i in range(k2):                                # thin funnel 2
        arcs.append((rng.choice(mid), rng.choice(u2)))
    for i,u in enumerate(u2):
        for v in u2[i+1:]:
            if rng.random() < .6: arcs.append((u,v))
    fin = [f"w{i}" for i in range(rng.randint(1,2))]   # t3 region
    nodes += fin
    for w_ in fin:
        arcs.append((rng.choice(u2), w_))
        if rng.random() < .5: arcs.append((rng.choice(mid), w_))
    terms = [rng.choice(u2), rng.choice(u2), rng.choice(fin)]
    if terms[0] == terms[1] and len(u2) >= 2:
        terms[0], terms[1] = u2[0], u2[1]
    nodes2, arcs2 = gen.prune_to_relevant(nodes, arcs, "s", terms)
    try:
        inst = Instance(nodes2, arcs2, "s", terms, list(ds), name=name)
        inst.paths(max_paths_per_commodity=80)
    except (AssertionError, RuntimeError): return None
    if inst.n_routings() > 60000: return None
    return inst

def main():
    seed, n_inst, outfn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed); out = open(outfn, "a")
    made = n = nA = nB = nF = 0
    while made < n_inst:
        inst = inst2(rng, f"pk2-s{seed}-{made}")
        if inst is None: continue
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
            n += 1; nA += grade=="A"; nB += grade=="B"; nF += grade=="F"
            if grade != "A":
                out.write(json.dumps({"inst": inst.name, "trial": trial,
                    "grade": grade, "demands": [str(v) for v in inst.demands],
                    "info": str(info)[:300],
                    "pw": [[str(w) for w in wl] for wl in pw],
                    "inst_json": inst.to_json()}) + "\n"); out.flush()
        if made % 20 == 0:
            print(f"[{made}] flows={n} A={nA} B={nB} F={nF}", flush=True)
    print(f"POCKET2 DONE {made} inst / {n} flows: A={nA} B={nB} F={nF}")

if __name__ == "__main__":
    main()
