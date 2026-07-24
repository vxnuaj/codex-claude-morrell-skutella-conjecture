# Deliverable D — Dependency graph (audited, recomputed from scratch)

Machine-readable form: `docs/deps.json` (same nodes/edges). Rules enforced
(Part V): no result depends on a later result, a conjectural statement, a
computational observation, or an obsolete version. Computational evidence
appears ONLY as annotation, never as a dependency. Every node lists
"downstream affected if false" (transitive users).

## External theorem boundary

| node | statement | status |
|---|---|---|
| GH | Gale–Hoffman integral feasibility (Theorem H) | self-contained project paper proof; exact Lean interface and necessity only |
| MFMC | integral max-flow–min-cut | self-contained project paper proof; exact Lean interface and necessity/reduction only |
| MS4 | Morell–Skutella Theorem 4 (divisible chains) | published external theorem; statement source-verified; Lean statement interface only |

The canonical exact statements, proofs/interfaces, citations, and
non-implications are in
[`proofs/Msverify/ExternalInputs/`](../proofs/Msverify/ExternalInputs/).
No node is installed as a custom Lean axiom. E04--E12 are contextual
boundary results with no dependency edge into the project's proofs. MS4
is used only by the `proofs/Msverify/EstablishedBounds/Proof.md` layer
(T-A--T-D′ and the MS4-tree invariants used by T-F′); the K3 core
(§§1--10 of `proofs/Msverify/K3/Core/Proof.md`) does not use MS4.

## Node table (k=3 core; proofs/Msverify/K3/Core/Proof.md names)

| node | depends on | unproved deps | downstream affected if false |
|---|---|---|---|
| D0 (definitions) | — | — | everything |
| Lemma R (regime reduction) | T-B | — | scope of every k=3 statement |
| F1 (arc-load/decomposition) | DAG | — | U, L1′, TP, UN, ASH, W |
| F2 (crossing identity) | — | — | L1, L1′, M, B, UN, FC, ASH, DC, ZS |
| F3 (path crossings) | F2 | — | L1, M, ASH |
| U (unreachability) | F1 | — | L1, L1′, FC |
| AL (window algebra) | F1 | — | L1, L1′, M, TC, SC, LS, CI, SUB, FC, AL8 |
| AL8 (ultrathin) | AL | — | FC (pointwise cap consistency) |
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
| FC (FINAL-CAP) | GH, L1, L1′, U, F1, F2, AL, AL8 | — (audit proof pending external review, m≥2 part) | FC-C, assembly map |
| FC-C | FC | — | assembly map |
| ASH (acyclicity shield) | F1, F2, F3 | — | (safe uses only: all-terminals-outside) |
| DC (distinct thin exits) | F2 | — | JS necessary conditions |
| CH (chain core) | DAG | — | (unused downstream) |
| ZS (Z single-crossing, s∈S) | B, F2, AL | — | (unused downstream) |
| **JS (joint selection)** | — | **OPEN** | Conjecture 1 at k=3 via this program |

Open faces of JS: F2π (π-thin avoidance), F4 (forced-full), F5 (T4),
F3x (excursion bound). None has a proof; none is a dependency of any
node above (verified: the audited chain never cites them).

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

## proofs/Msverify/EstablishedBounds/Proof.md layer

| node | depends on | downstream |
|---|---|---|
| T-L1 (chain props) | — | T-L2, T-A–T-D′, D0 |
| T-L2 (residual riding) | MS4, T-L1 | T-A, T-B, T-C, T-D′ |
| T-A (k=2) | T-L2 | — |
| T-B (chain tail) | T-L2 | Lemma R (k=3 scope) |
| T-C, T-D′ | T-L2, T-L1 | — |
| T-E (splice equivalence) | F1 | — |
| T-F′ (corrected per-arc dichotomy) | T-L2 identities, MS4-tree scalar invariants | T-F′-CR |
| T-F-old (original printed statement) | — | FALSE; no live downstream use |
| T-F′-CR (conditional reduction) | T-F′ | good leaf, conditional on T-F-CF |
| T-F-CF (universal coupled feasibility) | T-F′ | OPEN; would activate T-F′-CR for every flow |
| T-PE, T-PF | F1 | — |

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
