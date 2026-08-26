# Q1 — Lemma OM

**Status:** proved on paper, internally audited, exactly graph-level
Lean-verified, and repository-certified; external specialist review
pending.

Q1 consists of two separately modeled branches:

- [`S2X.md`](S2X.md): placement-complete S2X-q1 coverage for all word
  lengths;
- [`PC1D.md`](PC1D.md): the separate designated-exit correspondence and
  terminal-thread proof for residual PC1(d).

Supporting and review material:

- [`Proof.md`](Proof.md), the certification-grade exact theorem and
  proof chain
- [`CoverageAppendix.md`](CoverageAppendix.md)
- [`reviews/InternalAudit.md`](reviews/InternalAudit.md)
- [`reviews/ExternalReviewPacket.md`](reviews/ExternalReviewPacket.md),
  the prepared adversarial handoff; it has not yet been sent
- [`verification/`](verification/)
- [`Formalization.md`](Formalization.md)
- [`LemmaOM.lean`](LemmaOM.lean), the public formal theorem
- [`S2XCorrespondence.lean`](S2XCorrespondence.lean) and
  [`PC1Correspondence.lean`](PC1Correspondence.lean), the two
  graph-to-carrier proofs

The Markdown files above are complete formal notes; this README only
indexes them. The Lean proofs quantify arbitrary finite ordered words
and do not use the finite verification bounds. Q2 remains open, so Q1
does not prove joint selection, the `m=1,q=1` case, \(k=3\), or the
general conjecture.
