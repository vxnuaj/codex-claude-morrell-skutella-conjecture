# Established theorem compendium

[`Proof.md`](Proof.md) contains the complete statements and paper
proofs of Theorems A, B, C, D/D′, E, the structural propositions,
the exact cost separation, and the counterexample-location corollary.
Its historical Theorem F section has been superseded after a fresh audit
found false arithmetic in parts (3)--(4).

The authoritative replacement is
[`TheoremF.md`](TheoremF.md), with exact Lean formalization in
[`TheoremF.lean`](TheoremF.lean) and correspondence in
[`Formalization.md`](Formalization.md). It proves the corrected
per-arc necessity theorem and the conditional constrained-rounding
reduction. It does not prove the still-open universal coupled-feasibility
premise or the \(k=3\) conjecture.

These results include the `k=2` theorem, the divisible-chain-tail case,
general additive bounds, the ordered splice-closed path-system
equivalence, and the `k=3` dichotomy lemma. Their individual statuses
and hypotheses are stated in the proof itself and summarized in
[`../../../docs/STATUS.md`](../../../docs/STATUS.md).

The complete Stage 2 Lean package is split by mathematical role:

- [`General.lean`](General.lean): B01--B08, including full graph lifts;
- [`SpliceEquivalence.lean`](SpliceEquivalence.lean): B09 route-language
  and actual-DAG splice machinery;
- [`SpliceDAG.lean`](SpliceDAG.lean): B09's honest transition DAG and exact
  `AbstractConjecture ↔ GraphConjecture`; B09a remains open;
- [`TheoremF.lean`](TheoremF.lean): B10/B10x/B11 and the exact B11a
  proposition;
- [`Structural.lean`](Structural.lean): B12--B13;
- [`CostCounterexample.lean`](CostCounterexample.lean): B14--B16;
- [`Location.lean`](Location.lean): B17.

[`Formalization.md`](Formalization.md) gives the declaration-level
correspondence. The older [`../K2/`](../K2/) package remains as a useful
partial rational specialization, but it is no longer the formalization
boundary for Theorem A.

The exact statements and proof/formalization boundary for the classical
and published inputs used here are recorded in
[`../ExternalInputs/`](../ExternalInputs/).

## Theorem F verification

```sh
cd proofs
lake env lean Msverify/EstablishedBounds/TheoremF.lean

cd ..
uv run python proofs/Msverify/EstablishedBounds/verification/theorem_f_exact.py
```

The Python gate is exact finite computational evidence, not the proof.
