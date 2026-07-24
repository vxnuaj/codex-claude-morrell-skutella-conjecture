/-
# OpenObligations.lean — documented open obligations (NO axioms, NO sorry)

This file contains NO mathematical content: it is the machine-checkable
registry of what is NOT verified. Per audit Part XIV, open obligations are
documented rather than encoded as axioms; nothing imports assumptions from
this file (it exports only `True`-valued markers so the build fails if a
verified file accidentally depends on an obligation).

## Open obligations of the k=3 program (statements in OPEN-THEOREM.md)

- **JS (central open theorem, Deliverable G).** Joint selection of
  `(n, Q, R, π)` satisfying (L), (i) and all four threshold rows.
  Not formalized; not proved on paper. Contains F2/F4/F5 below.

- **F2 (π-thin avoidance, m ≥ 2).** Existence of an s–t3 path π avoiding
  thin arcs shared with Q or R. The pre-audit "π-escape" count is FALSE
  (terminal-placement error; INVENTORY-2 C27).

- **F3 (excursion bound).** Any derived bound on backward thin-exit usage
  by selected paths. Never derived (INVENTORY-2 C29).

- **F4 (forced-full arcs).** `x_a ≥ d2` at arcs where every feasible
  carrier has `n_a = q+1` — open; the old cycle argument is FALSE
  (INVENTORY-2 C25).

- **F5 (T4 discretionary avoidance).** Triple-threshold selection on
  non-tight arcs. Unwritten (INVENTORY-2 C28).

- **G3 (thin-cap, m = 1, s ∉ S witnesses, ρ2 > c/2).** The per-arc
  forced-unit bound `≤ 1` in the absorbed system (GAPS.md #G3).

- **G5 (Z-forcing, s ∉ S witnesses).** GAPS.md #G5.

- **G6 (converse of Theorem RED).** "Conjecture 1 at k=3 ⟹ T3 IP
  feasible" — open; the pre-audit equivalence claim is withdrawn.

## Paper-proved but NOT Lean-verified (see LEAN-CORRESPONDENCE.md)

Theorems L1, L1′, M(†), TC, SC, B, LS, SUF, CI, TP, UN(2)(3), W, RED,
SUB-T, FC, ASH, DC, CH, ZS: their proofs use Hoffman/Gale feasibility,
max-flow–min-cut, or path decompositions — infrastructure deliberately
outside the initial Lean scope (Part XIV).
-/

namespace Msverify.OpenObligations

/-- Marker: this module carries no proofs. -/
def registryOnly : True := trivial

end Msverify.OpenObligations
