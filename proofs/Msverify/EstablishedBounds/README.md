# Established theorem compendium

[`Proof.md`](Proof.md) contains the complete statements and paper
proofs of Theorems A, B, C, D/D′, and E. Its historical Theorem F
section has been superseded after a fresh audit found false arithmetic
in parts (3)--(4).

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

The detailed K2 formalization package is
[`../K2/`](../K2/). Among the remaining results in this compendium,
Theorems B--E are not claimed to be Lean-verified.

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
