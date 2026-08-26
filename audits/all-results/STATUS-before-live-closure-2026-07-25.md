# Authoritative research status

Date: 2026-07-24

This is the sole live global status document. Proof-package READMEs give
local theorem status; files under `archive/` record historical status
only.

## Original conjecture

The Morell–Skutella conjecture remains **open** in general. No
counterexample is known in this project.

## Established results

- **Stage 0 external boundary audit: complete.** E01 (integral
  max-flow/min-cut) and E02
  (Gale--Hoffman, including \(+\infty\) upper bounds) are
  self-containedly proved and fully Lean-verified.
  E03--E12 have exact source statements, scope audits, and explicit
  non-implications. The published proofs for E03--E12 are not reproduced,
  and E03--E12 are not fully Lean-verified. In particular, the 2026
  transshipment paper gives separate upper and lower routings, not one
  two-sided routing; the current outerplanar congestion bound is
  \(2d_{\max}\), superseding \(18d_{\max}/5\). See the
  [`ExternalInputs` package](../proofs/Msverify/ExternalInputs/).
- **Stage 1 foundations: complete.** F01 and F03--F11 have formal
  Markdown proofs and exact full Lean formalizations. F02 is the
  source-audited published DAG path-decomposition input and appears in Lean
  only as an explicit witness argument. Obsolete F12--F14 have no live
  downstream dependency and are retired N/A, with their history preserved.
  See the
  [`Foundations` package](../proofs/Msverify/Foundations/).
- **Stage 2 established results: complete.** B01--B17 have been audited
  statement by statement. Every closed project-owned result has a formal
  Markdown proof/refutation and an exact full zero-`sorry` Lean
  formalization/certificate. This includes Theorem A (`k=2`), the
  divisibility-chain-tail theorem, the exact residual and additive bounds,
  the strict \(d_{\max}+d_{\min}\) and sharpened
  \(d_{\max}+d_{\min}/3\) bounds, the ordered splice-closed equivalence
  through an honest transition DAG, the structural propositions, both
  cost-conjecture refutations, and the counterexample-location
  composition. Published MS4 and the planar/series-parallel theorems remain
  explicit premises, never Lean axioms. B15a is an action-closed external
  equivalence. B09a (the abstract conjecture itself) and B11a (universal
  coupled feasibility) remain open and are defined without proof
  constants.
- **Corrected Theorem F′ (the `k=3` per-arc dichotomy): formally
  Lean-verified.** The original Theorem F was false as written; its
  unconditional window-sum bound, “nearest grid” gloss, and level-2 gap
  claim have exact counterexamples. The repaired necessity theorem and
  conditional constrained-rounding implication are proved. Universal
  coupled feasibility remains open, so this result does not prove
  `k=3`.
- **Stage 3 support-layer audit: complete as an audit, not as a proof of
  `k=3`.** Every K01--K46 entry and retained subentry has an explicit
  statement, dependency, adversarial, proof/formalization, and
  certification disposition. All 34 items classified **proven** or
  **false** through K42 have a rigorous Markdown proof or refutation and
  exact full Lean verification. Obsolete items are N/A, not completed
  theorem claims. The nine genuine open items are K15a, K17, K26, K28,
  K30, K35, and K43--K45. K31 and K46 are retired as unformulated
  historical mechanisms rather than counted as theorems. Exact definition-only Lean
  statements for K43--K45 are in
  [`OpenFaces.lean`](../proofs/Msverify/K3/Core/OpenFaces.lean).
- **Stage 4 historical-program audit: complete.** Every H01--H29 item has
  an explicit statement/disposition and completed applicable checklist.
  Surviving local facts have formal Markdown and zero-`sorry` Lean proofs;
  precisely stated false claims have standalone exact certificates and
  Lean refutations. H03 includes the relative generic-density argument,
  and H04/H06/H07/H16/H18/H21 have full graph-flow certificates rather
  than scalar-only kernels. Under-specified algorithms and invalid proof
  ladders are retired N/A. No Stage 4 route is a live dependency of joint
  selection. See the
  [`Historical` package](../proofs/Msverify/K3/Historical/).

The complete compendium is
[`proofs/Msverify/EstablishedBounds/Proof.md`](../proofs/Msverify/EstablishedBounds/Proof.md).
The authoritative corrected proof is
[`proofs/Msverify/EstablishedBounds/TheoremF.md`](../proofs/Msverify/EstablishedBounds/TheoremF.md).

## The `k=3`, `m=1`, `q=1` program

- **Q1 / Lemma OM (S2X-q1 and PC1(d)): proved on paper, internally
  audited, pending external specialist review.**
- Q1 is not Lean-verified. Its exact finite gates are computational
  evidence, not its all-length proof.
- **Q2 / PC2 (multi-relief covering induction): open.** Exact
  graph-flow certificates refute both the deficit-one and deficit-two
  auxiliary lemmas. The claim that no absolute constant can bound
  finite-cap deficits was unsupported and is withdrawn; the precisely
  quantified constant-bound question remains open. The general
  covering theorem must couple deficit to relief available from one
  possibly weaving path.
- Therefore the `m=1,q=1` case, `k=3`, and the general conjecture are
  **not proved**.

The complete Q1 proofs are indexed at
[`proofs/Msverify/K3/Q1/README.md`](../proofs/Msverify/K3/Q1/README.md).
The remaining open program is indexed at
[`research/K3/Q2/README.md`](../research/K3/Q2/README.md).
The completed deficit auxiliary audit is
[`proofs/Msverify/K3/Q2/DeficitBounds.md`](../proofs/Msverify/K3/Q2/DeficitBounds.md).

## Formal verification

The Lean project compiles with zero `sorry` and no project-defined axioms.
It fully verifies the live Stage 1 foundation layer and every closed
project-owned Stage 2 result. The Stage 2 cost certificates use kernel
`decide`, not `native_decide`; an axiom audit reports only Lean/mathlib's
standard `propext`, `Classical.choice`, and `Quot.sound`. It fully verifies
all 34 Stage 3 entries classified proven or false through K42, including
graph-level FINAL-CAP in both regimes and every exact counterexample in
that range. K43--K45 are definitions, not proofs. It also verifies every
applicable Stage 4 local lemma and exact refutation; the independent UV
gate replays all finite Stage 4 certificates with rational arithmetic. It
also verifies the exact finite-graph
Q2-04x/Q2-05/Q2-06/Q2-07 graph certificates. The Stage 0 package fully
verifies E01 and E02 and adds exact interfaces for E03--E12,
without smuggling any external theorem in as an axiom. It does not verify
B09a, universal coupled feasibility, the full K3 manuscript, Q1, general
Q2, E03--E12 in full, or the general conjecture.

Exact paper-to-Lean scope is recorded in package-level
`Formalization.md` files.

## Evidence record

The repository retains thousands of exact instance certifications,
directed falsification campaigns, positive controls, and raw logs.
These constrain possible counterexamples and have refuted several proof
routes, but they do not prove the conjecture.
