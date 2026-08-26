# Established-bounds paper-to-Lean correspondence

This table records exact formal scope. All closed Stage 2 project results
are now fully formalized. Published MS4 remains an explicit proposition
argument, B15a remains an action-closed external theorem, and the open
statements B09a/B11a are defined but not proved.

| Paper result | Markdown source | Lean declaration | Exact scope |
|---|---|---|---|
| B01 floor-chain properties | [`Proof.md` §The rounding construction](Proof.md#the-rounding-construction) | `bottomUpRounded`; `floorChain_properties`; `bottomUpRounded_properties` | General finite \(k\), real floors, positivity, monotonicity, all-pairs divisibility, and residual bounds |
| B02 residual riding | [`Proof.md` Lemma 2](Proof.md#the-rounding-construction) | `residualRiding_bound`; `residualRiding_of_ms4`; `graphResidualRiding` | Full finite-sum algebra and full graph-level path-decomposition lift; E03 is explicit |
| B03 Theorem A | [`Proof.md` §Main results](Proof.md#main-results) | `conjectureOne_k2` | Actual finite ranked DAG, commodity decompositions, routing conclusion, explicit E03 premise |
| B04 Theorem B | [`Proof.md` §Main results](Proof.md#main-results) | `roundOnlyHead_properties`; `conjectureOne_of_chainTail` | General finite chain-tail theorem |
| B05 Lemma R | [`Proof.md` §Main results](Proof.md#main-results) | `openRegime_not_dvd` | Exact contrapositive for three commodities |
| B06 Theorem C | [`Proof.md` §Main results](Proof.md#main-results) | `bottomUp_error_eq`; `generalResidualBound`; `generalAdditiveBound` | Exact residual formula and general \(d_{\max}+\sum_{i\ge3}d_{(i)}\) graph theorem |
| B07 Corollary D | [`Proof.md` §Main results](Proof.md#main-results) | `k3WithinDmin`; `k3WithinFloorRemainder`; `k3StrictlyWithinDmin` | Weak \(d_{\max}+d_{\min}\), exact real floor remainder, and literal strict \(<d_{\max}+d_{\min}\) forms |
| B08 Corollary D′ | [`Proof.md` §Main results](Proof.md#main-results) | `k3ParameterizedBound`; `k3ForEveryQ`; `neighboringFloorRemaindersSharp`; `k3WithinSharpFloor`; `neighboringFloorRemainders`; `k3WithinDminThird` | Every \(q\ge1\), the sharper \(d_{\min}/(\lfloor d_2/d_3\rfloor+2)\) graph theorem, and the final \(d_{\min}/3\) graph theorem |
| B09 Theorem E | [`Proof.md` §Theorem E](Proof.md#theorem-e-a-graph-free-characterization-splice-closure) | `OrderedPathSystem`; `generated_iff_mem`; `graph_iff_orderedSystemRounding`; `TransitionDAG.isRankedDAG`; `TransitionDAG.actualGeneratedEquiv`; `abstractConjecture_iff_graphConjecture` | Both constructive directions through an honest finite ranked transition DAG, including actual DAG path splicing, exhaustive classification of its paths, and coordinate-preserving discrepancy transfer |
| B09a Abstract Conjecture | [`Proof.md` §Theorem E](Proof.md#theorem-e-a-graph-free-characterization-splice-closure) | `AbstractConjecture` | Exact open proposition only; no proof constant |
| Theorem F′ leaf invariants | [`TheoremF.md` §1](TheoremF.md#1-setting-and-exact-leaf-invariants) | `LeafArcData`; `PeelRoundLeaf`; `h_ge_e2_of_onP1`; `h_le_e1_sub_e2_of_offP1`; `sigma_lower`; `sigma_upper` | Full leaf model over any linear ordered field |
| Complete all-arcs Theorem F′ | [`TheoremF.md` §3](TheoremF.md#3-corrected-theorem) | `PeelRoundLeaf.correctedTheoremF` | Full conjunction over every arc of an arbitrary leaf |
| Correct window bound | [`TheoremF.md` §2](TheoremF.md#2-correct-window-arithmetic) | `windows_sum_le_rho2`; `windows_sum_lt_e3` | Full |
| Upper necessity, all four cases | [`TheoremF.md` §4](TheoremF.md#4-proof-of-the-upper-necessity-statement) | `upper_damage_necessity` | Full |
| Lower necessity, all four cases | [`TheoremF.md` §5](TheoremF.md#5-proof-of-the-lower-necessity-statement) | `lower_damage_necessity` | Full; includes the stronger \(a\notin P_1\cup P_2\) conclusion |
| Level-1 width and directions | [`TheoremF.md` §6](TheoremF.md#6-proof-of-the-local-interval-statements) | `levelOne_width`; `down_safe_iff`; `up_safe_iff`; `levelOne_local_choice`; `forced_down`; `forced_up` | Full |
| Abstract level-2 adjacent-grid arithmetic | [`TheoremF.md` §6](TheoremF.md#6-proof-of-the-local-interval-statements) | `levelTwo_width`; `levelTwo_adjacent_choice` | Full; explicitly does not assert fixed-peel or global compatibility |
| B11 level-1 conditional reduction | [`TheoremF.md` §8](TheoremF.md#8-b11-the-exact-conditional-constrained-rounding-corollary) | `good_of_levelOne_safe`; `levelOne_constrained_rounding_reduction` | Full conditional implication |
| B11 mixed two-stage conditional reduction | [`TheoremF.md` §8](TheoremF.md#8-b11-the-exact-conditional-constrained-rounding-corollary) | `CoupledSafe`; `good_of_coupled_safe`; `coupled_constrained_rounding_reduction` | Full conditional implication |
| B11a universal coupled feasibility | [`TheoremF.md` §8](TheoremF.md#8-b11-the-exact-conditional-constrained-rounding-corollary) | `UniversalCoupledFeasibility`; `good_leaf_of_universalCoupledFeasibility` | The open premise is named exactly; only its implication to a good leaf is proved |
| Refutation of old \(w+\ell\) bound | [`TheoremF.md` §7.1](TheoremF.md#71-the-old-window-sum-bound-is-false) | `old_window_sum_bound_is_false` | Exact rational counterexample |
| Refutation of “nearest” gloss | [`TheoremF.md` §7.2](TheoremF.md#72-nearest-grid-point-is-false) | `nearest_grid_gloss_is_false` | Exact rational counterexample |
| Refutation of old joint-gap bound | [`TheoremF.md` §7.3](TheoremF.md#73-the-old-joint-gap-bound-is-false) | `old_joint_gap_bound_is_false` | Exact rational counterexample |
| Fixed-peel boundary correction | [`TheoremF.md` §7.4](TheoremF.md#74-a-fixed-peel-can-remove-one-abstract-adjacent-option) | `boundaryLeaf`; `fixed_leaf_joint_window_claim_is_false`; `boundary_leaf_is_good` | Exact valid scalar leaf |
| B12 antichain bound | [`Proof.md` Appendix](Proof.md#appendix-structural-facts-about-heavily-loaded-arcs) | `atMostOne_of_pairwiseIncomparable`; `antichain_load_sum_le`; `heavy_pairwise_incomparable_card_bound`; `heavy_pairwise_incomparable_ratio_bound` | Exact pairwise-incomparability premise and strict cardinality/ratio conclusions for a general finite route decomposition |
| B13 overlap bound | [`Proof.md` Appendix](Proof.md#appendix-structural-facts-about-heavily-loaded-arcs) | `two_loads_le_total_of_no_overlap`; `overlap_of_load_sum_gt`; `heavy_half_pair_overlap`; `heavy_pair_overlap_of_total_le_two_mul` | General positive-weight overlap witness and both heavy-coordinate corollaries |
| B14 Goemans refutation | [`Proof.md` §Finite cost separation](Proof.md#finite-cost-separation-b14--b16) | `fractionalCommodity_is_flow`; `fractionalLoad_is_fractional`; `valid_fractional_cost_instance`; `path_complete`; `all_upper_good_cost_at_least_sixty`; `no_upper_good_graph_routing_at_fractional_cost` | Feasible fractional multiflow, nonnegative costs, exact \(d_{\max}\), exhaustive actual-path classification, and graph-quantified cost refutation |
| B15 Conjecture 2 refutation | [`Proof.md` §Finite cost separation](Proof.md#finite-cost-separation-b14--b16) | `TwoSidedConvexRepresentation`; `conjectureTwo_convex_hull_false`; `GraphTwoSidedConvexRepresentation`; `conjectureTwo_graph_convex_hull_false`; `no_two_sided_good_graph_routing_at_fractional_cost` | Literal convex-hull refutation over both the eight-choice encoding and the actual graph-routing type, plus the cost-form negation; B15a remains an independent external equivalence |
| B16 C1 on cost instance | [`Proof.md` §Finite cost separation](Proof.md#finite-cost-separation-b14--b16) | `displayed_routing_loads`; `conjectureOne_holds_on_instance`; `exactly_four_two_sided_good` | Exact loads and exhaustive count |
| B17 counterexample location | [`Proof.md` §Necessary location](Proof.md#necessary-counterexample-location-b17) | `no_k1_counterexample`; `no_k2_counterexample`; `counterexample_not_chainTail`; `counterexample_not_graphClass`; `general_counterexample_location`; `k3_counterexample_location` | General \(k\ge2\) chain-tail/graph-class exclusions, separate \(k=1,2\) exclusions, and exact \(k=3\) threshold pair; E07/E08 explicit |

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
feasibility premise is open. It is represented by the exact named
proposition `UniversalCoupledFeasibility`, not by an axiom, placeholder,
or `True` marker.

`General.lean` builds normalized path weights from the full F02
decomposition witness and invokes `PublishedMS4ForDAG` only as an explicit
argument. Thus the Lean theorems verify the complete graph-level reductions
without pretending to reproduce the published MS4 proof.

`SpliceEquivalence.lean` converts actual ranked-DAG paths to a finite
ordered path system, rebuilds the splice as a genuine `DirectedPath`, and
proves that the abstract start/transition/end language admits no extra
terminal-labelled paths. `SpliceDAG.lean` realizes that language as an
honest finite ranked DAG, classifies every actual source--terminal path,
and proves the single exact equivalence
`AbstractConjecture ↔ GraphConjecture`. Coordinate-preserving route
equivalences transfer both fractional mixtures and integral loads. The
graph proposition is the path-mixture form of Conjecture 1; F02 is the
externally certified equivalence between that form and the usual
commodity-flow formulation.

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
