# Stage 4 paper/Lean correspondence

All four Lean modules are imported by `Msverify.lean`, compile without
`sorry`, and introduce no axioms.

| ID | Paper location | Lean declarations | Coverage |
|---|---|---|---|
| H01 | `Proof.md` §H01 | `H01.quadratic_move_formula`, `quadratic_move_weight_formula`, `weakLocalMinimum_iff_minimumWeight` | Exact finite-arc formula and equilibrium equivalence |
| H02 | `Proof.md` §H02 | `H02.averaged_equilibrium_of_path_mixture`, `equilibrium_inequality`, `equilibrium_inequality_from_path_mixture` | Exact path-mixture averaging and finite commodity/arc summation, including the discarded overlap term |
| H03 | `Proof.md` §H03 | `H03.genericPotential_relatively_dense`, `strict_local_minimum_reduction_on_convex` | Exact finite affine-hyperplane avoidance, relative density in every convex feasible set containing the routing loads, and the full feasible-set reduction; density is not assumed in the final theorem |
| H04 | `Counterexamples.md` §H04 | arithmetic kernel `Counterexamples.H04.strict_local_minimum_claim_is_false`; graph certificate `GraphCertificates.H04.path1_lists`, `path2_lists`, `x_is_fractional_multiflow`, `full_graph_strict_local_minimum_refutation` | Exact rational DAG, valid fractional multiflow, exhaustive actual-path classification, strict local minimum, and final-box violation |
| H06 | `Counterexamples.md` §H06 | arithmetic kernel `Counterexamples.H06.l_c4_is_false`; graph certificate `GraphCertificates.H06.route_is_c4_good`, `route_is_not_final_good`, `full_graph_l_c4_refutation` | Exact five-vertex K3 instance, valid commodity flows, C4-good routing, and final-load violation |
| H07 | `Counterexamples.md` §H07 | arithmetic kernel `Counterexamples.H07.a1_lt_one_is_false`; graph certificate `GraphCertificates.H07.full_graph_a1_lt_one_refutation` | Exact two-member mixture lifted to a valid DAG, fractional flow, actual routings, and route-mixture barycenter |
| H10 | `Proof.md` §H10 | `H10.pinch_bound_p1` | Full finite-mixture inequality |
| H11 | `Proof.md` §H11 | `H11.pinch_bound_p2` | Full finite-mixture inequality and strict \(<1\) bound |
| H12 | `Proof.md` §H12 | `H12.mixture_marginal_identity`, `aggregate_not_commoditywise`, `path_marginal_is_unit_flow`, `full_mixture_marginal_identity` | Full actual-routing probability-mixture theorem: graph-level unit-flow marginals and exactly the weighted aggregate identity, plus the exact non-implication |
| H15 | `Proof.md` §H15 | `H15.stageA_down_upper_safe`, `stageA_up_lower_safe` | Both safety directions |
| H16 | `Counterexamples.md` §H16 | arithmetic kernel `Counterexamples.H16.sstar_is_false`; graph certificate `GraphCertificates.H16.full_graph_sstar_refutation` | Valid K3 flow, every actual \(P_3\), and the forced-carrier contradiction |
| H18 | `Counterexamples.md` §H18/H21 | arithmetic kernel `Counterexamples.H18H21.alpha_prime_a_is_false`; graph certificate `WindowCutCertificates.H18H21.alpha_prime_a_full_refutation` | Exact rational K3 flow, derived integer windows, and deficit-one/no-zero-upper-exit witness cut for every actual \(P_3\) |
| H19 | `Proof.md` §H19 | `H19.deficit_insert`, `raise_all_repairs_closes_deficits` | One-step invariant and conditional closure |
| H21 | `Counterexamples.md` §H18/H21 | arithmetic kernel `Counterexamples.H18H21.sl2r_and_sl2rpp_are_false`; graph certificate `WindowCutCertificates.H18H21.sl2r_and_sl2rpp_full_refutation` | Exact graph-level Hoffman contradiction for every actual \(P_3\), SL-2R, and every stronger SL-2R″ system |
| H28 | `Counterexamples.md` §H28 | `H28.half_is_feasible`, `integer_objective_le_one`, `pattern_determinant`, `pure_pattern_matrix_claim_is_false` | Exact LP/IP gap and determinant \(-2\) for the precise standalone pattern system |

H05, H08, H09, H13, H14, H17, H20, H22--H27, and H29 are retired
proof routes, not certified mathematical propositions.  Their Lean gate
is therefore N/A; their exact audit dispositions are in
[`RetiredRoutes.md`](RetiredRoutes.md).

The finite graph/path arithmetic is duplicated in
[`verification/stage4_exact.py`](verification/stage4_exact.py), which
uses no Lean definitions and no optimization solver.

Module roles:

- `Proofs.lean` contains the valid algebraic and topological lemmas.
- `Counterexamples.lean` contains compact exact arithmetic kernels.
- `GraphCertificates.lean` lifts H04, H06, H07, and H16 to complete DAG,
  fractional-flow, actual-path, mixture, and routing statements.
- `WindowCutCertificates.lean` derives the H18/H21 windows and cut
  contradiction from a complete rational K3 flow.
