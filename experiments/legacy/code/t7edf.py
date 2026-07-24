"""EDF-port falsifier: deterministic witness-following construction.

Proof-shaped rule (no search): build pi, then R, then Q by walking
from s, at each node choosing the admissible out-arc (patterns vs
committed units + terminal reachability) with maximum fractional
witness mass (deadline tie-break: topologically earliest head).
Then complete n by exact Hoffman on {max(nlo(pi), Q+R) <= n <= q+R}.
Failures localize the port mismatch. Usage: t7edf.py <seed> <n> [x]
"""
import random, sys
from fractions import Fraction as F
sys.path.insert(0, ".")
from usflow import Instance
from e1 import make_chain, sort_commodities, DEMANDS
from sstar import exact_flow, window_data
import gen

def reach_to(inst, t):
    inn = {v: [] for v in inst.nodes}
    for (u, v) in inst.arcs: inn[v].append(u)
    Rs, st = {t}, [t]
    while st:
        v = st.pop()
        for u in inn[v]:
            if u not in Rs: Rs.add(u); st.append(u)
    return Rs

def walk(inst, chain, x, wit_mass, term, committed, kind, d):
    """Greedy path s->term maximizing witness mass, respecting patterns."""
    succ = {v: [] for v in inst.nodes}
    for a, (u, v) in enumerate(inst.arcs): succ[u].append((a, v))
    Rs = reach_to(inst, term)
    topo = {v: i for i, v in enumerate(inst.topo_order())}
    path, v = [], inst.source
    guard = 0
    while v != term and guard < 500:
        guard += 1
        opts = []
        for (a, w) in succ[v]:
            if w not in Rs and w != term: continue
            # pattern check vs committed
            Qc, Rc, Pc = committed
            inQ, inR, inP = a in Qc, a in Rc, a in Pc
            if kind == "pi":
                pass  # pi first: no commitments yet
            elif kind == "R":
                if inP and x[a] < d[1] + d[2] - d[0]: continue
            elif kind == "Q":
                if inR and x[a] < d[1]: continue
                if inP and not inR and x[a] < d[2]: continue
                if inR and inP and x[a] < d[1] + d[2]: continue
            opts.append((a, w))
        if not opts: return None
        best = max(opts, key=lambda aw: (wit_mass[aw[0]], -topo[aw[1]]))
        path.append(best[0]); v = best[1]
    return tuple(path) if v == term else None

def hoffman_box(inst, lo, hi, b):
    nodes = list(inst.nodes); idx = {v: i for i, v in enumerate(nodes)}
    n = len(nodes)
    if any(lo[a] > hi[a] for a in range(len(lo))): return False
    arcm = [(1 << idx[u], 1 << idx[v]) for (u, v) in inst.arcs]
    bv = [b.get(v, 0) for v in nodes]
    for S in range(1, (1 << n) - 1):
        bS = sum(bv[i] for i in range(n) if S >> i & 1)
        cap = 0
        for a, (mu, mv) in enumerate(arcm):
            if (S & mu) and not (S & mv): cap += hi[a]
            elif (S & mv) and not (S & mu): cap -= lo[a]
        if bS > cap: return False
    return True

def main():
    seed, n_inst = int(sys.argv[1]), int(sys.argv[2])
    extreme = len(sys.argv) > 3 and sys.argv[3] == "x"
    DL = __import__("alphastress").EXTREME if extreme else DEMANDS
    rng = random.Random(seed)
    made = n_ = ok = 0
    fails = []
    while made < n_inst:
        dp = rng.choice(DL)
        ds = sorted([F(v) for v in dp], reverse=True)
        if ds[1] % ds[2] == 0: continue
        inst = gen.random_dag_instance(rng, rng.randint(5, 9),
                                       rng.uniform(0.3, 0.75), 3,
                                       demands=dp, name=f"e{seed}-{made}")
        if inst is None: continue
        try: inst.paths(max_paths_per_commodity=25)
        except RuntimeError: continue
        if inst.n_routings() > 6000 or len(set(inst.terminals)) < 3: continue
        inst = sort_commodities(inst)
        chain = make_chain(list(inst.demands), "floor")
        e1v, e2v, e3v = chain; c = e2v; q = int(e1v / e2v)
        d = inst.demands
        made += 1
        for trial in range(3):
            pw, x, x1, x2 = exact_flow(inst, rng)
            xp, wU, wL, p1m, p2m = window_data(inst, chain, x, x1, x2)
            A = len(inst.arcs)
            x3 = [x[a] - x1[a] - x2[a] for a in range(A)]
            n_ += 1
            com = (set(), set(), set())
            pi = walk(inst, chain, x, x3, inst.terminals[2], com, "pi", d)
            if pi is None: fails.append("pi"); continue
            com = (set(), set(), set(pi))
            Rp = walk(inst, chain, x, [p2m[a] for a in range(A)],
                      inst.terminals[1], com, "R", d)
            if Rp is None: fails.append("R"); continue
            com = (set(), set(Rp), set(pi))
            Qp = walk(inst, chain, x, [p1m[a] for a in range(A)],
                      inst.terminals[0], com, "Q", d)
            if Qp is None: fails.append("Q"); continue
            # n-completion: exact Hoffman
            inpi, inR, inQ = set(pi), set(Rp), set(Qp)
            lo = []; hi = []
            for a in range(A):
                nl = max(F(0), (xp[a] + wL[a] - c
                                - e3v * (1 if a in inpi else 0)))
                import math
                nlo_a = max(0, math.ceil(nl / c))
                lo.append(max(nlo_a, (1 if a in inQ else 0)
                              + (1 if a in inR else 0)))
                hi.append(q + (1 if a in inR else 0))
            b = {inst.source: q + 1}
            b[inst.terminals[0]] = b.get(inst.terminals[0], 0) - q
            b[inst.terminals[1]] = b.get(inst.terminals[1], 0) - 1
            if not hoffman_box(inst, lo, hi, b):
                fails.append("n"); continue
            # exact final check
            y = [d[0] * (a in inQ) + d[1] * (a in inR)
                 + d[2] * (a in inpi) for a in range(A)]
            if all(abs(y[a] - x[a]) <= d[0] for a in range(A)):
                ok += 1
            else:
                fails.append("FINAL")
        if made % 25 == 0:
            print(f"[{made}] flows={n_} ok={ok}", flush=True)
    from collections import Counter
    print(f"T7EDF DONE: {n_} flows, rule-success={ok} "
          f"({100*ok/max(1,n_):.1f}%), fail-stages={dict(Counter(fails))}")

if __name__ == "__main__":
    main()
