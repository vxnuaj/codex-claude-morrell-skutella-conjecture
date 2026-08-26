# Stage 1 paper-to-Lean correspondence

The formal paper source is [`Proof.md`](Proof.md). This table records the
exact Lean scope of every Stage 1 entry. “Exact” means that the hypotheses
and conclusion used by downstream mathematics are represented; it does not
mean that the published F02 theorem has been reproved inside Lean.

| Ledger item | Lean declarations | Exact scope |
|---|---|---|
| F01 graph, path, flow, and routing model | `IsRankedDAG`, `DirectedPath`, `RealSTFlow`, `K3Instance`, `K3FractionalFlow`, `Routing`, `FinalGood` | Finite directed multigraph with parallel-arc identity, explicit topological rank, actual finite arc-list paths, fixed three-commodity decomposition, aggregate load, and final per-arc absolute bound |
| F01 floor chain | `K3Instance.m`, `e1`, `e2`, `e3`, `c`, `q`, `rho1`, `rho2`; `one_le_m`, `one_le_q`, `e2_pos`, `e2_le_d2`, `e3_le_e2`, `rho1_nonneg`, `rho1_lt_c`, `rho2_nonneg`, `rho2_lt_e3` | Full real-demand floor construction and every range fact used in Stage 1 |
| F01 windows and supplies | `normalized`, `roundedAggregate`, `upperWindow`, `lowerWindow`, `discountedLoad`, `discountedLower`, `undiscountedLower`, `undiscountedUpper`, `lowerSupply`, `absorbedSupply`, `Thin`; `discountedLower_le_undiscountedLower` | Full D0 definitions, including dependence on the fixed commodity decomposition and fixed third path |
| F02 path decomposition | `PathDecomposition`; `PathDecomposition.flow_nonneg`; `PathDecomposition.flow_le_value` | Exact finite weighted simple-path reconstruction interface and its arc-load consequence. The certified existence theorem is used for the F01 scope \(s\ne t_i\) and is passed explicitly to downstream theorems |
| F03 scaling and sums | `RealSTFlow.scale`; `realSTFlow_sum`; `K3FractionalFlow.isFractional` | Full nonnegative scaling and arbitrary finite-index sum statements |
| F04 crossing identity | `crossing_identity`; `inCut_sum_of_successor_closed` | Full finite identity over an arbitrary additive commutative group |
| F05 path crossings | `DirectedPath.crossing_count`; `inCount_of_successorClosed`; `inCount_le_uniqueExit_of_source_mem`; `inCount_le_uniqueExit_of_source_not_mem` | Exact endpoint-corrected identity and all three consequences used later |
| F06 reachability core | `SuccessorClosed.head_mem`; `SuccessorClosed.reachable_mem`; `not_reachable_of_successorClosed`; `DirectedPath.arc_endpoints_mem_of_successorClosed`; `flow_zero_on_inCut_of_decomposition` | Full graph and decomposed-flow support clauses |
| F06 complete Lemma U | `K3InCutZero`; `K3SuccessorClosedCertificate`; `terminal_mem_of_positive_decomposition`; `k3_supply_sums_zero`; `K3FractionalFlow.successor_closed_certificate` | All three terminal placements, all fixed commodity and derived-load zeros on entering arcs, the fixed \(P_3\) indicator, both lower counts, and both supply sums |
| F07 finite equality | `eq_of_pointwise_le_of_sum_le` | Exact finite-family statement over every ordered cancellative additive commutative monoid |
| F08 scalar AL.1--AL.7 | `lower_nonneg`, `upper_nonneg`, `lower_le`, `upper_le`, `total_sub_rounded`, `total_sub_rounded_bounds`, `rho2_le_upper_add`, `rounded_add_lower_le`, `lowerCount_nonneg`, `lowerCount_support_bounds`, `rho1p1_le_total`, `upper_pos_of_total_lt_rho2` | Every scalar inequality, including the ordinary and sharpened support bounds |
| F08 graph-level assembly | `K3WindowCertificate`; `k3_window_certificate` | One certificate quantified over every graph arc; F02 decompositions are explicit arguments and supply all normalized load bounds |
| F09 ultrathin | `upperCount_eq_zero_iff`; `ultrathin_forward`; `ultrathin_reverse`; `thin_lowerCount_eq_zero`; fields `upper_zero_equiv` and `thin_lower_zero` of `K3WindowCertificate` | Full two-way \(n^0_{\rm hi}=0\iff x'<w\iff x<\rho_2\), plus the stronger all-\(m\) thin conclusion \(n^0_{\rm lo}=0\) |
| F10 PRE | `topologicalArcPosition`, `topologicalArcPosition_injective`, `topologicalArcPosition_isTopological`; `ordered_arc_list_crossing`; `DirectedPath.ordered_crossing_inequalities`; `ordered_prefix_crossing_inequalities`; `K3FractionalFlow.prefix_crossing` | One injective topological total arc position works for every commodity, cut, and threshold; all four weak/strict inequalities and both source placements are exact. F02 witnesses are explicit. `prefix_crossing_inequalities` and `K3FractionalFlow.rank_prefix_crossing` separately verify the rank-block corollary |
| F11 Z-REGION | `unreachableRegion`; `unreachableRegion_successorClosed`; `DirectedPath.head_canReach_terminal_of_mem`; `flow_zero_of_head_unreachable` | Full successor-closed and decomposed-flow support statements |
| F12--F14 | no Lean declarations required | N/A—obsolete and absent from the recomputed live dependency graph; retained in the historical paper/audit record |

## Representation boundary

`K3FractionalFlow` stores the exact commodity functions, nonnegativity, and
their divergence equations. It does not store a desired routing or any
claim of its existence. `PathDecomposition` is a proposition defining an
explicit witness—weights, nonnegativity, total weight, and exact arc
reconstruction. No global axiom asserts that witness.

`AllVerticesSourceReachable` names the optional preprocessing condition
from the historical D0 block. No Stage 1 theorem assumes it; unreachable
zero-flow vertices are allowed to remain.

The exact F10 theorem constructs a single injective total arc position by
placing an injective finite tie-break after the tail-vertex rank. The
position strictly increases along every directed path. Its pathwise proof
is summed through the explicit F02 witness. The direct conservation proof
for tail-rank blocks is retained under separate declaration names and is
not substituted for a total-order prefix that cuts through a rank tie.

F08/F09 are not merely invocations of independent scalar lemmas.
`k3_window_certificate` rewrites the graph loads into those scalar
quantities and proves the required domain bounds from the same fixed
decomposition supplied to the theorem.

## Validation

```sh
cd proofs
lake build
```

The package contains no computational substitute for these proofs. Python
validation elsewhere in the repository remains evidence for other layers,
not a dependency of Stage 1.
