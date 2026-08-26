# External theorem boundary

This package is the canonical record for external results E01--E12.
The live proof checklist uses E01--E03 in
[`../../../REVIEW.md`](../../../REVIEW.md); the complete E01--E12 audit is
preserved in
[`../../../audits/all-results/REVIEW-ALL.md`](../../../audits/all-results/REVIEW-ALL.md).

- [`Proof.md`](Proof.md) fixes every quantified statement, source, scope,
  logical role, and non-implication.
- [`ExternalInputs.lean`](ExternalInputs.lean) gives exact finite-network
  interfaces for E01 and E02, fully proves E01, proves E02 necessity, and
  records conclusion/statement interfaces for MS4 and the Liu--Reis theorem.
- [`Formalization.md`](Formalization.md) states exactly what Lean does and
  does not verify.

E01 and E02 have self-contained project proofs and full exact Lean
formalizations; E02 includes its \(+\infty\)-upper extension.
E03--E12 remain published external theorems: their source statements were
checked directly, but their published proofs are not yet reproduced here or
claimed as Lean-verified. No theorem in this package is installed as a
custom axiom.
