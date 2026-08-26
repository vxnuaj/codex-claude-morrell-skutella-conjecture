# Q1 formalization map

Date: 2026-07-25

Status: **full graph-level Lean verification complete; internal
certification complete; external specialist review pending**.

The public theorem is
`Msverify.K3.Q1.lemmaOM` in [`LemmaOM.lean`](LemmaOM.lean). It proves the
exact conjunction of S2X-q1 and PC1(d), including actual integral
carriers obtained from extended Gale–Hoffman. It is imported by the
project aggregate [`../../../Msverify.lean`](../../../Msverify.lean).

## Ledger map

| ID | Exact Lean content | Principal file |
|---|---|---|
| Q1-01 | Ordered cut, literal S2X selection/retention, lossless compression, exact raw cut identity | [`S2XGraph.lean`](S2XGraph.lean), [`Retention.lean`](Retention.lean), [`RunCompression.lean`](RunCompression.lean), [`S2XCorrespondence.lean`](S2XCorrespondence.lean) |
| Q1-02 | Grouped entry rows, mass-step semantics, prefix/internal/global/suffix frame transfer | [`GraphAlgebra.lean`](GraphAlgebra.lean), [`GraphFrames.lean`](GraphFrames.lean), [`FrameSemantics.lean`](FrameSemantics.lean), [`BlockFrameSemantics.lean`](BlockFrameSemantics.lean) |
| Q1-15 | Enhanced ordinary run score and exact mass domination | [`RunAlgebra.lean`](RunAlgebra.lean), [`CertificateAlgebra.lean`](CertificateAlgebra.lean) |
| Q1-16 | Local run target/anchor/ferry bounds | [`RunAlgebra.lean`](RunAlgebra.lean) |
| Q1-17 | Four-level potential and arbitrary transition theorem | [`S2XCombinatorics.lean`](S2XCombinatorics.lean) |
| Q1-14 | All-inside terminal contradiction as a covered placement of the general terminal theorem | [`S2XCombinatorics.lean`](S2XCombinatorics.lean) |
| Q1-18 | Both source placements, boundary frames, and all eight terminal placements | [`OrderedModel.lean`](OrderedModel.lean), [`S2XCombinatorics.lean`](S2XCombinatorics.lean) |
| Q1-19 | No S2X graph witness; extended Hoffman cuts; actual integral S2X carrier (`s2x_q1`) | [`S2XCorrespondence.lean`](S2XCorrespondence.lean) |
| Q1-20 | Literal designated-exit alphabet, graph provenance, zero-third-flow fact, exact PC1 raw/net correspondence | [`PC1Graph.lean`](PC1Graph.lean), [`PC1BlockSemantics.lean`](PC1BlockSemantics.lean), [`PC1Correspondence.lean`](PC1Correspondence.lean) |
| Q1-21 | Ordinary PC1 score and total-mass frame transfer | [`PC1FrameSemantics.lean`](PC1FrameSemantics.lean), [`PC1OrderedModel.lean`](PC1OrderedModel.lean) |
| Q1-21a | Open group-3 thread, exact opening suffix, and total-plus-\(\beta\)-third mass transfer | [`PC1FrameSemantics.lean`](PC1FrameSemantics.lean), [`PC1BlockSemantics.lean`](PC1BlockSemantics.lean), [`PC1Correspondence.lean`](PC1Correspondence.lean) |
| Q1-22 | Two-state transition invariant for arbitrary finite traces | [`PC1DCombinatorics.lean`](PC1DCombinatorics.lean) |
| Q1-23 | Score-model execution and all-terminal-placement contradiction | [`PC1OrderedModel.lean`](PC1OrderedModel.lean), [`PC1FrameSemantics.lean`](PC1FrameSemantics.lean) |
| Q1-23a | CAP-M1 comparison, designated-exit extraction, no PC1 witness, and actual integral PC1 carrier (`pc1_q1`) | [`PC1Correspondence.lean`](PC1Correspondence.lean) |
| Q1-24 | Exact conjunction called Lemma OM (`lemmaOM`) | [`LemmaOM.lean`](LemmaOM.lean) |

## Public declaration chain

For S2X:

```text
graph witness
  → s2xBlockMassModelOfWitness
  → S2XBlockMassModel.infeasible
  → S2XCutWitness.false
  → s2x_q1_cut
  → s2x_q1
```

For PC1(d):

```text
graph witness
  → pc1MassModelOfWitness
  → PC1MassModel.infeasible
  → PC1CutWitness.false
  → PC1CutWitness.false_of_head_unreachable
  → pc1_q1_cut
  → pc1_q1
```

The final wrapper is:

```text
s2x_q1 + pc1_q1 → lemmaOM
```

## Verification result

The following checks pass:

- full `lake build`;
- zero `sorry`, `admit`, or project-defined `axiom` in the Q1 package;
- `#print axioms` for `lemmaOM`, `s2x_q1`, `pc1_q1`, and
  `PC1MassModel.infeasible` reports only the standard Lean/mathlib
  axioms `propext`, `Classical.choice`, and `Quot.sound`;
- exact-column UV gates replay with zero formula/column failures, and
  the larger coverage-only gates replay with zero uncovered cases.

The UV gates are computational evidence and regression checks. The Lean
proofs of the ordered models are arbitrary-list inductions and do not
invoke those programs or any bounded-length result.
The length-six `formula` mode checks placement-complete certificate
coverage only; exact Farkas reconstruction is the separate length-five
gate.

## Nonclaims

This package does not formalize or prove Q2-09, joint selection,
Conjecture 1 for \(k=3\), or the general conjecture. External specialist
review of Q1 is still pending.
