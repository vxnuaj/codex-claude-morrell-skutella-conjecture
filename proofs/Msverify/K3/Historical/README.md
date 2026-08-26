# Stage 4 historical programs

This directory is the certification package for historical items
H01--H29, whose complete checklists are preserved in
[`../../../../audits/all-results/REVIEW-ALL.md`](../../../../audits/all-results/REVIEW-ALL.md).
It is deliberately separated from `K3/Core`: none of the historical
routes is a live dependency of the current joint-selection program.

- [`Proof.md`](Proof.md) gives complete paper proofs for H01, H02, H03,
  H10, H11, H12, H15, and the conditional implication H19.
- [`Counterexamples.md`](Counterexamples.md) gives self-contained exact
  certificates for H04, H06, H07, H16, H18, H21, and the precise
  pattern-matrix claim retained under H28.
- [`RetiredRoutes.md`](RetiredRoutes.md) records why H05, H08, H09,
  H13, H14, H17, H20, H22--H27, and H29 are obsolete rather than live
  mathematical obligations.
- [`Formalization.md`](Formalization.md) maps every applicable item to
  its Lean declaration.
- [`Proofs.lean`](Proofs.lean) verifies the valid lemmas, including
  H03's full affine-avoidance and relative-density reduction.
- [`Counterexamples.lean`](Counterexamples.lean) verifies the compact
  arithmetic kernels, while
  [`GraphCertificates.lean`](GraphCertificates.lean) verifies the full
  DAG/flow/path or mixture statements for H04, H06, H07, and H16.
- [`WindowCutCertificates.lean`](WindowCutCertificates.lean) derives the
  H18/H21 windows and capped-carrier contradiction from a complete
  rational K3 graph-flow instance.
- [`verification/stage4_exact.py`](verification/stage4_exact.py)
  independently checks all finite certificates using
  `fractions.Fraction`.

The package does **not** prove `k=3`, native no-gap, Q2, or joint
selection.  Computational findings retained from the archive remain
evidence only unless one of the exact certificates here replaces them.
