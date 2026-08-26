# Independent certified results

These results are mathematically retained and remain certified at the
status recorded in [`REVIEW-ALL.md`](REVIEW-ALL.md), but they are not
premises of the selected target-rooted \(k=3\) proof.

## Published context outside the live boundary

IDs: E04--E12.

Exact statements, scopes, sources, and interfaces:
[`../../proofs/Msverify/ExternalInputs/`](../../proofs/Msverify/ExternalInputs/).

E07/E08 constrain the location of a possible counterexample; E09 concerns
cost transfer; the others are one-sided, factor-two, or special-graph
theorems. None proves a node in the selected JS route.

## General flow infrastructure

ID: F03.

The scaling/summing theorem and Lean declarations remain in
[`../../proofs/Msverify/Foundations/`](../../proofs/Msverify/Foundations/).
They remain available as implementation infrastructure but are not a
separate node of the current proof closure.

## Established results not used by the selected route

IDs: B03, B06--B09, B12--B17, including B15a.

Complete Markdown proofs, formalization correspondence, and Lean files:
[`../../proofs/Msverify/EstablishedBounds/`](../../proofs/Msverify/EstablishedBounds/).

This group includes:

- Conjecture 1 for \(k=2\);
- the general additive and \(k=3\) approximation bounds;
- the ordered splice-closed equivalence;
- structural antichain/overlap results;
- the cost and convex-hull counterexample results;
- the finite cost-instance theorem; and
- necessary location restrictions on a hypothetical counterexample.

They may belong in a broader partial-results paper, but not in the proof
section of a paper whose sole theorem is the selected \(k=3\) route.

## Finite and auxiliary Q2 facts

ID: Q2-06.

The fact that PC2 holds on the finite `nu3-ferry` instance remains
Markdown- and Lean-certified in
[`../../proofs/Msverify/K3/Q2/`](../../proofs/Msverify/K3/Q2/). It is a
regression certificate, not a general theorem dependency.

