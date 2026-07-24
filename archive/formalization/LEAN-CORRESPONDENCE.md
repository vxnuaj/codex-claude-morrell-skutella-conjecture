# Deliverable F — Manuscript/Lean correspondence table

Project: `audit/msverify` (Lean 4 v4.32.1, Mathlib pinned per
`lake-manifest.json`). Build status: **compiles with zero errors, zero
`sorry`, zero custom axioms**. Axiom footprint of every verified theorem:
`[propext, Classical.choice, Quot.sound]` (standard Lean/Mathlib);
classical logic is used (the `classical` tactic supplies `DecidablePred`
instances in `DirectedCuts`); decidability assumptions: `DecidableEq V`
(explicit); external libraries: Mathlib only.

A manuscript result is labelled **Lean-verified** only under the Part XVI
five conditions. "Scalar body" means the per-arc pointwise content is
verified with the arcwise quantifier stripped; instantiating over arcs is
outside Lean scope and the manuscript label stays "partially
Lean-verified".

| Manuscript result | Manuscript status | Lean file | Lean theorem | Exact match? | Remaining discrepancy |
|---|---|---|---|---|---|
| D0.3 divergence | Defined | Basic.lean | `Msverify.div` | YES | — |
| D0.1 cuts $\delta^\pm$ | Defined | DirectedCuts.lean | `outCut`, `inCut` | YES | — |
| Lemma F2 (crossing identity) | Proved on paper | DirectedCuts.lean | `crossing_identity` | **YES — Lean-verified** | — |
| F2 successor-closed corollary | Proved on paper | DirectedCuts.lean | `inCut_sum_of_successor_closed` | **YES — Lean-verified** | — |
| Equality-from-sum (UN(1) engine) | Proved on paper | FiniteSumEquality.lean | `eq_of_pointwise_le_of_sum_le` | **YES — Lean-verified** | Lean version is slightly more general (any ordered cancel monoid; `≤` on sums) |
| Theorem UN(1) (tight-set equality) | Proved on paper | UnitsOfN.lean | `units_of_n_tight` | PARTIAL | Lean statement abstracts `R(S)` as `−∑b`; covers UN part (1) ONLY — UN(2),(3) (path decomposition, pigeonhole) are paper-only; Lean does NOT verify full Theorem UN |
| D0.6 windows $w,\ell,x',x$ | Defined | SafetyAlgebra.lean | `wWin, lWin, xP, xTot` | YES (scalar) | chain values passed as parameters; chain construction (D0.5 floors) not encoded |
| AL.2 | Verified algebraically | SafetyAlgebra.lean | `lWin_le`, `wWin_le` | YES (scalar body) | arcwise quantifier stripped |
| AL.3 | Verified algebraically | SafetyAlgebra.lean | `x_sub_xP` | YES (scalar body) | — |
| AL.4 | Verified algebraically | SafetyAlgebra.lean | `rho2_le_w_add` | YES (scalar body) | Lean needs no sign hypotheses (stronger) |
| AL.5 / AL.6 sharpening | Verified algebraically | SafetyAlgebra.lean | `xP_add_l_le`, `xP_add_l_add_le` | YES (scalar body) | — |
| AL.6 ceiling bound (FC key) | Verified algebraically | SafetyAlgebra.lean | `ceil_lt_key` | YES (scalar body) | Lean version drops the support hypothesis (holds unconditionally — stronger) |
| AL.7a | Verified algebraically | SafetyAlgebra.lean | `rho1p1_le_x` | YES (scalar body) | — |
| AL8(a) ultrathin, both directions | Verified algebraically | SafetyAlgebra.lean | `ultrathin_fwd`, `ultrathin_rev` | YES (scalar body) | AL8(b),(c) not formalized |
| Theorem SUB (+ consequences 1–4) | Proved on paper | SafetyAlgebra.lean | `sub_core`, `sub_d3`, `sub_d2`, `sub_d2d3_m2`, `sub_d2d3_k3` | YES (scalar body) | Layer-6 note: the audited SUB is the SIMPLIFIED statement (one-line via AL.5); the pre-audit cancellation-style statement is superseded, not formalized |
| FC closing arithmetic ($m\ge2$ cases) | part of Theorem FC | SafetyAlgebra.lean | `fc_arith_sin`, `fc_arith_sout` | YES (scalar body) | verifies only the final arithmetic contradiction of each case; the cut/mass assembly of Theorem FC is paper-only |

**NOT Lean-verified (paper proofs only; deliberate Part XIV scope):**
Lemma R; F1; F3; U; Theorem H (cited axiom); L1; L1′; M($\dagger$); TC;
SC; B; DA; LS; SUF; CI; TP; UN(2),(3); W; RED; SUB-T; Theorem FC
(graph-level assembly); FC-C; ASH; DC; CH; ZS; all THEOREM.md items.
Reasons: flow-feasibility (Gale–Hoffman), max-flow–min-cut, and path
decomposition infrastructure are excluded from the initial scope; the
open obligations (JS, F2–F5, G3, G5, G6) are registered without axioms
in `OpenObligations.lean`.

**Lean-failure log (audit results surfaced by formalization):** none of
the formalized statements required weakening; two formalizations came out
STRONGER than the manuscript (AL.4, ceiling bound), and the manuscript
was updated to note this rather than silently strengthened.

**Reproduce:** `cd solution/audit/msverify && lake build`
(first build downloads the Mathlib cache). Axiom check:
`#print axioms` on the listed theorems yields exactly
`[propext, Classical.choice, Quot.sound]`.

## Addendum (session 4): the k=2 theorem

| Manuscript result | Manuscript status | Lean file | Lean theorem | Exact match? | Remaining discrepancy |
|---|---|---|---|---|---|
| Lemma 1 (k=2 chain facts) | Proved on paper | K2.lean | `K2.chain_facts` | YES (k=2 case) | general-k chain not formalized (not needed for Theorem A) |
| Lemma 2 (residual riding) | Proved on paper | K2.lean | `K2.residual_riding_arc` | YES (per-arc body, k=2) | arcwise quantifier stripped; `p∈[0,1]` taken as hypothesis (paper: from DAG arc-load bound F1); general-k sum not formalized |
| Theorem A (k=2) | Proved on paper | K2.lean | `K2.k2_arc` | PARTIAL — the REDUCTION is fully verified; **Theorem MS4 enters as an explicit hypothesis** (per-arc form), not as an axiom | MS4 itself, the commodity decomposition, and the flow-level x′ construction remain paper-level (`solution/k2/K2-PROOF.md`) |

Axiom footprint of all three: `[propext, Classical.choice, Quot.sound]`
(standard; verified via `#print axioms`). Zero `sorry`. The verified
content is exactly the project's contribution — the rounding reduction
— with the published external ingredient kept as a hypothesis, per the
no-silent-axioms policy (Part XV).
