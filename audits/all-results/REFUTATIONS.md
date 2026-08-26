# Exact refutations outside the live dependency closure

False route-statements are retained so they cannot be silently reused.
They are not dependencies of any live theorem.

## Established-bounds and cost layer

- B10x: original uncorrected Theorem F.
- B14: Goemans cost conjecture on the exact finite instance.
- B15: Morell--Skutella Conjecture 2.

Markdown and Lean:
[`../../proofs/Msverify/EstablishedBounds/`](../../proofs/Msverify/EstablishedBounds/).

## K3 core route failures

IDs: K05, K23, K38, K39, K41, K42.

Canonical packages:

- [`../../proofs/Msverify/K3/Core/Counterexamples.md`](../../proofs/Msverify/K3/Core/Counterexamples.md)
- [`../../proofs/Msverify/K3/Core/Counterexamples.lean`](../../proofs/Msverify/K3/Core/Counterexamples.lean)
- [`../../proofs/Msverify/K3/Core/CapCounterexamples.lean`](../../proofs/Msverify/K3/Core/CapCounterexamples.lean)
- [`../../proofs/Msverify/K3/Core/HistoricalCounterexamples.lean`](../../proofs/Msverify/K3/Core/HistoricalCounterexamples.lean)

Each refutes only its literal route statement, not Conjecture 1.

## Historical Stage 4 failures

IDs: H04, H06, H07, H16, H18, H21, H28.

Standalone formal note and Lean certificates:

- [`../../proofs/Msverify/K3/Historical/Counterexamples.md`](../../proofs/Msverify/K3/Historical/Counterexamples.md)
- [`../../proofs/Msverify/K3/Historical/Counterexamples.lean`](../../proofs/Msverify/K3/Historical/Counterexamples.lean)
- [`../../proofs/Msverify/K3/Historical/GraphCertificates.lean`](../../proofs/Msverify/K3/Historical/GraphCertificates.lean)
- [`../../proofs/Msverify/K3/Historical/WindowCutCertificates.lean`](../../proofs/Msverify/K3/Historical/WindowCutCertificates.lean)

## Superseded Q1 statements

IDs: Q1-05, Q1-09, Q1-13, Q1-13a, Q1-13b.

Exact counterexamples remain in the Q1 proof/review corpus and the
comprehensive checklist:

- [`../../proofs/Msverify/K3/Q1/`](../../proofs/Msverify/K3/Q1/)
- [`REVIEW-ALL.md`](REVIEW-ALL.md)

They are not formalization obligations of the final enhanced-run Q1 proof.

## Q2 deficit overclaims

IDs: Q2-04x, Q2-05, Q2-07.

Formal notes, Lean certificates, and exact Python replay:

- [`../../proofs/Msverify/K3/Q2/DeficitBounds.md`](../../proofs/Msverify/K3/Q2/DeficitBounds.md)
- [`../../proofs/Msverify/K3/Q2/DeficitBounds.lean`](../../proofs/Msverify/K3/Q2/DeficitBounds.lean)
- [`../../research/K3/Q2/verification/deficit_cluster_exact.py`](../../research/K3/Q2/verification/deficit_cluster_exact.py)

Q2 itself is not refuted.

