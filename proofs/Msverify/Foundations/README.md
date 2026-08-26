# Stage 1 foundations

This package closes the live Stage 1 foundation ledger.

- [`Proof.md`](Proof.md) is the complete formal Markdown statement and
  proof note for F01--F11.
- [`Formalization.md`](Formalization.md) maps every paper claim to its exact
  Lean declaration and records the F02 external-input boundary.
- `Definitions.lean` contains the fixed finite K3 model and all D0
  definitions.
- `FlowBasics.lean` contains F02's explicit interface, F03, F05, the
  reachability core of F06, and F11.
- `SuccessorClosed.lean` packages every clause of F06.
- `WindowAlgebra.lean` proves F08 and the strengthened F09 result.
- `PrefixCrossing.lean` constructs one injective topological total arc
  order and proves all four F10 inequalities at every order threshold,
  using F02 only through an explicit decomposition argument; it also
  retains an independent rank-block conservation proof.

F04 and F07 remain in [`../Shared/`](../Shared/) because they are
graph-independent reusable lemmas. F12--F14 are N/A—obsolete after the
dependency audit; all of their historical content remains in the K3 core
and audit archive.

F01 and F03--F11 are Lean-verified. F02 is externally certified and is
always an explicit theorem argument. This package does not prove K3, Q2,
joint selection, or the general conjecture.

## Build

```sh
cd proofs
lake build
```
