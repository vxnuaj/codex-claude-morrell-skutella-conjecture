# Q1 — Lemma OM

**Status:** proved on paper, internally audited, pending external
specialist review.

Q1 consists of two separately modeled branches:

- [`S2X.md`](S2X.md): placement-complete S2X-q1 coverage for all word
  lengths;
- [`PC1D.md`](PC1D.md): the separate designated-exit correspondence and
  terminal-thread proof for residual PC1(d).

Supporting and review material:

- [`CoverageAppendix.md`](CoverageAppendix.md)
- [`reviews/InternalAudit.md`](reviews/InternalAudit.md)
- [`verification/`](verification/)
- [`Formalization.md`](Formalization.md)

The Markdown files above are complete paper proofs; this README only
indexes them. Q1 is not Lean-verified. Q2 remains open, so Q1 does not
prove the `m=1,q=1` case, K3, or the general conjecture.
