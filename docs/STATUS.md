# Authoritative research status

Date: 2026-07-24

This is the sole live global status document. Proof-package READMEs give
local theorem status; files under `archive/` record historical status
only.

## Original conjecture

The Morell–Skutella conjecture remains **open** in general. No
counterexample is known in this project.

## Established results

- **Stage 0 external boundary audit: complete as an audit, not as full
  formalization.** E01 (integral max-flow/min-cut) and E02
  (Gale--Hoffman) now have self-contained, sign-checked project proofs.
  E03--E12 have exact source statements, scope audits, and explicit
  non-implications. The published proofs for E03--E12 are not reproduced,
  and none of E01--E12 is fully Lean-verified. In particular, the 2026
  transshipment paper gives separate upper and lower routings, not one
  two-sided routing; the current outerplanar congestion bound is
  \(2d_{\max}\), superseding \(18d_{\max}/5\). See the
  [`ExternalInputs` package](../proofs/Msverify/ExternalInputs/).
- **Theorem A (`k=2`): proved on paper.** The project contribution—the
  rounding reduction with the published Morell–Skutella Theorem 4 as an
  explicit hypothesis—is partially Lean-verified.
- **Theorem B (divisibility-chain demand tail): proved on paper.**
- **Theorems C/D/D′ (additive bounds): proved on paper.** In particular,
  the `k=3` case is known within `d_min/3` beyond the conjectured bound.
- **Theorem E (ordered splice-closed path-system equivalence): proved on
  paper.**
- **Corrected Theorem F′ (the `k=3` per-arc dichotomy): formally
  Lean-verified.** The original Theorem F was false as written; its
  unconditional window-sum bound, “nearest grid” gloss, and level-2 gap
  claim have exact counterexamples. The repaired necessity theorem and
  conditional constrained-rounding implication are proved. Universal
  coupled feasibility remains open, so this result does not prove
  `k=3`.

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

The Lean project compiles with zero `sorry`. It fully verifies corrected
Theorem F′ and its conditional constrained-rounding corollary. It also
verifies selected foundational cut identities, scalar safety algebra,
part of the units-of-`n` theorem, closing FINAL-CAP arithmetic, and the
project reduction for `k=2`. It now also verifies the exact finite-graph
Q2-04x/Q2-05/Q2-06/Q2-07 graph certificates. The Stage 0 package adds
exact finite-network interfaces and proved necessity/reduction lemmas, but
does not smuggle any external theorem in as an axiom. It does not verify
universal coupled feasibility, the full K3 manuscript, Q1, general Q2,
any Stage 0 theorem in full, or the general conjecture.

Exact paper-to-Lean scope is recorded in package-level
`Formalization.md` files.

## Evidence record

The repository retains thousands of exact instance certifications,
directed falsification campaigns, positive controls, and raw logs.
These constrain possible counterexamples and have refuted several proof
routes, but they do not prove the conjecture.
