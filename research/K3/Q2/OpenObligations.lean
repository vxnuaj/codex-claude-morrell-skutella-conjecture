/-
# OpenObligations.lean — documented open obligations (NO axioms, NO sorry)

This file contains NO mathematical content: it is the machine-checkable
registry of what is NOT verified. Per audit Part XIV, open obligations are
documented rather than encoded as axioms; nothing imports assumptions from
this file (it exports only `True`-valued markers so the build fails if a
verified file accidentally depends on an obligation).

## Open obligations of the k=3 program

Exact statements and scopes are in `REVIEW.md`,
`K3/Live/Proof.md`, `research/K3/JointSelection.md`, and the Q2 README.

- **JS (central open theorem, Deliverable G).** Joint selection of
  `(n, Q, R, π)` satisfying (L), (i) and all four threshold rows.
  Not proved on paper. The selected target-rooted graph splits it into
  four exhaustive parameter regimes. Q2 blocks only `m=q=1`; the other
  three scoped JS statements (`m=1,q≥2`, `m≥2,q=1`, `m≥2,q≥2`) are
  separately open and have no complete assembly. The generic case split
  is verified in `K3/Live/DependencyAssembly.lean`, but contains no JS
  assumption or proof. K43--K45 have exact definition-only encodings in
  `K3/Core/OpenFaces.lean`; those definitions are not assumptions or
  proofs.

- **F2 / K43 (π-thin avoidance, m ≥ 2).** Simultaneous existence of the
  thin-capped carrier and all three labelled paths, with total path
  multiplicity at most one on every thin arc. Open; exact definition
  `K43PiThinAvoidance`. The pre-audit "π-escape" count is FALSE
  (terminal-placement error; INVENTORY-2 C27).

- **Historical F3 / K46 (excursion mechanism).** Retired as
  obsolete/unformulated. The archived display never defined `bwd`, the
  carrier/cut selection, terminal quantifiers, or its exact conclusion.
  It has no live dependency edge. A future precise conjecture would be a
  new item, not a completion of K46.

- **F4 / K44 (forced-full arcs, ordinary m ≥ 2).** `x_a ≥ d2` at arcs
  where every ordinary thin-capped carrier has `n_a = q+1`, with
  nonemptiness explicit. Open; exact definition `K44ForcedFullSafety`.
  The old cycle argument is FALSE (INVENTORY-2 C25).

- **F5 / K45 (discretionary triple closure).** If every native T3 row
  except the triple row is jointly feasible, can all four objects be
  reselected so the triple row also holds? Open; exact definition
  `K45DiscretionaryTripleClosure`.

- **G3 (thin-cap, m = 1, s ∉ S witnesses, ρ2 > c/2).** The per-arc
  forced-unit bound `≤ 1` in the absorbed system (GAPS.md #G3).

- **G5 (Z-forcing, s ∉ S witnesses).** GAPS.md #G5.

- **G6 (converse of Theorem RED).** "Conjecture 1 at k=3 ⟹ T3 IP
  feasible" — open; the pre-audit equivalence claim is withdrawn.

- **Q2 / PC2 multi-relief covering.** One `s`–`t3` path must satisfy
  every finite-cap cut's relief inequality simultaneously. Q2-01--Q2-04,
  including the full fixed-path equivalence and placement table, are
  graph-level Lean-verified in `K3/Q2/Foundation.lean`; they do not
  select the one common path. Q2-09a is graph-level Lean-verified in
  `K3/Q2/EntryCount.lean`. Q2-09b fixed-carrier path rounding is
  graph-level Lean-verified in `K3/Q2/FixedCarrier.lean`. The remaining
  existence/projection statement is open. The deficit-one and deficit-two
  auxiliaries are false by exact Lean-checked graph-flow certificates;
  neither is an assumption here. Exact positive controls also refute
  arbitrary residual completion and forced-arc cardinality with
  arbitrary tie-breaking. They further refute the universal claim that
  every minimum-doubled-mid carrier is labelable, even with positive
  aggregate support. Existence of some labelable minimum carrier and the
  lexicographic red-box-overlap tie-break are only finitely tested
  research candidates, not theorems or assumptions. A further exact
  positive-support control refutes universal labelability of global
  full-red-box-distance minimizers when the primary doubled-mid
  objective is dropped. Another refutes nearest-normalized-aggregate
  selection even existentially: its unique nearest carrier is
  nonlabelable, while all of its minimum-doubled-mid carriers label.

- **Absolute finite-cap deficit bound.** It is open whether one
  constant, independent of the graph, demands, flow, and cut, bounds
  every open-regime `m=q=1` baseline deficit. The historical claim
  that no such constant exists is withdrawn. This question is not a
  dependency of Q2: a direct deficit-versus-relief theorem could
  bypass it.

## Paper-proved but NOT fully Lean-verified

- the conditional Q2-10 assembly; and
- the graph-level wrappers A01--A03.

The formerly listed K3 carrier, safety, selection, and sufficiency lemmas
now have exact graph-level Lean formalizations in `K3/Core/`; consult the
live `REVIEW.md` and package `Formalization.md` files for the current
boundary.
-/

namespace Msverify.OpenObligations

/-- Marker: this module carries no proofs. -/
def registryOnly : True := trivial

end Msverify.OpenObligations
