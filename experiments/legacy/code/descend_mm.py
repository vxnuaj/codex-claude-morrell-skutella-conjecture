"""Minimax descent: the successor hypothesis after Phi^2's death.

H-mm: every routing that is a local minimum of  Psi(y) = max_a |y_a - x_a|
under single-commodity moves satisfies Psi <= d_max.

The single-commodity best response minimizes
   max( max_{a in P'} |base_a + d_i - x_a|,  max_{a notin P'} |base_a - x_a| )
where base = loads without commodity i.  The second term is a constant
w.r.t. P' except that it already includes all arcs; the response is a
BOTTLENECK path problem: minimize the max of |base_a + d_i - x_a| over P',
solved by thresholding + DAG reachability -- length-free escape strength,
exactly the property Phi^2 lacked.

Tie-handling: moves that strictly reduce Psi are taken; when Psi ties, a
move strictly reducing the number of arcs attaining Psi is taken
(one-level lexicographic refinement).

Usage: python3 descend_mm.py <seed> <n_instances> <out.jsonl> [--long]
"""
import json
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from descend_long import long_layered, reachable_to, sample_path
import gen


def bottleneck_response(inst, order, succ, i, x, base, reach_i):
    """Path P' minimizing max_{a in P'} |base_a + d_i - x_a| (then fewer
    max-attaining arcs).  Threshold + DAG reachability."""
    d = float(inst.demands[i])
    A = len(inst.arcs)
    cost = [abs(base[a] + d - x[a]) for a in range(A)]
    t = inst.terminals[i]
    lo_vals = sorted(set(round(c, 12) for c in cost))
    # binary search smallest threshold admitting an s->t_i path
    lo, hi = 0, len(lo_vals) - 1
    feasible_theta = None
    while lo <= hi:
        mid = (lo + hi) // 2
        theta = lo_vals[mid]
        # reachability using arcs with cost <= theta + eps
        ok = {inst.source}
        for v in order:
            if v not in ok:
                continue
            for (aid, w) in succ[v]:
                if cost[aid] <= theta + 1e-12 and (w in reach_i or w == t):
                    ok.add(w)
        if t in ok:
            feasible_theta = theta
            hi = mid - 1
        else:
            lo = mid + 1
    theta = feasible_theta
    # among theta-feasible paths, minimize # arcs attaining theta (DAG DP)
    INF = (10**9, 10**9)
    distv = {v: INF for v in inst.nodes}
    par = {}
    distv[inst.source] = (0, 0)
    for v in order:
        if distv[v] == INF:
            continue
        for (aid, w) in succ[v]:
            if cost[aid] > theta + 1e-12 or not (w in reach_i or w == t):
                continue
            add = 1 if cost[aid] > theta - 1e-12 else 0
            cand = (distv[v][0] + add, distv[v][1] + 1)
            if cand < distv[w]:
                distv[w] = cand
                par[w] = (aid, v)
    path = []
    v = t
    while v != inst.source:
        aid, u = par[v]
        path.append(aid)
        v = u
    return tuple(reversed(path)), theta


def mm_descend(inst, x, routing, order, succ, reach, max_rounds=600):
    A = len(inst.arcs)
    d = [float(dd) for dd in inst.demands]
    loads = [0.0] * A
    for i, p in enumerate(routing):
        for a in p:
            loads[a] += d[i]

    def psi(l):
        m = max(abs(l[a] - x[a]) for a in range(A))
        cnt = sum(1 for a in range(A) if abs(l[a] - x[a]) > m - 1e-12)
        return (m, cnt)

    routing = list(routing)
    for _ in range(max_rounds):
        improved = False
        cur = psi(loads)
        for i in range(inst.k):
            for a in routing[i]:
                loads[a] -= d[i]
            newp, theta = bottleneck_response(inst, order, succ, i, x,
                                              loads, reach[i])
            # evaluate candidate fully
            trial = loads[:]
            for a in newp:
                trial[a] += d[i]
            if psi(trial) < (cur[0] - 1e-12, cur[1]) or \
               (abs(psi(trial)[0] - cur[0]) < 1e-12 and
                    psi(trial)[1] < cur[1]):
                routing[i] = newp
                loads = trial
                cur = psi(loads)
                improved = True
            else:
                for a in routing[i]:
                    loads[a] += d[i]
        if not improved:
            break
    return tuple(routing), loads


def main():
    seed, n_inst, outfn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    use_long = "--long" in sys.argv
    rng = random.Random(seed)
    out = open(outfn, "a")
    made = fails = 0
    while made < n_inst:
        if use_long:
            inst = long_layered(rng, f"mm-s{seed}-{made}")
        else:
            k = rng.choice([3, 4, 5])
            dp = tuple(rng.randint(1, 9) for _ in range(k))
            inst = gen.random_dag_instance(rng, rng.randint(7, 14),
                                           rng.uniform(0.25, 0.6), k,
                                           demands=dp,
                                           name=f"mm-s{seed}-{made}")
        if inst is None:
            continue
        made += 1
        order = inst.topo_order()
        succ = {v: [] for v in inst.nodes}
        for aid, (u, v) in enumerate(inst.arcs):
            succ[u].append((aid, v))
        reach = [reachable_to(inst, t) for t in inst.terminals]
        A = len(inst.arcs)
        dmax = float(inst.dmax)
        for trial in range(4):
            x = [0.0] * A
            for i in range(inst.k):
                ws = [rng.random() ** 2 for _ in range(6)]
                tot = sum(ws)
                for w in ws:
                    p = sample_path(inst, rng, i, succ, reach)
                    for a in p:
                        x[a] += float(inst.demands[i]) * w / tot
            start = tuple(sample_path(inst, rng, i, succ, reach)
                          for i in range(inst.k))
            routing, loads = mm_descend(inst, x, start, order, succ, reach)
            viol = max(abs(loads[a] - x[a]) for a in range(A)) - dmax
            if viol > 1e-6:
                fails += 1
                out.write(json.dumps({
                    "inst": inst.name, "arcs": A, "k": inst.k,
                    "viol": viol,
                    "inst_json": inst.to_json(
                        [round(v, 9) for v in x])}) + "\n")
                out.flush()
                print(f"*** H-mm FAIL {inst.name} viol={viol:.4f}",
                      flush=True)
        if made % 100 == 0:
            print(f"[{made}] fails={fails}", flush=True)
    out.write(json.dumps({"event": "done", "instances": made,
                          "trials": made * 4, "fails": fails}) + "\n")
    print(f"DONE {made} instances / {made*4} trials: H-mm fails {fails}")


if __name__ == "__main__":
    main()
