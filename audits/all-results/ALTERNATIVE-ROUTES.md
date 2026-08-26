# Alternative and unassembled \(k=3\) routes

The statements below are related to \(k=3\), but no currently audited
assembly makes all of them premises of the selected JS-by-regimes proof.
They therefore remain research resources rather than live dependencies.

## Global reformulations and rounding routes

- B09a: abstract splice-closed conjecture.
- B10--B11: corrected per-arc dichotomy and its conditional corollary.
- B11a: universal sharing-aware coupled feasibility.
- K14--K15a: fractional T3 witness and native no-gap sufficient route.

Proofs and Lean:

- [`../../proofs/Msverify/EstablishedBounds/`](../../proofs/Msverify/EstablishedBounds/)
- [`../../proofs/Msverify/K3/Core/`](../../proofs/Msverify/K3/Core/)

The implications already proved remain valid. The open universal premises
are alternative ways one might eventually prove \(k=3\); they are not
conjunctive obligations of the selected route.

## Carrier and safety tools awaiting an assembly

IDs:

K03, K04, K06, K06a, K07a, K22, K24, K25, K27, K29, K30, K35, K36.

Each exact statement and its proof/formalization status is retained in
[`REVIEW-ALL.md`](REVIEW-ALL.md). Canonical mathematical sources:

- [`../../proofs/Msverify/K3/Core/Proof.md`](../../proofs/Msverify/K3/Core/Proof.md)
- [`../../proofs/Msverify/K3/Core/Formalization.md`](../../proofs/Msverify/K3/Core/Formalization.md)

A future proof may promote one of these statements back into the live
graph, but only after adding an explicit edge and recomputing its full
dependency closure.

## Exact open faces of one proposed global JS architecture

IDs: K43, K44, K45.

Their exact Markdown statements and definition-only Lean encodings are in:

- [`../../proofs/Msverify/K3/Core/OpenFaces.md`](../../proofs/Msverify/K3/Core/OpenFaces.md)
- [`../../proofs/Msverify/K3/Core/OpenFaces.lean`](../../proofs/Msverify/K3/Core/OpenFaces.lean)

They are possible sufficient subtargets, not known necessary conditions
for JS and not an equivalent reformulation of Conjecture 1.

## Optional Q2 structural question

ID: Q2-08, existence of an absolute finite-cap deficit bound.

This question is open but is not a dependency of Q2. A direct
deficit-versus-relief proof may bypass it.

