"""Potential-descent lemma falsifier (first-principles instrument).

Hypothesis ladder for a swap-based proof of Conjecture 1:

  H1: every local minimum of Phi(routing) = sum_a (y_a - x_a)^2 under
      single-commodity re-routing (splice moves) satisfies the two-sided
      d_max bounds.
  H2: same, but local minima under single-commodity AND pair moves.

If H1 (or H2) survives massive falsification attempts, it becomes the
candidate lemma for a full proof (descent => existence).  Every failure is
recorded with full data -- failures are the raw material for understanding
the obstruction (or refining the potential).

Speed: a single-commodity best response w.r.t. Phi is a shortest-path
problem: moving commodity i to path P changes Phi by
   sum_{a in P} d_i * (d_i + 2*(yminus_a - x_a)),   yminus = loads without i,
so the best P minimizes a sum of arc weights (possibly negative) -- DAG
shortest path, O(|A|).  This scales to instances far beyond the MILP.

Usage: python3 descend.py <seed> <n_instances> <out.jsonl> [--pair]
"""
import json
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance, routing_loads
import gen


def sp_best_response(inst, order, succ, i, x, base):
    """Best path for commodity i minimizing Phi, via DAG shortest path.
    base = loads excluding commodity i (floats).  Returns arc tuple."""
    d = float(inst.demands[i])
    w = [d * (d + 2.0 * (base[a] - x[a])) for a in range(len(inst.arcs))]
    # DAG shortest path s -> t_i over arc weights w
    t = inst.terminals[i]
    INF = float("inf")
    dist = {v: INF for v in inst.nodes}
    par = {}
    dist[inst.source] = 0.0
    for v in order:
        if dist[v] == INF:
            continue
        for (aid, wnode) in succ[v]:
            nd = dist[v] + w[aid]
            if nd < dist[wnode] - 1e-15:
                dist[wnode] = nd
                par[wnode] = (aid, v)
    assert dist[t] < INF
    path = []
    v = t
    while v != inst.source:
        aid, u = par[v]
        path.append(aid)
        v = u
    return tuple(reversed(path))


def descend(inst, x, routing, order, succ, max_rounds=400):
    """Iterate single-commodity best responses to a local minimum of Phi."""
    k = inst.k
    A = len(inst.arcs)
    loads = [0.0] * A
    for i, p in enumerate(routing):
        for a in p:
            loads[a] += float(inst.demands[i])
    routing = list(routing)
    for _ in range(max_rounds):
        improved = False
        for i in range(k):
            d = float(inst.demands[i])
            for a in routing[i]:
                loads[a] -= d
            newp = sp_best_response(inst, order, succ, i, x, loads)
            if newp != routing[i]:
                # accept only strict improvement (guard fp noise)
                old_cost = sum(d * (d + 2 * (loads[a] - x[a]))
                               for a in routing[i])
                new_cost = sum(d * (d + 2 * (loads[a] - x[a]))
                               for a in newp)
                if new_cost < old_cost - 1e-9:
                    routing[i] = newp
                    improved = True
            for a in routing[i]:
                loads[a] += d
        if not improved:
            break
    return tuple(routing), loads


def pair_fix(inst, x, routing, order, succ):
    """Try pair moves: for each ordered pair (i, j), for each path of i,
    re-optimize j by shortest path; accept best joint improvement."""
    k = inst.k
    A = len(inst.arcs)
    d = [float(dd) for dd in inst.demands]
    paths = inst.paths()

    def phi(loads):
        return sum((loads[a] - x[a]) ** 2 for a in range(A))

    loads = [0.0] * A
    for i, p in enumerate(routing):
        for a in p:
            loads[a] += d[i]
    best_phi = phi(loads)
    routing = list(routing)
    improved_any = False
    for i in range(k):
        if len(paths[i]) > 200:
            continue
        for j in range(k):
            if i == j:
                continue
            base = loads[:]
            for a in routing[i]:
                base[a] -= d[i]
            for a in routing[j]:
                base[a] -= d[j]
            for pi in paths[i]:
                trial = base[:]
                for a in pi:
                    trial[a] += d[i]
                pj = sp_best_response(inst, order, succ, j, x, trial)
                for a in pj:
                    trial[a] += d[j]
                if phi(trial) < best_phi - 1e-9:
                    routing[i], routing[j] = pi, pj
                    loads = trial
                    best_phi = phi(trial)
                    improved_any = True
    return tuple(routing), loads, improved_any


def run_one(rng, inst, use_pair):
    order = inst.topo_order()
    succ = {v: [] for v in inst.nodes}
    for aid, (u, v) in enumerate(inst.arcs):
        succ[u].append((aid, v))
    paths = inst.paths()
    dmax = float(inst.dmax)
    # random fractional x via random path mixture
    x = [0.0] * len(inst.arcs)
    for i, pl in enumerate(paths):
        w = [rng.random() ** 2 for _ in pl]
        tot = sum(w)
        for p, wp in zip(pl, w):
            for a in p:
                x[a] += float(inst.demands[i]) * wp / tot
    # random start
    routing = tuple(rng.choice(pl) for pl in paths)
    routing, loads = descend(inst, x, routing, order, succ)
    viol = max(max(loads[a] - x[a] - dmax, x[a] - loads[a] - dmax)
               for a in range(len(inst.arcs)))
    h1_fail = viol > 1e-7
    h2_fail = None
    if h1_fail and use_pair:
        for _ in range(30):
            routing, loads, moved = pair_fix(inst, x, routing, order, succ)
            routing, loads = descend(inst, x, routing, order, succ)
            if not moved:
                break
        viol2 = max(max(loads[a] - x[a] - dmax, x[a] - loads[a] - dmax)
                    for a in range(len(inst.arcs)))
        h2_fail = viol2 > 1e-7
    return h1_fail, h2_fail, viol, x


def main():
    seed = int(sys.argv[1])
    n = int(sys.argv[2])
    outfn = sys.argv[3]
    use_pair = "--pair" in sys.argv
    rng = random.Random(seed)
    made = h1f = h2f = 0
    out = open(outfn, "a")
    while made < n:
        nn = rng.randint(7, 16)
        k = rng.choice([3, 3, 4, 4, 5, 6, 8])
        dp = tuple(rng.randint(1, 9) for _ in range(k))
        inst = gen.random_dag_instance(rng, nn, rng.uniform(0.2, 0.6), k,
                                       demands=dp,
                                       name=f"desc-s{seed}-{made}")
        if inst is None:
            continue
        try:
            paths = inst.paths(max_paths_per_commodity=400)
        except RuntimeError:
            continue
        made += 1
        # several random (x, start) trials per instance
        for trial in range(4):
            h1_fail, h2_fail, viol, x = run_one(rng, inst, use_pair)
            if h1_fail:
                h1f += 1
                rec = {"inst": inst.name, "n": len(inst.nodes),
                       "arcs": len(inst.arcs), "k": k,
                       "demands": list(dp), "trial": trial,
                       "viol": viol, "h2_fail": h2_fail,
                       "x": [round(v, 6) for v in x]}
                if h2_fail:
                    h2f += 1
                    rec["inst_json"] = inst.to_json()
                out.write(json.dumps(rec) + "\n")
                out.flush()
        if made % 200 == 0:
            print(f"[{made}] H1 fails: {h1f}, H2 fails: {h2f}", flush=True)
    out.write(json.dumps({"event": "done", "instances": made,
                          "trials": made * 4, "h1_fails": h1f,
                          "h2_fails": h2f}) + "\n")
    print(f"DONE {made} instances / {made*4} trials: "
          f"H1 fails {h1f}, H2 fails {h2f}")


if __name__ == "__main__":
    main()
