# External theorem boundary

This package is the canonical Stage 0 record for the external results
E01--E12 in [`../../../REVIEW.md`](../../../REVIEW.md).

- [`Proof.md`](Proof.md) fixes every quantified statement, source, scope,
  logical role, and non-implication.
- [`ExternalInputs.lean`](ExternalInputs.lean) gives exact finite-network
  interfaces for E01 and E02, proves the easy necessity direction, and
  records conclusion/statement interfaces for MS4 and the Liu--Reis theorem.
- [`Formalization.md`](Formalization.md) states exactly what Lean does and
  does not verify.

E01 and E02 have self-contained project proofs. E03--E12 remain published
external theorems: their source statements were checked directly, but their
published proofs are not reproduced here and are not claimed as
Lean-verified. No theorem in this package is installed as a custom axiom.
