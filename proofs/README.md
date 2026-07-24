# Proof index

This directory is both the human proof library and the single Lake
project. Every package keeps its complete Markdown proof beside any
Lean formalization and exact Python verification associated with that
proof.

| Package | Paper status | Lean status |
|---|---|---|
| [`Msverify/ExternalInputs/`](Msverify/ExternalInputs/) | Stage 0 exact statements; E01/E02 proved in-project; E03–E12 source-audited external theorems | honest interfaces and necessity lemmas; no published theorem is assumed as a Lean axiom |
| [`Msverify/K2/`](Msverify/K2/) | `k=2` proved on paper | project reduction partially Lean-verified; published MS4 is an explicit hypothesis |
| [`Msverify/EstablishedBounds/`](Msverify/EstablishedBounds/) | Theorems A–E proved on paper; corrected Theorem F′ proved | Theorem F′ fully Lean-verified; A–E generally not |
| [`Msverify/K3/Core/`](Msverify/K3/Core/) | audited core lemmas; open obligations explicitly separated | selected foundational/scalar lemmas only |
| [`Msverify/K3/Q1/`](Msverify/K3/Q1/) | proved on paper, internally audited, pending external specialist review | not Lean-verified |
| [`Msverify/K3/Q2/`](Msverify/K3/Q2/) | Q2 open; finite-cap deficit audit complete | exact Q2-04x/Q2-05/Q2-06/Q2-07 certificates; Q2-04 arithmetic only |
| [`Msverify/Shared/`](Msverify/Shared/) | shared definitions and lemmas | selected lemmas Lean-verified |

The only global status authority is
[`../docs/STATUS.md`](../docs/STATUS.md). The complete historical
paper-to-Lean correspondence is preserved at
[`../archive/formalization/LEAN-CORRESPONDENCE.md`](../archive/formalization/LEAN-CORRESPONDENCE.md).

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
