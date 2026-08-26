# Live \(k=3\) proof review

Snapshot: 2026-07-25, branch `repo-reorganization`.

This is the canonical checklist for the selected target-rooted proof
program for Morell--Skutella Conjecture 1 at \(k=3\). It contains exactly
the statements in the chosen dependency closure, including open scoped
leaves. It is not an inventory of every result in the repository.

The previous comprehensive 179-result audit is preserved byte-for-byte at
[`audits/all-results/REVIEW-ALL.md`](audits/all-results/REVIEW-ALL.md).
Independent results, alternative strategies, refutations, and historical
programs remain available through
[`audits/all-results/README.md`](audits/all-results/README.md).

## Verdict

- Conjecture 1 for \(k=3\) is **open**.
- The divisible case \(d_3\mid d_2\) is closed by Theorem B.
- In the nondivisible regime, general joint selection (JS) is a proved
  sufficient condition, not a known equivalent formulation.
- The selected JS proof architecture has four exhaustive parameter
  regimes. Only \(m=q=1\) currently has a conditional assembly.
- Q1 in that branch is proved on paper, internally audited, and exactly
  graph-level Lean-verified; external specialist review remains pending.
  Q2 is open.
- The complete fixed-path Q2 foundation Q2-01--Q2-04 and the
  path-independent ENTRY-COUNT/residual theorem Q2-09a are rigorously
  proved and graph-level Lean-verified. Q2-09b is adversarially audited
  and graph-level Lean-verified: fractional \(t_3\)-labelability of a
  fixed integral carrier rounds to one actual path. Q2-09
  remains the joint carrier/labeling selection problem.
- The other three JS regimes are open and currently have no complete
  conditional assembly.
- Closing Q2 alone would prove only JS at \(m=q=1\), not general JS and
  not \(k=3\).

The exact architecture and its non-implications are in
[`proofs/Msverify/K3/Live/Proof.md`](proofs/Msverify/K3/Live/Proof.md).
The machine-readable graph is [`docs/deps.json`](docs/deps.json).

## Checklist language

- `S`: exact statement and scope fixed.
- `D`: direct dependencies and downstream use audited.
- `A`: adversarial review or genuine falsification attempt completed.
- `M`: complete rigorous Markdown proof or refutation.
- `L`: Lean proves the exact full mathematical statement.
- `C`: final repository certification for this statement.
- `X`: exact external published theorem accepted at the boundary.

`N/A` means the gate is deliberately outside the project boundary, not
unfinished work. A theorem is green only when every applicable internal
gate is closed. Computational evidence never closes `M`, `L`, or `C`.

## Selected dependency architecture

| ID | Exact role | Status | Direct dependencies | Checklist |
|---|---|---|---|---|
| **A01** | Divisible/nondivisible logical partition | Proved on paper; generic split Lean-verified | F01 | [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C |
| **A02** | A JS witness yields a final-good open-regime routing | Proved on paper from the certified core | K10 | [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C |
| **A03** | Four scoped JS regimes imply general open-regime JS | Proved on paper; generic case split Lean-verified | none | [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C |
| **Q2-11b** | JS restricted to \(m=1,\ q\ge2\) | **Open** | none: no complete route recorded | [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C |
| **Q2-11c** | JS restricted to \(m\ge2,\ q=1\) | **Open** | none: no complete route recorded | [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C |
| **Q2-11d** | JS restricted to \(m\ge2,\ q\ge2\) | **Open** | none: no complete route recorded | [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C |

**Formal note:** [`proofs/Msverify/K3/Live/Proof.md`](proofs/Msverify/K3/Live/Proof.md).

**Lean boundary:** [`proofs/Msverify/K3/Live/Formalization.md`](proofs/Msverify/K3/Live/Formalization.md).
A01 and A03 have exact generic logical Lean proofs, but their `L` gates
remain open until the graph-level statements are wrapped end-to-end.

## External inputs

| ID | Statement and live use | Status | Checklist |
|---|---|---|---|
| 🟢🔵 **E01** | Integral max-flow/min-cut, used by K12 | Project-proved, Lean-verified, externally certified | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C · [x] X |
| 🟢🔵 **E02** | Gale--Hoffman bounded integral transshipment, used by the carrier and Q2 reductions | Project-proved, Lean-verified, externally certified | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C · [x] X |
| 🔵 **E03** | Morell--Skutella Theorem 4, used only for the divisible chain-tail branch | Externally certified published input | [x] S · [x] D · [x] A · M: N/A · L: N/A · C: N/A · [x] X |

**Proof/formalization package:**
[`proofs/Msverify/ExternalInputs/`](proofs/Msverify/ExternalInputs/).
E03 remains an explicit theorem premise; it is not installed as a project
axiom.

## Foundational closure

| ID | Statement | Direct dependencies | Status and checklist |
|---|---|---|---|
| 🟢 **F01** | Finite DAG, flow, demand, window, and final-good definitions plus range facts | none | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🔵 **F02** | Finite-DAG path decomposition and arc-load bound | F01 | External theorem, internally reproved on paper · [x] S · [x] D · [x] A · [x] M · L/C: N/A · [x] X |
| 🟢 **F04** | Crossing identity | F01 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **F05** | Path crossing bounds | F01, F04 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **F06** | Successor-closed unreachability | F01, F02 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **F07** | Equality from pointwise domination and equality of sums | none | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **F08** | Scalar window algebra | F01, F02 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **F09** | Ultrathin identity and thin lower-count zero | F08 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **F10** | Prefix crossing inequalities | F02, F04 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **F11** | \(t_3\)-unreachable region | F01, F02 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |

**Proof/formalization package:**
[`proofs/Msverify/Foundations/`](proofs/Msverify/Foundations/).

F03 remains available as general flow infrastructure but is not a separate
theorem node in this closure. F12--F14 are preserved as superseded Q1
history.

## Divisible-demand branch

| ID | Statement | Direct dependencies | Status and checklist |
|---|---|---|---|
| 🟢 **B01** | Bottom-up floor-chain properties | none | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **B02** | Residual-riding bound | B01, E03 | Lean-verified with E03 explicit · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **B04** | Chain-tail theorem | B02, E03 | Lean-verified with E03 explicit · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **B05** | Reduction to \(d_3\nmid d_2\) | B04 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |

**Proof/formalization package:**
[`proofs/Msverify/EstablishedBounds/`](proofs/Msverify/EstablishedBounds/).
The other established bounds remain certified independent results but are
not premises of this selected proof.

## Certified \(k=3\) core used by the selected route

| ID | Statement | Direct dependencies | Status and checklist |
|---|---|---|---|
| 🟢 **K01** | Lower-system feasibility for \(m\ge2\) | E02, F02, F04--F06, F08 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **K02** | Absorbed lower-system feasibility for \(m=1\) | E02, F02, F04--F06, F08 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **K07** | Single-exit bridge mass | F04, F05 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **K08** | Exact upper-damage characterization | F01 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **K09** | Repaired lower-side theorem | F08, K13 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **K10** | Raw sufficiency theorem | K08, K09 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **K11** | Upper-window consistency identities | F08 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **K12** | Labelled two-path selection | E01, E02, F02, F04 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **K13** | Units-of-\(n\) theorem | F02, F04, F07 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **K18** | Subtraction theorem | F08 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **K19** | Tight-entry safety | K13, K18 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **K20** | FINAL-CAP, both carrier regimes | E02, K01, K02, F02, F04--F09 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **K21** | Thin co-location control | K20, K12 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **K37** | CAP-M1 absorbed thin/mid caps | F08, K02, K20 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **K40** | PC1 preliminary witness classes | F02, F04, F08, F11, K37 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |

**Proof/formalization package:**
[`proofs/Msverify/K3/Core/`](proofs/Msverify/K3/Core/).

Other K-items remain available as alternative-route results,
counterexamples, or history. They are not silently assumed here.

## 🟢 Q1 dependency branch

Every item below is proved on paper, internally adversarially audited,
exactly Lean-verified for arbitrary finite words/instances, and
repository-certified. External specialist review remains pending and is
not being represented as completed.

| ID | Exact role | Direct dependencies | Checklist |
|---|---|---|---|
| 🟢 **Q1-01** | S2X graph-to-ordered-model correspondence | F10 | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q1-02** | Full ordered model to grouped two-ledger relaxation | Q1-01 | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q1-15** | Enhanced run-score certificate | Q1-02 | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q1-16** | Local run bounds | Q1-15 | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q1-17** | Four-level potential transition | Q1-15, Q1-16 | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q1-14** | All-terminals-inside coverage theorem | Q1-15--Q1-17 | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q1-18** | Boundary frames and all terminal placements | Q1-15--Q1-17 | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q1-19** | Full S2X-OM theorem | Q1-01, Q1-02, Q1-14, Q1-18 | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q1-20** | Separate REL-PC1D correspondence | F10, F11, K37, K40 | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q1-21** | PC1D ordinary run score | Q1-20 | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q1-21a** | PC1D terminal group-3 thread | Q1-20 | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q1-22** | PC1D two-state invariant | Q1-21, Q1-21a | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q1-23** | PC1D terminal contradiction | Q1-21, Q1-21a, Q1-22 | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q1-23a** | PC1 composition theorem | K40, Q1-20, Q1-23 | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q1-24** | Lemma OM / complete Q1 statement | Q1-19, Q1-23a | [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |

**Proof package:** [`proofs/Msverify/K3/Q1/`](proofs/Msverify/K3/Q1/).

**Internal audit:**
[`proofs/Msverify/K3/Q1/reviews/InternalAudit.md`](proofs/Msverify/K3/Q1/reviews/InternalAudit.md).

**Lean boundary:**
[`proofs/Msverify/K3/Q1/Formalization.md`](proofs/Msverify/K3/Q1/Formalization.md).

Historical templates and refuted intermediate claims from the former
Stage 5 are preserved in the comprehensive audit; they are not additional
formalization obligations.

## Q2 and final assembly branch

| ID | Statement | Direct dependencies | Status and checklist |
|---|---|---|---|
| 🟢 **Q2-01** | Exact \((\nu,\pi)\) reformulation | F01 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q2-02** | Fixed-path relief calculus on every finite-cap cut | E02, F02, F08, Q2-01 | Lean-verified · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q2-03** | Every positive-baseline finite-cap cut has a lower-positive entry | F01, K07 | Lean-verified for both source placements and all eight terminal placements; no path-usability overclaim · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q2-04** | Finite-cap per-cut deficit bound | K37 | Full graph-level Lean verification through CAP-M1 · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q2-09a** | ENTRY-COUNT and path-independent shifted residual feasibility | E02, F02, F08, Q2-01 | All-graph Lean-verified, including all sixteen placements and extended Gale--Hoffman; does not choose \(P_3\) · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| 🟢 **Q2-09b** | Fixed-carrier fractional \(t_3\)-labelability rounds to one path | E02, F02, Q2-01 | Adversarially audited and graph-level Lean-verified in both directions; does not select the carrier · [x] S · [x] D · [x] A · [x] M · [x] L · [x] C |
| **Q2-09** | One path satisfying the relief inequality on every finite-cap cut / Q2 | Q2-01--Q2-04, Q2-09a, Q2-09b | **Open**: choose an integral carrier whose fractional \(t_3\)-labeling fiber is nonempty; fixed-fiber integrality alone does not supply it. The exact implications \(cL-x'<\rho_2p_2-\rho_1(1-p_1)\le\rho_1(p_1+p_2-1)\), blue mass greater than one, positive support in both blue commodities, and pairwise directed comparability of deficient arcs are paper-proved and Lean-verified; the witnessing commodity/path may vary by pair. Integral projection reduces exactly to excluding a sole load-two mid exit across one special cut family, but the combined cut function is not submodular. Exact controls refute frozen marginals, arbitrary residual completion, forced-arc cardinality, the claim that every minimum-doubled-mid carrier is labelable, universal labelability of global full-red-box-distance minimizers, and even existence of a labelable carrier nearest to \(p_1+p_2+p_3\). Relaxed CAP/Farkas controls also refute using only the base lower/class rows, the first three progressive local rows, or the older discounted support row. The weaker existential minimum and lexicographic red-box-overlap selectors remain unproved · [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C |
| **Q2-10** | Conditional theorem CAP-M1 + Q1 + Q2 \(\Rightarrow\) JS at \(m=q=1\) | Proof uses K11, K12, K19, K21; antecedents are K37, Q1-24, Q2-09 | Paper implication requires fresh end-to-end review · [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C |
| **Q2-11** | JS at \(m=q=1\) | Q2-10 plus discharged antecedents K37, Q1-24, Q2-09 | **Open** · [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C |
| **Q2-12** | General open-regime JS | A03, Q2-11, Q2-11b, Q2-11c, Q2-11d | **Open** · [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C |
| **Q2-14** | Conjecture 1 at \(k=3\) | A01, B05, A02, Q2-12 | **Open** · [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C |

**Certified foundation proof and Lean package:**
[`proofs/Msverify/K3/Q2/Proof.md`](proofs/Msverify/K3/Q2/Proof.md) and
[`proofs/Msverify/K3/Q2/Foundation.lean`](proofs/Msverify/K3/Q2/Foundation.lean).

**Certified Q2-09a auxiliary:**
[`proofs/Msverify/K3/Q2/EntryCount.md`](proofs/Msverify/K3/Q2/EntryCount.md)
and
[`proofs/Msverify/K3/Q2/EntryCount.lean`](proofs/Msverify/K3/Q2/EntryCount.lean).

**Certified Q2-09b fixed-carrier reduction:**
[`proofs/Msverify/K3/Q2/FixedCarrier.md`](proofs/Msverify/K3/Q2/FixedCarrier.md)
and
[`proofs/Msverify/K3/Q2/FixedCarrier.lean`](proofs/Msverify/K3/Q2/FixedCarrier.lean).

**Certified Q2-09 projection auxiliaries and exact open reductions:**
[`proofs/Msverify/K3/Q2/FractionalProjection.md`](proofs/Msverify/K3/Q2/FractionalProjection.md)
and
[`proofs/Msverify/K3/Q2/FractionalProjection.lean`](proofs/Msverify/K3/Q2/FractionalProjection.lean).

**Exact open target and research package:**
[`research/K3/Q2/HANDOFF.md`](research/K3/Q2/HANDOFF.md) and
[`research/K3/Q2/README.md`](research/K3/Q2/README.md).

**Q2 proof/certificate package:**
[`proofs/Msverify/K3/Q2/`](proofs/Msverify/K3/Q2/).

**Active research:** [`research/K3/Q2/`](research/K3/Q2/).

The deficit-one and deficit-two claims, the unrestricted deficit bound,
the finite `nu3-ferry` fact, and the optional absolute-deficit question are
preserved outside this live closure. Q2 does not depend on a constant
deficit bound.

## Exclusion and preservation boundary

Removal from this file means only “not a dependency of the selected live
proof.” Nothing was deleted.

- Complete former ledger and graph:
  [`audits/all-results/`](audits/all-results/).
- Independent certified theorems:
  [`proofs/Msverify/EstablishedBounds/`](proofs/Msverify/EstablishedBounds/).
- Alternative \(k=3\) strategies:
  [`proofs/Msverify/K3/Core/OpenFaces.md`](proofs/Msverify/K3/Core/OpenFaces.md).
- Exact refutations:
  [`proofs/Msverify/K3/Core/Counterexamples.md`](proofs/Msverify/K3/Core/Counterexamples.md)
  and [`proofs/Msverify/K3/Q2/DeficitBounds.md`](proofs/Msverify/K3/Q2/DeficitBounds.md).
- Historical H01--H29 package:
  [`proofs/Msverify/K3/Historical/`](proofs/Msverify/K3/Historical/).
- Superseded source documents:
  [`archive/`](archive/README.md).

If a currently excluded theorem is used by a future proof of one of the
three unassembled regime leaves, it must be reintroduced with an explicit
edge and its dependencies recomputed before use.
