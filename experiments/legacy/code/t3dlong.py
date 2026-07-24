"""Direct Lemma-T3 decision on LONG layered graphs (enumeration-free)."""
import json, random, sys
from fractions import Fraction
sys.path.insert(0, ".")
from e1 import make_chain, sort_commodities
from sl2long import long3, exact_flow_topo
from t3direct import run_one
F = Fraction

def main():
    seed, n_inst, outfn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = n_ = ok = bad = 0
    while made < n_inst:
        inst = long3(rng, f"t3L-s{seed}-{made}")
        if inst is None: continue
        inst = sort_commodities(inst)
        chain = make_chain(list(inst.demands), "floor")
        made += 1
        for trial in range(2):
            try:
                x, x1, x2 = exact_flow_topo(inst, rng)
            except AssertionError:
                continue
            res = run_one(inst, chain, x, x1, x2)
            n_ += 1; ok += res == "ok"; bad += res == "infeasible"
            if res != "ok":
                out.write(json.dumps({"inst": inst.name, "res": res,
                    "inst_json": inst.to_json(),
                    "x": [str(v) for v in x],
                    "x1": [str(v) for v in x1],
                    "x2": [str(v) for v in x2],
                    "demands": [str(v) for v in inst.demands]}) + "\n")
                out.flush()
                print(f"!! {inst.name}: {res}", flush=True)
        if made % 10 == 0:
            print(f"[{made}] flows={n_} ok={ok} infeasible={bad}", flush=True)
    print(f"T3DLONG DONE: {n_} flows, ok={ok}, infeasible={bad}")

if __name__ == "__main__":
    main()
