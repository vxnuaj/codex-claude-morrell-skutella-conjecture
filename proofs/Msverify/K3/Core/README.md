# Audited K3 core

[`Proof.md`](Proof.md) is the full proof-status-clean K3 manuscript. It
contains precise definitions, audited lemmas, complete paper proofs,
historical proof-development sections explicitly superseded in place,
and open obligations with their exact status.

Lean verifies selected shared/scalar components only:

- [`SafetyAlgebra.lean`](SafetyAlgebra.lean)
- [`UnitsOfN.lean`](UnitsOfN.lean)

The exact scope is [`Formalization.md`](Formalization.md). The full K3
manuscript, Q1, Q2, and the conjecture are not Lean-verified.
