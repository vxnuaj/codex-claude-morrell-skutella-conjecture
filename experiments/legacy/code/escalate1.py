"""Escalate the (alpha'-a) refutation flows (extreme-demand regime).

For each failing flow from the alphastress small-graph campaign:
  1. EXACT check: does a final-good routing exist at all?
     (min_max_violation over all routings, Fraction arithmetic.
      If > 0 anywhere -> Conjecture 1 counterexample candidate!)
  2. SL-2 ladder in this regime: plain SL-2 (hard lower windows,
     pairing-avoidance), SL-2R (capped), SL-2R'' (P3-avoidance too).
  3. SL-2L: NEW rung -- allow LOWER-window violations too, each
     neutralized by the original S** mechanism (2 in S(a): the arc lies
     on P2), with final-goodness enforced exactly.

Usage: python3 escalate1.py <astress-fail.jsonl> [...]
"""
import json
import sys
from fractions import Fraction

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from usflow import Instance, min_max_violation
from sstar import flow_from_pw
from sl2 import build_sl2_milp, exact_verify_witness
from e1 import make_chain

F = Fraction


def main():
    n = 0
    summary = []
    for fn in sys.argv[1:]:
        for line in open(fn):
            r = json.loads(line)
            if r.get("event") == "done" or "inst_json" not in r:
                continue
            inst, _ = Instance.from_json(r["inst_json"])
            ds = [F(v) for v in r["demands"]]
            inst.demands = ds
            chain = make_chain(ds, "floor")
            if "pw" in r:
                pw = [[F(w) for w in wl] for wl in r["pw"]]
                x, x1, x2 = flow_from_pw(inst, pw)
            else:
                x = [F(v) for v in r["x"]]
                x1 = [F(v) for v in r["x1"]]
                x2 = [F(v) for v in r["x2"]]
            n += 1
            # 1. exact final-good existence (skip if routings explode)
            try:
                viol = min_max_violation(inst, x, max_routings=3_000_000)
                fg = "FINAL-GOOD-EXISTS" if viol <= 0 else \
                    f"*** NO FINAL-GOOD ROUTING: viol={viol} ***"
            except RuntimeError:
                fg = "fg-untested(too-many-routings)"
            # 2. ladder
            outc = {}
            for name, kw in (("SL-2", {}),
                             ("SL-2R", {"capped_o": True}),
                             ("SL-2R''", {"capped_o": True,
                                          "forbid_p3o": True})):
                infeas, wit, st = build_sl2_milp(inst, chain, x, x1, x2,
                                                 **kw)
                if wit is not None:
                    ok, why, stats = exact_verify_witness(
                        inst, chain, x, x1, x2, wit)
                    outc[name] = "ok" if ok else f"exact-fail({why})"
                    if ok:
                        outc[name] += f"|O|={stats['n_o']}"
                else:
                    outc[name] = "INFEASIBLE" if infeas else st
            line_out = (f"{r['inst']} trial{r.get('trial')} d={r['demands']}"
                        f" {fg} | " +
                        " ".join(f"{k}:{v}" for k, v in outc.items()))
            print(line_out, flush=True)
            summary.append((fg.startswith("FINAL"), outc))
    n_fg = sum(1 for a, _ in summary if a)
    print(f"\n{n} flows: final-good exists on {n_fg}/{n}")
    for name in ("SL-2", "SL-2R", "SL-2R''"):
        oks = sum(1 for _, o in summary if o[name].startswith("ok"))
        inf = sum(1 for _, o in summary if o[name] == "INFEASIBLE")
        print(f"  {name}: ok={oks} infeasible={inf} "
              f"other={len(summary) - oks - inf}")


if __name__ == "__main__":
    main()
