# Established-bounds paper-to-Lean correspondence

This table records exact formal scope. Theorem F′ and its conditional
corollary are fully formalized; Theorems A--E remain paper-only except
for the separate partial \(k=2\) package.

| Paper result | Markdown source | Lean declaration | Exact scope |
|---|---|---|---|
| Theorem F′ leaf invariants | [`TheoremF.md` §1](TheoremF.md#1-setting-and-exact-leaf-invariants) | `LeafArcData`; `PeelRoundLeaf`; `h_ge_e2_of_onP1`; `h_le_e1_sub_e2_of_offP1`; `sigma_lower`; `sigma_upper` | Full leaf model over any linear ordered field |
| Complete all-arcs Theorem F′ | [`TheoremF.md` §3](TheoremF.md#3-corrected-theorem) | `PeelRoundLeaf.correctedTheoremF` | Full conjunction over every arc of an arbitrary leaf |
| Correct window bound | [`TheoremF.md` §2](TheoremF.md#2-correct-window-arithmetic) | `windows_sum_le_rho2`; `windows_sum_lt_e3` | Full |
| Upper necessity, all four cases | [`TheoremF.md` §4](TheoremF.md#4-proof-of-the-upper-necessity-statement) | `upper_damage_necessity` | Full |
| Lower necessity, all four cases | [`TheoremF.md` §5](TheoremF.md#5-proof-of-the-lower-necessity-statement) | `lower_damage_necessity` | Full; includes the stronger \(a\notin P_1\cup P_2\) conclusion |
| Level-1 width and directions | [`TheoremF.md` §6](TheoremF.md#6-proof-of-the-local-interval-statements) | `levelOne_width`; `down_safe_iff`; `up_safe_iff`; `levelOne_local_choice`; `forced_down`; `forced_up` | Full |
| Abstract level-2 adjacent-grid arithmetic | [`TheoremF.md` §6](TheoremF.md#6-proof-of-the-local-interval-statements) | `levelTwo_width`; `levelTwo_adjacent_choice` | Full; explicitly does not assert fixed-peel or global compatibility |
| B11 level-1 conditional reduction | [`TheoremF.md` §8](TheoremF.md#8-b11-the-exact-conditional-constrained-rounding-corollary) | `good_of_levelOne_safe`; `levelOne_constrained_rounding_reduction` | Full conditional implication |
| B11 mixed two-stage conditional reduction | [`TheoremF.md` §8](TheoremF.md#8-b11-the-exact-conditional-constrained-rounding-corollary) | `CoupledSafe`; `good_of_coupled_safe`; `coupled_constrained_rounding_reduction` | Full conditional implication |
| Refutation of old \(w+\ell\) bound | [`TheoremF.md` §7.1](TheoremF.md#71-the-old-window-sum-bound-is-false) | `old_window_sum_bound_is_false` | Exact rational counterexample |
| Refutation of “nearest” gloss | [`TheoremF.md` §7.2](TheoremF.md#72-nearest-grid-point-is-false) | `nearest_grid_gloss_is_false` | Exact rational counterexample |
| Refutation of old joint-gap bound | [`TheoremF.md` §7.3](TheoremF.md#73-the-old-joint-gap-bound-is-false) | `old_joint_gap_bound_is_false` | Exact rational counterexample |
| Fixed-peel boundary correction | [`TheoremF.md` §7.4](TheoremF.md#74-a-fixed-peel-can-remove-one-abstract-adjacent-option) | `boundaryLeaf`; `fixed_leaf_joint_window_claim_is_false`; `boundary_leaf_is_good` | Exact valid scalar leaf |

## Representation boundary

Theorem F′ has pointwise conclusions quantified over every arc.
`LeafArcData` contains exactly the
per-arc scalar data and invariants supplied by a peel-and-round leaf:
chain integrality, normalized commodity loads, the two grid offsets,
the \(e_2\)-integral residual value, support membership, and the
full-arc forcing rule. Damage is then defined from the exact deviation
identity; no desired conclusion is a structure field.

`PeelRoundLeaf` packages those data over an arbitrary arc type, and
`correctedTheoremF` proves the complete all-arcs conjunction. No
graph-theoretic fact is used after these invariants are fixed.
Consequently the Lean theorem is polymorphic over the arc type and
proves the full leaf theorem, rather than a finite graph instance, a
single scalar invocation, or a rational-only specialization.

The Morell--Skutella construction producing peel-and-round leaves is
not re-proved here. B10 is conditional on being at such a leaf, as its
paper statement says. B11 is conditional on the existence of a leaf
satisfying its additional coupled inequalities. The universal
feasibility premise is open and is not represented by an axiom,
placeholder, or `True` marker.

The published MS4 theorem and the classical flow inputs are catalogued
with exact statement interfaces in
[`../ExternalInputs/Formalization.md`](../ExternalInputs/Formalization.md).
That package does not turn any external statement into a Lean axiom.

## Build and independent gate

```sh
cd proofs
lake build

cd ..
uv run python proofs/Msverify/EstablishedBounds/verification/theorem_f_exact.py
```

The Python enumeration is computational evidence only. It is retained
as an independent adversarial regression and positive-control gate.
