# Proof index

This directory is both the human proof library and the single Lake
project. Every package keeps its complete Markdown proof beside any
Lean formalization and exact Python verification associated with that
proof.

| Package | Paper status | Lean status |
|---|---|---|
| [`Msverify/ExternalInputs/`](Msverify/ExternalInputs/) | Stage 0 exact statements; E01/E02 proved in-project; E03–E12 source-audited external theorems | E01/E02 fully Lean-verified; no published theorem is assumed as a Lean axiom |
| [`Msverify/Foundations/`](Msverify/Foundations/) | Stage 1 F01–F11 complete; F12–F14 retired N/A after dependency audit | F01 and F03–F11 fully Lean-verified; F02 remains an explicit published theorem argument |
| [`Msverify/K2/`](Msverify/K2/) | `k=2` proved on paper | older rational specialization only; the full graph theorem is in `EstablishedBounds/General.lean` |
| [`Msverify/EstablishedBounds/`](Msverify/EstablishedBounds/) | Stage 2 B01–B17 audited; B09a/B11a open and B15a external | every closed project-owned result fully Lean-verified or Lean-refuted; MS4 and graph-class results remain explicit external premises |
| [`Msverify/K3/Live/`](Msverify/K3/Live/) | exact selected route, four JS regime leaves, and final assembly boundary | generic binary/four-regime logic only; JS, Q2, and \(k=3\) remain unformalized and open |
| [`Msverify/K3/Core/`](Msverify/K3/Core/) | Stage 3 K01--K46 audited sequentially; false and obsolete routes separated from nine exact open items | all 34 items classified proven or false through K42 are fully Lean-verified or Lean-refuted; obsolete items are N/A; K43--K45 are definition-only open statements |
| [`Msverify/K3/Historical/`](Msverify/K3/Historical/) | archived Stage 4 H01--H29 audit; not a live dependency | every applicable true/false item is zero-`sorry` Lean-verified or Lean-refuted; finite certificates also have independent exact-rational replay; obsolete items are N/A |
| [`Msverify/K3/Q1/`](Msverify/K3/Q1/) | proved on paper, internally audited, pending external specialist review | exact graph-level S2X-q1, PC1(d), and Lemma OM Lean-verified |
| [`Msverify/K3/Q2/`](Msverify/K3/Q2/) | Q2-01--Q2-04, Q2-09a, fixed-carrier Q2-09b, and lower-deficit/order auxiliaries certified; Q2-09 open | Q2-01--Q2-04, Q2-09a, Q2-09b, and pairwise deficient-arc comparability graph-level Lean-verified; exact Q2-04x/Q2-05/Q2-06/Q2-07 certificates |
| [`Msverify/Shared/`](Msverify/Shared/) | shared definitions and lemmas | selected lemmas Lean-verified |

The only global status authority is
[`../docs/STATUS.md`](../docs/STATUS.md). The complete historical
paper-to-Lean correspondence is preserved at
[`../archive/formalization/LEAN-CORRESPONDENCE.md`](../archive/formalization/LEAN-CORRESPONDENCE.md).
The live theorem checklist is [`../REVIEW.md`](../REVIEW.md); the former
repository-wide checklist is preserved under
[`../audits/all-results/`](../audits/all-results/).

## Build

```sh
cd proofs
lake build
```

The open-obligation registry is kept with active research rather than
inside a proved package:

```sh
cd proofs
lake env lean ../research/K3/Q2/OpenObligations.lean
```
