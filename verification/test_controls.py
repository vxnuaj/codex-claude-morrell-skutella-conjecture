"""Positive controls for the MILP adversary.

If the adversary were broken (pruning too aggressive, wrong signs, decoder
bugs), it could silently report `holds` everywhere.  These controls shrink
the allowed deviation below d_max on the two literature tightness families,
where violations then MUST exist with exactly known magnitudes:

  * MS Fig. 3 (k=4): every routing has a deficit of k/(k+1) = 4/5 on some
    arc; with allowed deviation 1/2 the adversary must find
    t* = 4/5 - 1/2 = 0.3.
  * DGG Fig. 5 (q=4): the unit demand forces a surplus of 1 - 1/q = 3/4;
    with allowed deviation 1/2 the adversary must find t* = 1/4.

With the true bound d_max both instances must certify `holds` (they are
tight but not violated: t* = 0).
"""
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
LEGACY_CODE = REPO_ROOT / "experiments" / "legacy" / "code"
sys.path.insert(0, str(LEGACY_CODE))
import gen
from usflow import Adversary


def main():
    # (a) DETECTION under production defaults (sign-stop on): any positive
    # violation must be found; magnitude may be a sub-optimal incumbent.
    inst = gen.ms_fig3(4)
    adv = Adversary(inst)
    adv.dmax_val = 0.5
    res = adv.run(max_iters=60, time_limit=30)
    assert res["status"] == "candidate" and res["br_viol"] > 1e-6, res["status"]
    print(f"control 1a (MS Fig.3, defaults): detected viol={res['br_viol']:.4f} > 0 [OK]")

    # (b) EXACT MAGNITUDE with sign-stop off: optimum must be exactly 0.3
    adv = Adversary(inst)
    adv.dmax_val = 0.5
    res = adv.run(max_iters=60, time_limit=30, lp_screen=False, sign_stop=False)
    assert res["status"] == "candidate" and abs(res["br_viol"] - 0.3) < 1e-6, res["br_viol"]
    print("control 1b (MS Fig.3, exact mode): violation = 0.3 exactly     [OK]")

    inst2 = gen.dgg_fig5(4)
    adv2 = Adversary(inst2)
    adv2.dmax_val = 0.5
    res2 = adv2.run(max_iters=60, time_limit=30, lp_screen=False, sign_stop=False)
    assert res2["status"] == "candidate" and abs(res2["br_viol"] - 0.25) < 1e-6, res2["br_viol"]
    print("control 2 (DGG Fig.5, exact mode): violation = 0.25 exactly    [OK]")

    for inst3 in (gen.ms_fig3(4), gen.dgg_fig5(4)):
        r = Adversary(inst3).run()
        assert r["status"] == "holds", r
    print("regression (true bound d_max): both certify holds         [OK]")
    print("POSITIVE CONTROLS PASS")


if __name__ == "__main__":
    main()
