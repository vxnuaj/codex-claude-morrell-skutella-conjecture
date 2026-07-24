# Q2 deficit paper-to-Lean correspondence

| Review result | Markdown source | Lean declaration | Exact scope |
|---|---|---|---|
| Q2-04 finite-cap deficit comparison | [`DeficitBounds.md` §3](DeficitBounds.md#3-q2-04-the-corrected-finite-cap-bound) | `finiteCap_deficit_bound` | Full integer deduction from the finite-cap CAP-M1 cut inequalities; CAP-M1 itself remains paper-only |
| Q2-04x unrestricted statement | [`DeficitBounds.md` §4.3](DeficitBounds.md#43-q2-04x-why-finite-cap-cannot-be-omitted) | `unrestricted_deficit_bound_counterexample`; `unrestricted_deficit_inequality_is_false` | Exact graph-flow counterexample and literal inequality failure |
| Q2-05 uniform deficit one | [`DeficitBounds.md` §4.2](DeficitBounds.md#42-q2-05-exact-deficit-two) | `ferry_regime_data`; `ferry_graph_is_acyclic`; `ferry_is_three_commodity_flow`; `ferry_arc_flow_bounds`; `ferry_nlo_exact`; `ferry_target_cut_arcs`; `ferry_deficit_two` | Full exact refutation |
| Q2-06 PC2 on `nu3-ferry` | [`DeficitBounds.md` §4.4](DeficitBounds.md#44-q2-06-an-explicit-pc2-certificate) | `ferry_pi_is_displayed_path`; `ferry_pc2_certificate`; `ferry_p1_is_displayed_path`; `ferry_p2_is_displayed_path`; `ferry_pc2_decomposition_certificate` | Full finite-instance certificate in both transformed and original carrier/decomposition forms |
| Q2-07 uniform deficit two | [`DeficitBounds.md` §5](DeficitBounds.md#5-q2-07-exact-finite-cap-deficit-three) | `deficit3_regime_data`; `deficit3_graph_is_acyclic`; `deficit3_is_three_commodity_flow`; `deficit3_arc_flow_bounds`; `deficit3_nlo_exact`; `deficit3_target_cut_arcs`; `deficit3_flow_counterexample` | Full exact DAG-flow refutation |
| Q2-08 absolute constant | [`DeficitBounds.md` §6](DeficitBounds.md#6-q2-08-the-exact-open-question) | none | Open; no axiom or placeholder |

All flow theorems use the shared `div` definition derived from the
displayed tail/head functions. All cut theorems use the shared
`inCut`/`outCut` definitions. Thus Lean checks the connection between
the flow values, graph incidence, and claimed cuts rather than trusting
parallel handwritten incidence equations.

The finite Q2-04x, Q2-05, Q2-06, and Q2-07 statements are complete
Lean matches. Q2-04 does not receive full-Lean status because its
all-instance CAP-M1 dependency is not formalized. Q2-08 and general
Q2/PC2 remain open.
