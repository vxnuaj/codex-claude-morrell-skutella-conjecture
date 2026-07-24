# K3 core paper/Lean correspondence

## `SafetyAlgebra.lean`

This module verifies scalar versions of the window definitions and
algebraic lemmas AL.2–AL.7a, the ultrathin equivalence AL8(a), the
subtraction theorem and its stated scalar consequences, the FINAL-CAP
ceiling bound, and the final scalar arithmetic contradictions for the
two `m≥2` FINAL-CAP cases.

It does not verify the graph-level cut assembly, carrier construction,
Hoffman feasibility, path selection, or complete FINAL-CAP theorem.

## `UnitsOfN.lean`

`Msverify.units_of_n_tight` verifies the tight-set equality portion
UN(1), abstracting the cut right-hand side as the negative summed
supply. UN(2) and UN(3), including path decomposition and pigeonhole
arguments, remain paper-only.

## Shared dependencies

The crossing identity and its successor-closed corollary are in
[`../../Shared/DirectedCuts.lean`](../../Shared/DirectedCuts.lean).
The equality-from-sum engine is in
[`../../Shared/FiniteSumEquality.lean`](../../Shared/FiniteSumEquality.lean).

There are no custom axioms and no `sorry`. This is a partial
formalization; it is not a Lean proof of K3 or Q1.

The complete pre-migration table is preserved at
[`../../../../archive/formalization/LEAN-CORRESPONDENCE.md`](../../../../archive/formalization/LEAN-CORRESPONDENCE.md).
