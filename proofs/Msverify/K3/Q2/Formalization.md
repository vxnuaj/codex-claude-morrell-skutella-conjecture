# Q2 paper-to-Lean correspondence

| Review result | Markdown source | Lean declaration | Exact scope |
|---|---|---|---|
| Q2-01 exact \((\nu,\pi)\) reformulation | [`Proof.md` §3](Proof.md#3-q2-01-the-exact-nupi-reformulation) | `mid_path_cap_iff_cap_two_and_covers`; `carrierPath_to_residual`; `residual_to_carrierPath`; `carrierPath_exists_iff_residual_exists` | Full pointwise bounds, divergence, support, cap-two coverage, and inverse substitutions |
| Q2-02 relief calculus | [`Proof.md` §4](Proof.md#4-q2-02-the-fixed-path-relief-calculus) | `residualBoundsValid`; `residualLower_inCut_sum`; `residualUpper_outCut_sum`; `fixedCut_hoffman_iff_relief`; `hoffman_iff_all_finite_relief`; `residual_exists_iff_all_finite_relief`; `pc2_iff_exists_relief_path` | Exact fixed-path feasibility equivalence on every finite-cap cut, including bounds validity and \(+\infty\) exits |
| Q2-03 positive-baseline entry theorem | [`Proof.md` §5](Proof.md#5-q2-03-baseline-positive-cuts-have-a-lower-positive-entry) | `no_entry_bad_placement_table`; `bad_finiteCap_has_positive_lower_entry` | Both source placements and all eight terminal placements; no path-usability overclaim |
| Q2-04 finite-cap deficit comparison | [`Proof.md` §6](Proof.md#6-q2-04-the-finite-cap-per-cut-deficit-bound) | `lowerSupply_sum_eq_absorbed`; `finiteCap_deficit_bound_graph` | Full graph-level theorem using the already formalized CAP-M1 cut condition |
| Q2-04 arithmetic core | [`DeficitBounds.md` §3](DeficitBounds.md#3-q2-04-the-corrected-finite-cap-bound) | `finiteCap_deficit_bound` | Independent integer deduction from abstract CAP-M1 cut inequalities |
| Q2-04x unrestricted statement | [`DeficitBounds.md` §4.3](DeficitBounds.md#43-q2-04x-why-finite-cap-cannot-be-omitted) | `unrestricted_deficit_bound_counterexample`; `unrestricted_deficit_inequality_is_false` | Exact graph-flow counterexample and literal inequality failure |
| Q2-05 uniform deficit one | [`DeficitBounds.md` §4.2](DeficitBounds.md#42-q2-05-exact-deficit-two) | `ferry_regime_data`; `ferry_graph_is_acyclic`; `ferry_is_three_commodity_flow`; `ferry_arc_flow_bounds`; `ferry_nlo_exact`; `ferry_target_cut_arcs`; `ferry_deficit_two` | Full exact refutation |
| Q2-06 PC2 on `nu3-ferry` | [`DeficitBounds.md` §4.4](DeficitBounds.md#44-q2-06-an-explicit-pc2-certificate) | `ferry_pi_is_displayed_path`; `ferry_pc2_certificate`; `ferry_p1_is_displayed_path`; `ferry_p2_is_displayed_path`; `ferry_pc2_decomposition_certificate` | Full finite-instance certificate in both transformed and original carrier/decomposition forms |
| Q2-07 uniform deficit two | [`DeficitBounds.md` §5](DeficitBounds.md#5-q2-07-exact-finite-cap-deficit-three) | `deficit3_regime_data`; `deficit3_graph_is_acyclic`; `deficit3_is_three_commodity_flow`; `deficit3_arc_flow_bounds`; `deficit3_nlo_exact`; `deficit3_target_cut_arcs`; `deficit3_flow_counterexample` | Full exact DAG-flow refutation |
| Q2-08 absolute constant | [`DeficitBounds.md` §6](DeficitBounds.md#6-q2-08-the-exact-open-question) | none | Open; no axiom or placeholder |
| Q2-09a ENTRY-COUNT | [`EntryCount.md`](EntryCount.md) | `lower_sub_positiveIndicator`; `shiftedLower_mul_d1_le_aggregate`; `supply_gap_lt_one`; `baselineDeficit_le_positiveEntries` | Full all-graph theorem; all sixteen source/terminal placements |
| Q2-09a shifted residual feasibility | [`EntryCount.md` §5](EntryCount.md#5-entry-count-and-the-residual-flow) | `shiftedResidual_cut`; `shiftedResidual_boundsValid`; `shiftedResidual_exists` | Extended Gale--Hoffman produces a path-independent integral residual with lower \((L-1)^+\) and cap one on thin/mid arcs |
| Q2-09b fixed-carrier rounding | [`FixedCarrier.md`](FixedCarrier.md) | `labelLower`; `labelUpper`; `FractionallyLabelable`; `fractionallyLabelable_to_carrierPath`; `carrierPath_to_fractionallyLabelable`; `fractionallyLabelable_iff_exists_carrierPath` | Exact real integer-box fiber, floor/ceiling rounding, DAG unit-path extraction, support and mid-coverage rows, and converse for one fixed integral carrier |
| Q2-09 projection auxiliaries | [`FractionalProjection.md`](FractionalProjection.md) | `lowerCount_deficit_lt_rawLower`; `lowerCount_deficit_lt_rho1_blueExcess`; `lowerCount_deficit_lt_each_blue_component`; `lowerCount_deficit_blue_sum_gt_one`; `lowerCount_deficit_blue_components_pos`; `exists_path_using_both_of_value_lt_two_loads`; `K3FractionalFlow.lower_deficit_lt_rawLower`; `K3FractionalFlow.lower_deficit_lt_blueExcess`; `K3FractionalFlow.lower_deficit_blue_support`; `K3FractionalFlow.lower_deficient_arcs_comparable` | Exact pointwise `q=1` lower-window consequences plus pairwise directed comparability of distinct deficient arcs. The witnessing blue commodity/path may depend on the pair; no common path, fractional labelled feasibility, or integral projection is proved |
| Q2-09 joint selection | [`EntryCount.md` §6](EntryCount.md#6-exact-remaining-q2-09-obstruction) and [`FixedCarrier.md` §4](FixedCarrier.md#4-what-remains) | none | Open: choose an integral carrier whose fractional \(t_3\)-labeling fiber is nonempty |

All flow theorems use the shared `div` definition derived from the
displayed tail/head functions. All cut theorems use the shared
`inCut`/`outCut` definitions. Thus Lean checks the connection between
the flow values, graph incidence, and claimed cuts rather than trusting
parallel handwritten incidence equations.

Q2-01--Q2-04, Q2-09a, Q2-09b, the projection scalar lemma, and the finite Q2-04x, Q2-05, Q2-06,
and Q2-07 statements are complete Lean matches.
Q2-08 and the simultaneous multi-cut path theorem Q2-09 remain open.
In particular, neither path-independent residual feasibility nor
fixed-carrier fiber integrality supplies the missing jointly selected
carrier. The exact positive-support minimum-carrier tie obstruction
further shows that not every doubled-mid minimizer has a nonempty fiber;
the surviving existential and red-box-overlap selectors remain outside
the proved/Lean boundary. A second positive-support exact obstruction
refutes universal labelability of global full-red-box-distance
minimizers, but not the lexicographic selector among
minimum-doubled-mid carriers. A third refutes
nearest-normalized-aggregate selection even in its existential form.
