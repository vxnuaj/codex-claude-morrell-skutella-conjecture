"""Extract and dump slack-0 violated cuts (thin count == deficit).

These are the extremal configurations for (alpha'-a); the proof must be
exact on them. Dumps complete per-arc data for study.

Usage: python3 tightcut.py <max_dumps> <sstar-log.jsonl> [...]
"""
import json
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance
from sstar import (flow_from_pw, window_data, node_supply, sstar_nbounds,
                   hoffman_violations)

F = Fraction


def dump_cut(inst, chain, x, x1, x2, x3, P3, mask, deficit, out):
    e1v, e2v, e3v = chain
    c = e2v
    d = inst.demands
    r1, r2 = d[0] - e1v, d[1] - e2v
    nodes = list(inst.nodes)
    idx = {v: i for i, v in enumerate(nodes)}
    A = len(inst.arcs)
    xp, wU, wL, p1, p2 = window_data(inst, chain, x, x1, x2)
    nlo, nhi = sstar_nbounds(inst, chain, xp, wU, wL, P3)
    inP3 = set(P3)
    S = {v for v in nodes if mask >> idx[v] & 1}
    out.append(f"== inst {inst.name} demands {[str(v) for v in d]} "
               f"chain {[str(v) for v in chain]} "
               f"rho1={r1} rho2={r2} q={int(e1v/e2v)} m={int(e2v/e3v)}")
    out.append(f"   cut S = {sorted(str(v) for v in S)}  deficit={deficit}")
    for kind in ("OUT", "IN"):
        for a, (u, v) in enumerate(inst.arcs):
            is_out = u in S and v not in S
            is_in = v in S and u not in S
            if (kind == "OUT") != is_out or (kind == "IN") != (not is_out
                                                              and is_in):
                continue
            beta = xp[a] - (e3v if a in inP3 else 0)
            r = beta % c if beta >= 0 else (beta % c)
            status = []
            if is_out:
                if beta < wU[a]:
                    status.append("THIN")
                elif r < wU[a]:
                    status.append("fatFD")
            else:
                if beta > c - wL[a] and r > c - wL[a]:
                    status.append("fUP")
                if beta < 0:
                    status.append("P3neg")
            out.append(
                f"   {kind} a{a} {u}->{v} beta={beta} (={float(beta):.3f}) "
                f"r={r} w={float(wU[a]):.3f} l={float(wL[a]):.3f} "
                f"p1={float(p1[a]):.3f} p2={float(p2[a]):.3f} "
                f"x3={float(x[a]-x1[a]-x2[a]):.3f} "
                f"nlo={nlo[a]} nhi={nhi[a]} P3={'Y' if a in inP3 else 'n'} "
                f"{','.join(status)}")
    out.append("")


def main():
    max_dumps = int(sys.argv[1])
    dumps = 0
    out = []
    stats = {}
    for fn in sys.argv[2:]:
        for line in open(fn):
            if dumps >= max_dumps:
                break
            r = json.loads(line)
            if r.get("event") == "done" or r.get("sstar_feasible", True):
                continue
            inst, _ = Instance.from_json(r["inst_json"])
            chain = tuple(F(v) for v in r["chain"])
            pw = [[F(w) for w in wl] for wl in r["pw"]]
            x, x1, x2 = flow_from_pw(inst, pw)
            xp, wU, wL, p1, p2 = window_data(inst, chain, x, x1, x2)
            b = node_supply(inst, chain)
            nodes = list(inst.nodes)
            idx = {v: i for i, v in enumerate(nodes)}
            A = len(inst.arcs)
            for P3 in inst.paths()[2]:
                nlo, nhi = sstar_nbounds(inst, chain, xp, wU, wL, P3)
                if any(nlo[a] > nhi[a] for a in range(A)):
                    continue
                inP3 = set(P3)
                for nt, deficit, mask in hoffman_violations(
                        inst, nlo, nhi, b, cap_list=10 ** 6):
                    thin = 0
                    for a, (u, v) in enumerate(inst.arcs):
                        if u in nt and v not in nt:
                            beta = xp[a] - (e3 if a in inP3 else 0) \
                                if (e3 := chain[2]) is not None else 0
                            if beta < wU[a]:
                                thin += 1
                    key = (deficit, thin)
                    stats[key] = stats.get(key, 0) + 1
                    if thin == deficit and dumps < max_dumps:
                        x3 = [x[a] - x1[a] - x2[a] for a in range(A)]
                        dump_cut(inst, chain, x, x1, x2, x3, P3, mask,
                                 deficit, out)
                        dumps += 1
    print("\n".join(out))
    print("(deficit, thin) histogram:", dict(sorted(stats.items())))


if __name__ == "__main__":
    main()
