"""Settle the strict-vs-weak gap in the long-graph local-search refutation.

Referee point: "descent stuck at a violating configuration" certifies a
violating WEAK local minimum (no strictly improving move); Fact 2's
hypothesis concerns STRICT local minima (every move strictly worsens).
These differ by zero-slack (equal-potential) moves.

For each robust certificate (instance, x): re-run strict descent from many
random starts; at every violating terminus, compute the exact improvement
slack
    slack = min over commodities i, over alternative paths P' != P_i of
            w^i(P') - w^i(P_i),
computed via two DAG shortest-path passes per commodity (min over arcs
b not in P_i of  dist_s(tail b) + w_b + dist_{t_i}(head b) - w(P_i)).
slack > 0  <=>  the terminus is a STRICT local minimum: Fact 2's
hypothesis is then genuinely refuted (report the slack).
slack == 0 => only weak-descent algorithms are refuted by this terminus.

Output: distribution of slacks; the best (largest-slack) violating
terminus per certificate.
"""
import json
import glob
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance
from descend import descend
from descend_long import reachable_to, sample_path


def strict_slack(inst, x, routing, order, succ, reach):
    """Min over commodities of (best alternative cost - current cost)."""
    A = len(inst.arcs)
    d = [float(dd) for dd in inst.demands]
    loads = [0.0] * A
    for i, p in enumerate(routing):
        for a in p:
            loads[a] += d[i]
    delta = [loads[a] - x[a] for a in range(A)]
    total_slack = None
    for i in range(inst.k):
        Pset = set(routing[i])
        w = [2 * delta[a] + d[i] - (2 * d[i] if a in Pset else 0.0)
             for a in range(A)]
        cost_P = sum(w[a] for a in routing[i])
        t = inst.terminals[i]
        # forward dists from s
        INF = float("inf")
        fd = {v: INF for v in inst.nodes}
        fd[inst.source] = 0.0
        for v in order:
            if fd[v] == INF:
                continue
            for (aid, wn) in succ[v]:
                if wn in reach[i] or wn == t:
                    fd[wn] = min(fd[wn], fd[v] + w[aid])
        # backward dists to t_i
        bd = {v: INF for v in inst.nodes}
        bd[t] = 0.0
        for v in reversed(order):
            for (aid, wn) in succ[v]:
                if bd[wn] < INF:
                    bd[v] = min(bd[v], w[aid] + bd[wn])
        best_dev = INF
        for b, (u, vv) in enumerate(inst.arcs):
            if b in Pset:
                continue
            if fd[u] < INF and bd[vv] < INF:
                best_dev = min(best_dev, fd[u] + w[b] + bd[vv])
        if best_dev == INF:
            continue   # commodity has a unique path; no alternatives
        sl = best_dev - cost_P
        total_slack = sl if total_slack is None else min(total_slack, sl)
    return total_slack if total_slack is not None else float("inf")


def main():
    rng = random.Random(0)
    certs = []
    for fn in (glob.glob("../results/h1lp2-smoke*.jsonl") +
               glob.glob("../results/h1lp2-long-*.jsonl")):
        for line in open(fn):
            d = json.loads(line)
            if "inst_json" in d:
                certs.append(d)
    print(f"{len(certs)} robust certificates")
    n_strict = n_weak_only = 0
    best_overall = (0.0, None)
    for ci, d in enumerate(certs):
        inst, xr = Instance.from_json(d["inst_json"])
        x = [float(v) for v in xr]
        order = inst.topo_order()
        succ = {v: [] for v in inst.nodes}
        for aid, (u, v) in enumerate(inst.arcs):
            succ[u].append((aid, v))
        reach = [reachable_to(inst, t) for t in inst.terminals]
        A = len(inst.arcs)
        dmax = float(inst.dmax)
        best_slack_here = None
        for _ in range(12):
            start = tuple(sample_path(inst, rng, i, succ, reach)
                          for i in range(inst.k))
            routing, loads = descend(inst, x, list(start), order, succ,
                                     max_rounds=2000)
            viol = max(max(loads[a] - x[a] - dmax, x[a] - loads[a] - dmax)
                       for a in range(A))
            if viol <= 1e-6:
                continue
            sl = strict_slack(inst, x, routing, order, succ, reach)
            if best_slack_here is None or sl > best_slack_here:
                best_slack_here = sl
        if best_slack_here is None:
            continue
        if best_slack_here > 1e-6:
            n_strict += 1
            if best_slack_here > best_overall[0]:
                best_overall = (best_slack_here, d["inst"])
        else:
            n_weak_only += 1
    print(f"certificates with a violating STRICT local min "
          f"(slack > 1e-6): {n_strict}")
    print(f"certificates where all violating termini have zero-slack "
          f"moves (weak only): {n_weak_only}")
    if best_overall[1]:
        print(f"largest strict slack: {best_overall[0]:.6f} on "
              f"{best_overall[1]}")


if __name__ == "__main__":
    main()
