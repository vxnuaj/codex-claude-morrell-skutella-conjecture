# Deliverable D — Dependency graph (audited, recomputed from scratch)

Machine-readable form: `docs/deps.json` (same nodes/edges). Rules enforced
(Part V): no result depends on a later result, a conjectural statement, a
computational observation, or an obsolete version. Computational evidence
appears ONLY as annotation, never as a dependency. Every node lists
"downstream affected if false" (transitive users).

## External theorem boundary

### External axioms (accepted at the outset)

This historical heading is retained for the zero-loss record. E01 and E02
are no longer merely accepted axioms: the project now contains
self-contained Lean proofs. E03/MS4 remains an explicit published input,
never a custom Lean axiom.

| node | statement | status |
|---|---|---|
| GH | Gale–Hoffman integral feasibility (Theorem H) | self-contained project proof; exact full Lean verification, including \(+\infty\) uppers |
| MFMC | integral max-flow–min-cut | self-contained project proof; exact full Lean verification |
| MS4 | Morell–Skutella Theorem 4 (divisible chains) | published external theorem; statement source-verified; Lean statement interface only |

The canonical exact statements, proofs/interfaces, citations, and
non-implications are in
[`proofs/Msverify/ExternalInputs/`](../proofs/Msverify/ExternalInputs/).
No node is installed as a custom Lean axiom. E07 and E08 enter B17 only
through explicit graph-class routing premises; E04--E06 and E09--E12 are
contextual boundary results with no proof edge. MS4 is used only by the
`proofs/Msverify/EstablishedBounds/Proof.md` layer (T-A--T-D′ and the
MS4-tree invariants used by T-F′); the K3 core (§§1--10 of
`proofs/Msverify/K3/Core/Proof.md`) does not use MS4.

## Node table (k=3 core; proofs/Msverify/K3/Core/Proof.md names)

| node | depends on | unproved deps | downstream affected if false |
|---|---|---|---|
| D0 / F01 (definitions and ranges) | — | —; exact full Lean | everything |
| Lemma R (regime reduction) | T-B | — | scope of every k=3 statement |
| F1 / F02 (arc-load/decomposition) | published finite-DAG decomposition | external input; exact Lean witness is explicit | U, AL, Z-REGION, L1′, TP, UN, ASH, W |
| FlowLin / F03 (scaling and sums) | D0 | —; exact full Lean | commodity-to-aggregate flow assembly |
| F2 / F04 (crossing identity) | — | —; exact full Lean | F3, L1, L1′, M, B, UN, FC, ASH, DC, ZS |
| F3 / F05 (path crossings) | F2 | —; exact full Lean | L1, M, ASH |
| U / F06 (unreachability) | F1, D0 | —; exact full Lean conditional on explicit F1 witnesses | L1, L1′, FC |
| FiniteEq / F07 (finite equality) | — | —; exact full Lean | UN |
| AL / F08 (window algebra) | F1, D0 | —; exact full Lean conditional on explicit F1 witnesses | L1, L1′, M, TC, SC, LS, CI, SUB, FC, AL8 |
| AL8 / F09 (ultrathin) | AL | —; exact full Lean | FC (pointwise cap consistency) |
| PRE / F10 (prefix crossings) | F1 | —; exact full Lean with F1 witnesses explicit; a separate noncanonical rank-block corollary uses F2 | OMRows, REL-PC1d, S2X, PC1d |
| Z-REGION / F11 | F1 | —; exact full Lean conditional on explicit F1 witness | REL-PC1d |
| BUF / F12 | — | N/A—obsolete | none |
| GAP / F13 | — | N/A—obsolete | none |
| OM-M / F14 | — | N/A—obsolete | none |
| L1 | GH, U, F1–F3, AL | — | M, FC(m≥2), construction |
| L1′ | GH, U, F1–F3, AL | — | FC(m=1), construction |
| M (†) | GH, L1, U, F2, F3, AL | — | TC, SC |
| TC (thin-cap m≥2) | M, AL | — | (narrative; superseded by FC for assembly) |
| SC (split-cap) | M, AL | — | split-step narrative |
| B (bridge mass) | F2, F3 | — | ZS; conditional safety notes |
| DA (damage characterization) | — | — | SUF, CI, RED, JS-statement |
| UN (units-of-n) | F1, F2 | — | LS, SUF, RED, SUB-T |
| LS (lower-side) | UN, AL | — | SUF, RED |
| SUF (sufficiency) | DA, LS | — | RED, JS-statement |
| CI (consistency) | AL | — | assembly map |
| TP (two-path selection) | MFMC, F1, F2 | — | assembly map, JS routes |
| W (fractional witness) | F1, AL | — | RED |
| RED (no-gap ⟹ k=3) | W, LS, UN, SUF, DA | — | the no-gap route |
| SUB | AL | — | SUB-T |
| SUB-T (tight-entry safety) | UN, SUB | — | assembly map |
| FC (FINAL-CAP) | GH, L1, L1′, U, F1, F2, AL, AL8 | — (fully Lean-verified in both regimes) | FC-C, assembly map |
| FC-C | FC, TP | — (fully Lean-verified, including absorbed unit extraction) | assembly map |
| ASH (acyclicity shield) | F1, F2, F3 | — (fully Lean-verified in the all-terminals-outside scope) | (safe uses only: all-terminals-outside) |
| ASH-generalized (terminal inside) | — | **FALSE** (exact three-vertex Lean certificate) | none |
| DC (distinct thin exits) | F2 | — (fully Lean-verified for every stated placement) | JS necessary conditions |
| CH (chain core) | DAG | — (fully Lean-verified) | (unused downstream) |
| CH-RIDE (chain-riding application) | CH plus labelled support/terminal compatibility | **OPEN** (G14) | none |
| ZS (Z single-crossing, s∈S) | B, F2, AL | — (fully Lean-verified) | (unused downstream) |
| ZS-OUT (same claim, s∉S) | — | **OPEN** (G5) | none |
| X3M (positive third-flow exits) | F2 | — (fully Lean-verified) | (unused downstream; no selection consequence) |
| V1Q2 | GH, L1, F1, F2, AL | — (fully graph-level Lean-verified) | ordinary \(m\ge2,q\ge2\) carrier |
| CAPM1 | GH, L1′, F1, F2, AL | — (fully graph-level Lean-verified) | Q1, Q2 finite-cap comparison, conditional \(m=q=1\) assembly |
| NEG-V1 | definitions, F2 | **FALSE** (self-contained exact Lean certificate) | none; the \(q=1,m\ge2\) simultaneous-cap extension is retired |
| S2X-\(q\ge2\) | definitions, F2 | **FALSE** (self-contained exact Lean certificate) | none; distinct from the \(q=1\) Q1 theorem |
| PC1-PRELIM | F1, F2, AL, Z-REGION | — (fully Lean-verified) | REL-PC1d; excludes exactly the three non-residual witness classes |
| FORCED-FULL-OLD | K23 certificate | **FALSE** (ranked exit/re-entry Lean counterexample) | none; desired F4 conclusion remains open |
| PI-ESCAPE-COUNT-OLD | definitions and exact commodity balances | **FALSE** (two-thin-exit Lean counterexample in the operative placement) | none; desired F2π conclusion remains open |
| PER-CUT-TRIPLE / K30 | K24 and placement-specific eliminations | **OPEN** (universal exit-multiset and usable-exit implications missing) | none |
| BLOCKING-CUT / K31 | — | **OBSOLETE / UNFORMULATED** | none; historical shape preserved, no proposition or live edge |
| F2π / K43 | K20, K21, K24 | **OPEN** (exact simultaneous statement in `OpenFaces`) | one possible face of global JS; no edge from historical F3 |
| F4 / K44 | K12, K13, K19, K20 | **OPEN** (exact ordinary thin-capped forced-full statement in `OpenFaces`) | one possible face of global JS |
| F5 / K45 | K14, K15 | **OPEN** (exact joint-reselection closure statement in `OpenFaces`) | one possible face of global JS |
| F3x / K46 | — | **OBSOLETE / UNFORMULATED** | none; historical formula preserved, no mathematical proposition or live edge |
| **JS (joint selection)** | — | **OPEN** | Conjecture 1 at k=3 via this program |

The genuine open propositions associated with this global JS program are
F2π/K43, F4/K44, and F5/K45. F3x/K46 was only a proposed proof mechanism
for F2π; because its quantities and quantifiers were never defined, it is
retired rather than retained as a theorem. None of K43--K45 is proved,
and none is a dependency of any proved node above. They are also not
logical prerequisites of JS itself: they belong to one proposed proof
architecture, so no `JS → K43/K44/K45` strategy edge is encoded as theorem
dependence.

The full Stage 1 proof and formalization boundary is
[`proofs/Msverify/Foundations/`](../proofs/Msverify/Foundations/).
Recomputation removed every live edge from F12--F14. Their source text
remains preserved as history, but they are not latent Lean obligations.

## Stage 4 historical-program isolation

The H01--H29 audit is packaged at
[`proofs/Msverify/K3/Historical/`](../proofs/Msverify/K3/Historical/).
These nodes record mathematical truth about abandoned approaches; they
are not a route silently reinserted into the live proof.

| nodes | status | dependency disposition |
|---|---|---|
| H01--H03, H10--H12, H15 | exact full Lean verification | H02 uses H01; otherwise no Stage 4 theorem edge |
| H19 | exact full Lean verification of the conditional implication; route obsolete | H18 refutes the universal premise, so H19 has no live downstream edge |
| H04, H06, H07, H16, H18, H21, H28 | false; standalone exact Markdown/Lean refutations | no downstream theorem edge; H28 concerns only the standalone pattern rows |
| H05, H08, H09, H13, H14, H17, H20, H22--H27, H29 | obsolete, unproved, unformulated, or invalid as itemized in `RetiredRoutes.md` | no mathematical dependency edge |

The only nontrivial Stage 4 edge in `deps.json` is `H02 → H01`.
In particular, there is no edge from any H-node to Q1, Q2, JS, K43--K45,
or the conjecture. Reusing the H18/H21 certificate for two refutations is
certificate provenance, not theorem dependence.

## Session-5 / round-8 OM supplement

`docs/deps.json` now includes the later ordered-model program.  The live
chain is:

```text
proved ordered rows
  ├─ T0 ─ corrected T1
  └─ single-window family ─ P4, repaired S4
T0 + ordered rows ─ explicit master span ─ boundary implication
                                      └─ multi-thread split law
P4 + S4 + boundary + multi-thread + windows
  ─ OPEN all-length Coverage Theorem
  ─ PARTIALLY PROVED s∉S branch
  ─ PARTIALLY PROVED Lemma OM
Lemma OM + OPEN PC2 covering induction + CAP-M1
  ─ OPEN joint selection at m=1,q=1
```

Round-8 invalidations are explicit false nodes, with no surviving
dependency:

- old T1 iff without C3;
- S4 via the all-$d_2$ T2′ assignment;
- old split-cost iff.

The repaired P4/S4/master/boundary/multi-thread nodes are
`proved-pending-review`; the Coverage node remains `open`.  No proved
pre-session-5 theorem depends on any of these nodes.

## Session-6 Q1 supersession

The preceding round-8 endpoint is historical.  The live chain is now:

```text
ordered rows + enhanced run frames + grouped conservation
  ─ placement-complete S2X Coverage (proved-pending-review)
  ├─ s∉S S2X branch (proved-pending-review)
  └─ s∈S S2X branch (proved-pending-review)

separate REL-PC1d + designated z=0 exit + terminal thread
  ─ PC1d Coverage (proved-pending-review)

S2X branches + REL-PC1d + PC1d Coverage
  ─ Lemma OM / Q1 (proved-pending-review)

Lemma OM + OPEN PC2 covering induction + CAP-M1
  ─ OPEN joint selection at m=1,q=1
```

The full proofs are `proofs/Msverify/K3/Q1/S2X.md` and `proofs/Msverify/K3/Q1/PC1D.md`; the audit is
`proofs/Msverify/K3/Q1/reviews/InternalAudit.md`.  `docs/deps.json` carries the updated machine-readable
statuses.  Q2 remains an open dependency, so no downstream joint-selection
node is promoted.

## 2026-07-24 Q2 deficit supplement

The deficit auxiliaries are now separated so no false finite bound or
unsupported unboundedness claim can enter a live dependency:

| node | status | depends on | downstream use |
|---|---|---|---|
| CAPM1 | proved on paper | GH, U, F1, F2, AL, AL8 | finite-cap comparison; conditional \(m=q=1\) assembly |
| PC2FiniteDeficitBound | proved on paper; arithmetic core Lean-verified | CAPM1, definitions | structural context only |
| PC2UnrestrictedDeficitBound | false, Lean-checked | definitions | none |
| PC2Deficit1 | false, Lean-checked | definitions | none |
| PC2Ferry | finite fact, Lean-checked | definitions | mandatory regression only |
| PC2Deficit2 | false, Lean-checked | definitions | none |
| PC2AbsoluteBound | open | definitions | none; not a prerequisite for PC2 |
| PC2Cover | open | PC2Relief | conditional \(m=q=1\) assembly |

The false nodes have no downstream theorem edges. PC2Cover does not
depend on any proposed constant bound. Its live target is a simultaneous
path-covering statement that couples each cut's deficit to usable
entries. Exact statements and certificates are in
`proofs/Msverify/K3/Q2/DeficitBounds.md`.

## THEOREM.md layer

The canonical migrated location of this layer is
[`proofs/Msverify/EstablishedBounds/`](../proofs/Msverify/EstablishedBounds/).

| node | status | depends on | downstream |
|---|---|---|---|
| T-L1 / B01 (chain props) | exact full Lean | — | T-L2, T-A–T-D′, D0 |
| T-L2 / B02 (residual riding) | exact full Lean, MS4 explicit | MS4, T-L1 | T-A, T-B, T-C, T-D′ |
| T-A / B03 (`k=2`) | exact full graph-level Lean | T-L2 | B17 |
| T-B / B04 (chain tail) | exact full graph-level Lean | T-L2 | Lemma R, B17 |
| Lemma R / B05 | exact full Lean | T-B | scope of the open `k=3` program |
| T-C / B06 (residual/additive bounds) | exact full graph-level Lean | T-L2, T-L1 | T-D |
| T-D / B07 (floor remainder and strict \(d_{\min}\)) | exact full graph-level Lean | T-C | — |
| T-D′ / B08 (\(d_{\min}/3\)) | exact full graph-level Lean | T-L2, T-L1 | B17 |
| T-E / B09 (splice equivalence) | exact full Lean through honest transition DAG | F1 for flow/mixture equivalence | AC equivalence only |
| AC / B09a | OPEN | T-E | equivalent reformulation of Conjecture 1 |
| T-F′ / B10 (corrected per-arc dichotomy) | exact full Lean | leaf identities and scalar invariants | T-F′-CR |
| T-F-old / B10x | FALSE; exact Lean refutations | — | none |
| T-F′-CR / B11 (conditional reduction) | exact full Lean | T-F′ | good leaf, conditional on T-F-CF |
| T-F-CF / B11a (universal coupled feasibility) | OPEN | T-F′ | would activate T-F′-CR for every flow |
| T-PE / B12, T-PF / B13 | exact full Lean | F1 | structural context |
| Cost-Goemans / B14 | FALSE; exact feasible-instance Lean refutation | finite instance | Cost-C2 |
| Cost-separation / B15a | external theorem; action-closed | finite convex separation | comparison only; not needed by B15 proof |
| Cost-C2 / B15 | FALSE; literal convex-hull Lean refutation | Cost-Goemans | — |
| Cost-C1 / B16 | exact finite-instance Lean theorem | finite instance | — |
| Counterexample-location / B17 | exact full Lean composition | T-A, T-B, T-D′, E07, E08 | search restrictions |

All closed project-owned Stage 2 nodes are Lean-verified or Lean-refuted.
MS4, E07, and E08 occur only as explicit theorem premises; B15a remains
external. AC/B09a and universal coupled feasibility/B11a are propositions
without proof constants.

## Invalidations performed by this audit (Part V: recomputed, not patched)

- Every pre-audit edge into "forced-full corollary" or "π-escape" was
  removed; both nodes are deleted from the proved graph (FALSE).
- LS's incoming edge from "(i)+(ii) as stated" replaced by UN(3).
- The bidirectional edge "k=3 ⟺ no-gap" replaced by the single edge
  RED: no-gap → k=3.
- TC's m=1 clause narrowed (G3); no downstream edge existed from the
  removed clause in the audited chain.
- Appendix-C EDF nodes (P1–P3, budgets, deadlines, light-mass) marked
  Obsolete: superseded by UN; no surviving edges.
