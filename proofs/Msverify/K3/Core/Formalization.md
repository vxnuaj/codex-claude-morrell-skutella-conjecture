# K3 core paper/Lean correspondence

This table records exact Stage 3 coverage. Every listed Lean file is imported
by [`../../../Msverify.lean`](../../../Msverify.lean), compiles without `sorry`,
and uses no project-defined axioms. A compiled implication does not establish
its open premise: in particular, `T3NoGapAt` is a definition and neither
native no-gap nor joint selection is proved.

| Ledger item | Paper statement | Exact Lean declarations | File | Status |
|---|---|---|---|---|
| K01 | L1, lower-system feasibility for \(m\ge2\) | `lowerSystem_undiscounted_feasible_m_ge_two`, `lowerSystem_discounted_feasible_m_ge_two` | `CarrierFeasibility.lean` | full |
| K02 | L1′, absorbed feasibility and \(t_3\)-unit extraction for \(m=1\) | `absorbedLowerSystem_feasible_m_eq_one`, `exists_absorbedCarrierWitness` | `CarrierFeasibility.lean` | full |
| K03 | compatible single-cap Hoffman witness and weak/strict master inequality | `exists_singleCapWitness_of_infeasible`, `masterSingleCapInequality`, `masterSingleCap_of_infeasible` | `SingleCap.lean` | full, corrected |
| K04 | thin-cap feasibility for \(m\ge2\) | `thinCap_feasible_m_ge_two` | `SingleCap.lean` | full |
| K05 | refutation of the \(m=1\) extra unit cap on a designated mid arc | `capped_arc_is_mid_not_thin`, `hoffman_violation`, `mid_unit_cap_infeasible` | `Counterexamples.lean` | full exact counterexample |
| K06 | discounted split-cap witness exclusion for \(m\ge2\) | `K3FractionalFlow.discountedLoad_lt_discountedUpper`, `splitCap_witness_source_not_mem_m_ge_two` | `SingleCap.lean` | full, corrected scope |
| K06a | conditional arithmetic split lemma | `splitCap_residualHeight_lt_e1` | `SingleCap.lean` | full |
| K07 | unique-exit bridge identity and outside-terminal mass | `uniqueExit_aggregate_eq`, `outsideDemand_le_uniqueExit`, `outsideTerminalPath_uses_uniqueExit` | `BridgeSafety.lean` | full |
| K07a | upper safety under explicit no-excursion | `NoExitExcursion`, `uniqueExit_upperSafe_of_noExcursion` | `BridgeSafety.lean` | full, conditional |
| K08 | exact damage characterization | `upper_damage_iff_threshold`, `damageThresholds_iff_upperSafe` | `DamageAndLowerSide.lean` | full |
| K09 | repaired lower-side theorem | `lowerSide_base_estimate`, `lowerSide_theorem` | `DamageAndLowerSide.lean` | full |
| K10 | raw sufficiency | `raw_sufficiency` | `DamageAndLowerSide.lean` | full |
| K11 | carrier/window consistency | `upperWindow_consistency` | `DamageAndLowerSide.lean` | full |
| K12 | labelled two-path selection with protected arcs | `exists_cappedSelectedPairFlow`, `twoPathSelection` | `TwoPathSelection.lean` | full |
| K13 | UN(1)–UN(3), including decomposition and forced-unit clauses | `UnitsOfNFullCertificate`, `unitsOfN_full` | `UnitsOfNFull.lean` | full |
| K14 | exact native T3 LP and canonical fractional witness | `T3FractionalSolution`, `exists_fractionalT3Solution` | `T3Reduction.lean` | full |
| K15 | native no-gap \(\Rightarrow\) final-good \(k=3\) routing | `T3IntegerSolution`, `T3NoGapAt`, `finalGood_of_T3NoGap` | `T3Reduction.lean` | full implication; premise open |
| K18 | graph-level subtraction theorem and four thresholds | `subtraction_of_undiscountedLower`, `subtraction_of_discountedLower`, `subtraction_one_slot_d3`, `subtraction_two_slots_d2`, `subtraction_two_slots_triple_m_ge_two`, `subtraction_three_slots_triple` | `SubtractionAndTightSafety.lean` | full |
| K19 | tight-entry safety in both carrier regimes | `tightEntry_damageThresholds_m_ge_two`, `tightEntry_damageThresholds_m_eq_one` | `SubtractionAndTightSafety.lean` | full, regime-separated |
| K20 | FINAL-CAP in the ordinary \(m\ge2\) and absorbed \(m=1\) systems | `thinUpper`, `finalCap_cut_m_ge_two`, `finalCap_cut_m_eq_one`, `ThinCappedCarrier`, `finalCap_m_ge_two`, `finalCap_m_eq_one` | `FinalCap.lean` | full graph-level Hoffman proof; all source and terminal placements |
| K21 | thin co-location control for the labelled selected paths | `ThinPairControl`, `thinCoLocation_m_ge_two`, `ThinTripleControl`, `thinCoLocation_m_eq_one`, `ThinPairControl.no_share`, `ThinTripleControl.no_pair_share` | `ThinCoLocation.lean` | full, including \(m=1\) third-unit extraction |
| K22 | acyclicity shield in the exact all-terminals-outside scope | `DirectedPath.flow_zero_on_inCut_of_uniqueExit`, `flow_zero_on_inCut_of_uniqueExit_decomposition`, `K3AcyclicityShieldCertificate`, `K3FractionalFlow.acyclicityShield` | `AcyclicityShield.lean` | full |
| K23 | terminal-inside generalization | `CoreCounterexamples.K23.graph_is_acyclic`, `witness_cuts`, `path_exits_and_reenters`, `path_divergence`, `terminal_inside_generalization_is_false` | `AcyclicityShield.lean` | full exact counterexample |
| K24 | distinct thin-exit counting for all stated terminal placements | `K3FractionalFlow.outsideDemand_le_outCut_sum`, `outsideDemand_lt_thinExitCapacity`, `distinctThinExits_all_three_outside`, `distinctThinExits_two_outside`, `distinctThinExits_first_or_second_outside` | `DistinctThinExits.lean` | full; open-regime strictness explicit |
| K25 | chain lemma core for arcs of multiplicity two in three paths | `ArcPrecedes`, `arcPrecedes_first_of_mem_tail`, `arcPrecedes_comparable_of_chain`, `DirectedPath.arcPrecedes_comparable`, `loadTwo_arcs_share_path`, `loadTwo_arcs_comparable`, `loadTwo_arcs_form_strictTotalOrder` | `ChainLemma.lean` | full; does not assert open K26 chain-riding |
| K27 | Z-forcing for a single thin crossing with \(s\in S\) | `K3FractionalFlow.singleThinExit_all_terminals_inside`, `K3FractionalFlow.singleThinExit_inLower_eq_zero`, `zForcing_singleCrossing_sourceInside`, `zForcing_singleCrossing_sourceInside_lt_one` | `ZForcing.lean` | full; source-inside scope only, K28 remains open |
| K29 | narrow unblockability mass lemma for \(x^3\)-carrying exits | `positiveThirdExits`, `K3FractionalFlow.d3_le_third_outCut_sum`, `unblockabilityMass_two_positiveThirdExits` | `UnblockabilityMass.lean` | full; no occupied/usable-exit conclusion |
| K36 | V1Q2 simultaneous thin/mid caps for \(m\ge2,q\ge2\) | `K3FractionalFlow.Mid`, `simultaneousCap_boundsValid`, `v1q2_cut`, `SimultaneousCappedCarrier`, `v1q2` | `SimultaneousCaps.lean` | full graph-level Hoffman proof |
| K37 | CAP-M1 absorbed simultaneous thin/mid caps | `capM1_cut`, `capM1` | `SimultaneousCaps.lean` | full graph-level Hoffman proof |
| K38 | NEG-V1, refuting the \(q=1,m\ge2\) simultaneous thin/mid cap system | `CoreCounterexamples.K38.graph_is_acyclic`, `commodityZ_divergence`, `regime_data`, `witness_cut_arcs`, `entering_lower_sum`, `hoffman_violation`, `negV1_infeasible` | `CapCounterexamples.lean` | full exact counterexample; seven mid exits versus eight forced entering units |
| K39 | refutation of S2X for \(m=1,q\ge2\) | `CoreCounterexamples.K39.graph_is_acyclic`, `commodityZ_divergence`, `regime_data`, `witness_cut_arcs`, `entering_lower_sum`, `hoffman_violation`, `s2x_infeasible`, `s2x_m1_q_ge_two_claim_is_false` | `CapCounterexamples.lean` | full exact counterexample; absorbed cut comparison \(-1+6>4\) |
| K40 | three preliminary PC1 witness classes | `pc1Upper`, `PC1CutWitness`, `PC1CutWitness.upper_sum`, `K3FractionalFlow.zfree_entry_cost`, `PC1CutWitness.source_not_mem`, `PC1CutWitness.not_unreachableRegion_subset`, `PC1CutWitness.not_subset_unreachableRegion`, `pc1_preliminary_witness_classes` | `PC1Preliminary.lean` | full; exact finite Hoffman witness, all four \(t_1,t_2\) placements in the \(W\subseteq U_3\) case; residual crossing class deliberately excluded |
| K41 | historical inference “exit and re-entry force a directed cycle” | `CoreCounterexamples.K41.ExitAndReentry`, `HistoricalCycleInference`, `exact_exit_and_reentry`, `historical_cycle_inference_is_false` | `HistoricalCounterexamples.lean` | full exact counterexample; ranked three-vertex DAG; does not decide K44 |
| K42 | historical all-three-demand \(\pi\)-escape count in the operative placement | `CoreCounterexamples.K42.graph_is_acyclic`, `commodityZ_divergence`, `regime_data`, `operative_placement`, `witness_cuts`, `exits_are_thin`, `only_third_demand_crosses`, `HistoricalPiEscapeCount`, `historical_pi_escape_count_is_false` | `HistoricalCounterexamples.lean` | full exact counterexample; \(m=2\), two thin exits versus the claimed lower bound seven; does not decide K43 |
| K43 | simultaneous \(\pi\)-thin avoidance for \(m\ge2\) | `PiThinAvoidanceData`, `K43PiThinAvoidance` | `OpenFaces.lean` | exact statement only; open; no theorem or axiom |
| K44 | safety of ordinary thin-capped forced-full arcs for \(m\ge2\) | `OrdinaryForcedFullAt`, `K44ForcedFullSafety` | `OpenFaces.lean` | exact statement only; open; carrier-class nonemptiness explicit |
| K45 | closure of all non-triple native rows under the discretionary triple row | `T3WithoutTriple`, `T3TripleSafeSelection`, `K45DiscretionaryTripleClosure` | `OpenFaces.lean` | exact statement only; open; permits joint reselection |
| K46 | historical excursion/backward-mass assertion | — | `OpenFaces.md` §5 | obsolete/unformulated; formula preserved, but no proposition exists to encode |

`SafetyAlgebra.lean` and `UnitsOfN.lean` are retained historical scalar
modules. Their former partial-coverage notes are superseded by the
graph-level files above.

The Stage 3 items outside the selected live closure are tracked
individually in
[`../../../../audits/all-results/REVIEW-ALL.md`](../../../../audits/all-results/REVIEW-ALL.md).
The live subset is in [`../../../../REVIEW.md`](../../../../REVIEW.md).
No result in this directory proves \(k=3\), Q1, Q2, native no-gap, or the
joint-selection theorem.
