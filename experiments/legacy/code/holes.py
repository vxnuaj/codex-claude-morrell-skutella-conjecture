"""Deep-hole microscope (first-principles instrument).

A "deep hole" is a fractional flow x at maximum l_inf-distance from the
unsplittable mesh -- for tight instances (t* = 0) it sits at distance
exactly d_max.  These are the extremal objects any proof must handle with
zero slack.  This tool:

  1. re-solves a corpus of tight instances with the exact-mode adversary
     (no sign-stop) to extract an optimal adversarial x*;
  2. catalogs the structure at x*: how many routings attain violation ~0,
     how many arcs are tight (deviation exactly +-d_max) under the best
     routing, whether tight arcs form chains/antichains (via reachability);
  3. tests hypothesis H1 (potential-descent) FROM x*: descend from many
     random starts on the adversarial x* and record any local minimum
     violating the bounds.

Usage: python3 holes.py <out.jsonl> <max_instances>
"""
import itertools
import json
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Adversary, routing_loads
from descend import descend
import gen


def arc_reach(inst):
    """reach[a][b] = True if head(a) can reach tail(b) (a before b)."""
    order = inst.topo_order()
    pos = {v: i for i, v in enumerate(order)}
    nreach = {v: {v} for v in inst.nodes}
    for v in reversed(order):
        for (u, w) in inst.arcs:
            if u == v:
                nreach[v] |= nreach[w]
    A = len(inst.arcs)
    R = [[False] * A for _ in range(A)]
    for a, (u, v) in enumerate(inst.arcs):
        for b, (u2, v2) in enumerate(inst.arcs):
            if a != b and u2 in nreach[v]:
                R[a][b] = True
    return R


def main():
    outfn = sys.argv[1]
    maxn = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    rng = random.Random(0)
    corpus = []
    # tight literature gadgets + tight structured families
    for k in (2, 3, 4, 5):
        corpus.append(gen.ms_fig3(k))
    for q in (2, 3, 4, 5):
        corpus.append(gen.dgg_fig5(q))
    for m in (3, 4):
        corpus.append(gen.ms_fig4(m, [4, 3, 2, 5][:m]))
    corpus.append(gen.k33_instance((4, 3, 2)))
    corpus.append(gen.double_chain(2, (4, 3, 2)))
    corpus.append(gen.double_chain(3, (2, 3, 3)))
    # random tight ones
    tried = 0
    while len(corpus) < maxn and tried < 4000:
        tried += 1
        inst = gen.random_dag_instance(rng, rng.randint(6, 9),
                                       rng.uniform(0.3, 0.7),
                                       rng.choice([3, 4]),
                                       name=f"hole-{tried}")
        if inst is None:
            continue
        try:
            inst.paths(max_paths_per_commodity=40)
        except RuntimeError:
            continue
        if inst.n_routings() > 20000:
            continue
        corpus.append(inst)

    out = open(outfn, "a")
    for inst in corpus:
        try:
            adv = Adversary(inst)
            res = adv.run(max_iters=80, time_limit=25, wall_budget=200,
                          lp_screen=False, sign_stop=False)
        except Exception as e:
            out.write(json.dumps({"inst": inst.name,
                                  "error": str(e)[:100]}) + "\n")
            continue
        if res["status"] != "holds" or "t" not in res:
            continue
        t = res["t"]
        if t < -1e-6:
            depth = "slack"      # not tight: hole shallower than d_max
        else:
            depth = "tight"      # hole at exactly d_max
        # recover x* from the last MILP solve is not stored by run();
        # re-solve final LP: use the adversary one more time with the
        # routings it converged on is complex -- instead re-run solve on
        # ALL routings for small instances to get argmax x*.
        paths = inst.paths()
        if inst.n_routings() > 4000:
            out.write(json.dumps({"inst": inst.name, "t": t,
                                  "depth": depth, "skip": "too big"}) + "\n")
            continue
        routings = list(itertools.product(*paths))
        sol = adv.solve(routings, time_limit=60, lp_screen=False,
                        sign_stop=False)
        if sol.get("status") != "ok":
            continue
        x = [0.0] * len(inst.arcs)
        for (i, p_id), v in sol["f"].items():
            for a in paths[i][p_id]:
                x[a] += v
        dmax = float(inst.dmax)
        # catalog best routings and tight arcs
        best_viol, n_best, tight_profile = None, 0, []
        for r in routings:
            y = routing_loads(inst, r)
            viol = max(max(float(y[a]) - x[a] - dmax,
                           x[a] - float(y[a]) - dmax)
                       for a in range(len(inst.arcs)))
            if best_viol is None or viol < best_viol - 1e-9:
                best_viol, n_best = viol, 1
                tight_profile = [a for a in range(len(inst.arcs))
                                 if abs(abs(float(y[a]) - x[a]) - dmax) < 1e-6]
            elif viol < best_viol + 1e-9:
                n_best += 1
        # chain structure of tight arcs
        R = arc_reach(inst)
        ta = tight_profile
        n_comparable = sum(1 for i2 in range(len(ta))
                           for j2 in range(i2 + 1, len(ta))
                           if R[ta[i2]][ta[j2]] or R[ta[j2]][ta[i2]])
        n_pairs = len(ta) * (len(ta) - 1) // 2
        # H1 at the adversarial x*: enumerate ALL local minima of Phi
        # exactly (a routing is a local min iff no single-commodity path
        # change strictly decreases Phi), and check the bounds at each.
        d = [float(dd) for dd in inst.demands]
        A = len(inst.arcs)

        def phi_of(y):
            return sum((y[a] - x[a]) ** 2 for a in range(A))

        n_locmin, h1_fail = 0, 0
        for r in routings:
            y = [0.0] * A
            for i2, p in enumerate(r):
                for a in p:
                    y[a] += d[i2]
            ph = phi_of(y)
            is_min = True
            for i2, pl in enumerate(paths):
                base = y[:]
                for a in r[i2]:
                    base[a] -= d[i2]
                for p2 in pl:
                    if p2 == r[i2]:
                        continue
                    y2 = base[:]
                    for a in p2:
                        y2[a] += d[i2]
                    if phi_of(y2) < ph - 1e-9:
                        is_min = False
                        break
                if not is_min:
                    break
            if is_min:
                n_locmin += 1
                viol = max(max(y[a] - x[a] - dmax, x[a] - y[a] - dmax)
                           for a in range(A))
                if viol > 1e-6:
                    h1_fail += 1
        out.write(json.dumps({
            "inst": inst.name, "k": inst.k, "arcs": len(inst.arcs),
            "demands": [str(d) for d in inst.demands],
            "t_star": round(t, 8), "depth": depth,
            "n_routings": len(routings),
            "best_viol_at_xstar": round(float(best_viol), 8),
            "n_best_routings": n_best,
            "n_tight_arcs": len(tight_profile),
            "tight_arc_comparable_pairs": f"{n_comparable}/{n_pairs}",
            "n_local_minima": n_locmin,
            "h1_violating_local_minima": h1_fail}) + "\n")
        out.flush()
        print(inst.name, depth, f"t*={t:.4f}",
              f"tight_arcs={len(tight_profile)}",
              f"locmins={n_locmin} H1-bad={h1_fail}", flush=True)
    print("HOLES DONE")


if __name__ == "__main__":
    main()
