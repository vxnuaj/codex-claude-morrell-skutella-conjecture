# Audited K3 core

[`Proof.md`](Proof.md) is the full proof-status-clean K3 manuscript. It
contains precise definitions, audited lemmas, complete paper proofs,
historical proof-development sections explicitly superseded in place,
and open obligations with their exact status.

The complete Stage 1 foundation layer is formalized in
[`../../Foundations/`](../../Foundations/). The audited Stage 3 support
layer now includes:

- [`CarrierFeasibility.lean`](CarrierFeasibility.lean) — K01–K02;
- [`SingleCap.lean`](SingleCap.lean) — corrected K03–K04 and K06/K06a;
- [`Counterexamples.md`](Counterexamples.md) and
  [`Counterexamples.lean`](Counterexamples.lean) — exact Stage 3
  refutations, beginning with corrected K05;
- [`BridgeSafety.lean`](BridgeSafety.lean) — K07/K07a;
- [`DamageAndLowerSide.lean`](DamageAndLowerSide.lean) — K08–K11;
- [`TwoPathSelection.lean`](TwoPathSelection.lean) — K12;
- [`UnitsOfNFull.lean`](UnitsOfNFull.lean) — K13;
- [`T3Reduction.lean`](T3Reduction.lean) — K14–K15; and
- [`SubtractionAndTightSafety.lean`](SubtractionAndTightSafety.lean) —
  K18–K19;
- [`FinalCap.lean`](FinalCap.lean) — the complete four-case graph-level
  Hoffman proof of K20 in both carrier regimes; and
- [`ThinCoLocation.lean`](ThinCoLocation.lean) — K21, including the
  absorbed third-unit extraction and labelled-path controls; and
- [`AcyclicityShield.lean`](AcyclicityShield.lean) — the exact K22 scope
  and K23’s three-vertex terminal-inside counterexample; and
- [`DistinctThinExits.lean`](DistinctThinExits.lean) — all terminal
  placement clauses of K24, with the open-regime assumption explicit.
- [`ChainLemma.lean`](ChainLemma.lean) — K25’s exact strict-total-order
  core for load-two arcs, deliberately separated from open K26.
- [`ZForcing.lean`](ZForcing.lean) — K27’s complete source-inside,
  single-thin-exit proof; it does not assert the open K28 extension.
- [`UnblockabilityMass.lean`](UnblockabilityMass.lean) — K29’s narrow
  two-positive-\(x^3\)-exit mass theorem, without a selection claim.
- [`SimultaneousCaps.lean`](SimultaneousCaps.lean) — complete graph-level
  Hoffman proofs of K36/V1Q2 and K37/CAP-M1.
- [`CapCounterexamples.lean`](CapCounterexamples.lean) — K38/NEG-V1 and
  K39/S2X-\(q\ge2\), with self-contained integer DAG-flow certificates and
  Lean-verified Hoffman contradictions.
- [`PC1Preliminary.lean`](PC1Preliminary.lean) — K40’s exact finite
  Hoffman-witness formulation and the three non-residual PC1 witness-class
  exclusions, including the four \(t_1,t_2\) placements.
- [`HistoricalCounterexamples.lean`](HistoricalCounterexamples.lean) —
  literal exact refutations of K41’s cycle inference and K42’s
  terminal-placement-insensitive \(\pi\)-escape count.
- [`OpenFaces.md`](OpenFaces.md) and
  [`OpenFaces.lean`](OpenFaces.lean) — exact, definition-only statements
  of the genuinely open K43--K45 propositions, plus K46’s documented
  retirement as an unformulated historical mechanism.

[`SafetyAlgebra.lean`](SafetyAlgebra.lean) and
[`UnitsOfN.lean`](UnitsOfN.lean) remain as preserved scalar predecessors.
The separately audited Stage 4 proof attempts and retired routes live in
[`../Historical/`](../Historical/); no historical node is imported as a
dependency of this core or of the live joint-selection program.

The exact declaration-level scope is
[`Formalization.md`](Formalization.md). These verified support results do
not formalize or prove the full K3 manuscript, native no-gap, Q1, Q2, joint
selection, or the conjecture.
