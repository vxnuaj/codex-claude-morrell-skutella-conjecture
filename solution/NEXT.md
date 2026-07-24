# NEXT — program state and queue (through session 6; 2026-07-23)

*Entry points: this file (plan + state),
`audit/REVIEW-Q1-SESSION6.md` (the Q1 adversarial audit),
`audit/Q1-S2X.md`, `audit/Q1-PC1D.md`,
`audit/MANUSCRIPT.md` §§17.5–18 (proof-status-clean incorporation),
`HANDOFF-SESSION5.md` (history through the prior open state),
`audit/OPEN-THEOREM.md` (Conjecture JS + the m=1,q=1 decomposition),
and `solution/k2/K2-PROOF.md` (the formal k=2 document + Lean).
Governed by the Mathematical Research Policy in the root CLAUDE.md.*

## Program state (honest labels)

- ✅ **k=2: Proved** (paper + formal document + Lean-verified
  reduction with MS4 as explicit hypothesis). Ready for specialist
  priority check at the user's call.
- ✅ **Carrier layer, both regimes: Proved + externally reviewed** —
  FC (m≥2), V1Q2 (q≥2), CAP-M1 (m=1); NEG-V1 refutation certificates
  independently verified (caps-at-q dead at q=1, m≥2).
- 🔶 **m=1, q=1 (the smallest open case of Conjecture 1): Q1 is
  proved on paper; Q2 alone remains open.**  The new Q1 proof is
  internally audited and pending external specialist review.
- ⬜ **m=1, q≥2**: triples face needs selection (S2X refuted there —
  exact certificates); queued after m=1, q=1.
- ⬜ **m≥2 selection faces** (V3, F2, F3): open; deferred until m=1
  resolves (the OM machinery is the leading candidate to transfer).
- **General conjecture**: open; no counterexample ever (≈5,000
  whole-instance certifications + ~10M adversarial LPs/cuts across
  the programs; every refutation to date hit proof routes, never
  target statements).

## The queue (one open object; Q1 is closed at paper level)

### Q1 — Lemma OM assembly: CLOSED AT PAPER LEVEL

Session 6 replaces the open Coverage statement by an enhanced-run
score and a four-level potential.  Grouped conservation supplies four
exact frame boundaries (prefix/internal/suffix/global), which proves
S2X-q1 simultaneously for both source placements and all terminal
placements.  The former engineered length-10 obstruction is an exact
positive control for the new run upgrade, not a counterexample.

PC1(d) has its own model, as round 7 required: ordinary mid exits have
mass \(<d_2\), the designated exit has count cap one, mass \(<d_2\),
and \(X^3=0\).  A terminal-closing group-3 thread repairs the unique
\(\rho_2\)-potential defect at that exit.  Its two-state transition
table covers all gap types and all terminal placements.

Status and gates:

- S2X-q1: **Proved on paper (internally audited; pending external
  specialist review)**.
- PC1(d)/REL-PC1d: **Proved on paper (internally audited; pending
  external specialist review)**.
- Exact S2X placement-complete gate through length 5:
  1,893,888 cases, zero RHS/column failures; formula through length 6:
  15,774,060 cases, zero uncovered.
- Exact PC1d gate through length 5: 455,350 cases, zero failures;
  formula through length 6: 5,100,250 cases, zero failures;
  independent state recurrence through length 6: 2,594,685 cases,
  zero invariant failures.
- Full proof and audit:
  `audit/Q1-S2X.md`, `audit/Q1-PC1D.md`,
  `audit/REVIEW-Q1-SESSION6.md`, MANUSCRIPT §§17.5–18.

No k=3 resolution follows: Q2 is still required.

### Q2 — PC2 (chain riding / covering induction)

State: (ν,π)-reformulation exact; relief calculus proved; no-relief
cuts impossible (proved); deficit ≤ km+1[t₃∈S]−1[s∈S] proved;
bad-cut family near-laminar (4/48 crossing pairs).
**Session-5 refutation (falsify-first gate fired): the deficit-1
lemma is FALSE.** Exact flow realization `nu3-ferry` (demands
(9,8,5), m=q=1) has a cut with v₀(S)=2 — a weaving commodity-3 path
re-enters S four times (trunk ñ_lo=3 + three ferry re-entries ñ_lo=1
vs four mid exits, b(S)=0). Certificates:
`results/nu2-deficit2-cert.jsonl` (ordered model, exact),
`results/nu3-deficit2-flow.jsonl` (flow level, exact, audited
primitives, exhaustive cuts, control passed). The old "max deficit 1"
empirics were a random-sweep artifact. PC2 itself is NOT refuted: the
same weaving π relieves the cut up to 4 times (multi-relief).
MANUSCRIPT §15 session-5 addendum has the full record.
Remaining, precisely:
1. ~~Deficit-1 lemma~~ **REFUTED** (above). Deficit-3 OM hunt
   COMPLETE (`audit/code/nu3b.py`, 4.76M LPs): 26 deficit-3
   configurations exist at (9,9,5) with all terminals inside S
   (b(S)=−2) — so "v₀ ≤ 2" is dead too; no constant bound. The
   replacement target is the structural bound
   "v₀(S) ≤ #(π-usable entries of S)" (= the relief-calculus RHS):
   the deficit and the relief capacity must be bounded TOGETHER, per
   cut. (OM hits are float LPs — rationalize before citing any
   individual configuration.)
2. **Covering induction, multi-relief form**: one s→t₃ path relieving
   every bad cut, where a weaving path may relieve a single cut
   multiple times (entering via lower-bound arcs, net of thin-exit
   penalties), handling the non-laminar crossings AND deficit-2 cuts
   (P2-family repair induction is the model; the nu3-ferry instance
   is the mandatory test case).

### Then (in order, unchanged gates)
- m=1,q=1 assembly + ground rule 5 (mass validation, FRESH literature
  sweep — Skutella group active — external review of the whole).
- m=1, q≥2 selection; then m≥2 (V3/F2/F3), attempting OM-transfer.

## Standing constraints (do not delete)

- Policy rules 1/3/11/13/14 govern; statuses only from the approved
  vocabulary; every new chain goes through review before assembly
  (this session: 6/6 review rounds caught or validated something
  real — the loop works; keep using all three channels).
- Falsifier hygiene: maximized-margin or exact-rational certificates,
  not fixed ε (rounds 5–6 adoption).
- Write-up traps on file: keep the z-cancellation symbolic (F11);
  t1-A is a coefficient fact, not a deletion rule; corner-kill via
  F6+F7, not the unaudited demand-outflow step.
- JS is a sufficient route to k=3, not known necessary (G6);
  refutations of route-statements do not touch the conjecture.
- k=3 is itself partial: the conjecture is for all k. No general-k
  work before m=1 settles.
