/-
# LemmaOM.lean — the two graph-level Q1 conclusions

This module is the public Q1 entry point.  It combines the independently
formalized S2X-q1 carrier theorem and the residual designated-cap PC1(d)
carrier theorem.  Neither conclusion uses a finite-length gate.
-/
import Msverify.K3.Q1.S2XCorrespondence
import Msverify.K3.Q1.PC1Correspondence

namespace Msverify

open K3Instance K3FractionalFlow

variable {V A : Type*} [Fintype V] [Fintype A]
variable [DecidableEq V] [DecidableEq A]
variable {tail head : A → V}
variable {I : K3Instance tail head}

namespace K3.Q1

/-- **Q1 / Lemma OM.**  In the open `m=q=1` regime:

1. the S2X-q1 upper profile has an integral absorbed carrier; and
2. every mid arc entering the third-terminal-unreachable region can be
   designated with PC1 cap one while retaining the other CAP-M1 caps.

This is exactly the conjunction called Lemma OM in the paper proof.
It does not assert Q2, joint selection, or the `k=3` conjecture. -/
theorem lemmaOM
    (X : K3FractionalFlow tail head I)
    (hdec : ∀ i,
      PathDecomposition tail head I.source (I.terminal i)
        (I.demand i) (X.commodity i))
    (hm : I.m = 1) (hq : I.q = 1)
    (hopen : I.OpenRegime) :
    Nonempty (S2XCappedCarrier X) ∧
      ∀ capArc,
        X.Mid capArc →
        head capArc ∈
          unreachableRegion
            (tail := tail) (head := head) (I.terminal 2) →
        Nonempty (PC1CappedCarrier X capArc) := by
  refine ⟨s2x_q1 X hdec hm hq hopen, ?_⟩
  intro capArc hcapMid hhead
  exact pc1_q1
    X hdec hm hq hopen capArc hcapMid hhead

end K3.Q1

end Msverify
