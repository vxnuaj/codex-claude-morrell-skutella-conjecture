# ROADMAP — program state and live queue (session 6 + deficit audit; 2026-07-24)

*This is the sole live research queue. Entry points:
`STATUS.md`; the Q1 package under `../proofs/Msverify/K3/Q1/`;
the K3 core proof under `../proofs/Msverify/K3/Core/`; the active Q2
package under `../research/K3/Q2/`; and the K2 package under
`../proofs/Msverify/K2/`. The closed Stage 4 audit is under
`../proofs/Msverify/K3/Historical/`; historical handoffs and prior queues
are under `../archive/`. Governed by the Mathematical Research Policy in
the root `CLAUDE.md`.*

## Program state (honest labels)

- ✅ **Stage 0 boundary audit: complete.** E01--E12 now have exact
  statements, citations, scope audits, and an explicit paper/Lean boundary
  in `../proofs/Msverify/ExternalInputs/`. E01 is now self-containedly
  proved and fully Lean-certified. E02 is also fully Lean-certified,
  including its \(+\infty\)-upper extension. E03--E12 remain
  source-verified published inputs/context and are not project
  proof/formalization action items.
- ✅ **Stage 1 foundations: complete.** F01 and F03--F11 have complete
  formal Markdown proofs and exact full Lean formalizations; F02 remains
  the explicit published path-decomposition input. F12--F14 are retired
  N/A after dependency recomputation, with all history retained.
- ✅ **Stage 2 established results: complete.** B01--B17 were audited
  sequentially. Every closed project-owned result now has a formal
  Markdown proof/refutation and exact full Lean verification; B09a and
  B11a remain explicitly open, while B15a is externally certified and
  action-closed. In particular, `k=2` is fully graph-formalized with MS4
  as an explicit published premise.
- ✅ **Stage 3 support audit: complete; selection remains open.** Every
  K01--K46 item has an exact audit disposition. Closed true/false items
  through K42 have formal Markdown and Lean verification; nine precisely
  stated K-items remain open, and retired mechanisms have no live edges.
- ✅ **Stage 4 historical-program audit: complete.** Every H01--H29
  checklist is closed with a proof, exact refutation, or explicit N/A
  retirement. The audited historical package has no dependency edge into
  Q1, Q2, or JS.
- ✅ **Carrier layer, both regimes: Proved + externally reviewed** —
  FC (m≥2), V1Q2 (q≥2), CAP-M1 (m=1); NEG-V1 refutation certificates
  independently verified (caps-at-q dead at q=1, m≥2).
- 🔶 **m=1, q=1 (the smallest open case of Conjecture 1): Q1 is
  proved on paper; Q2 alone remains open.**  The new Q1 proof is
  internally audited and pending external specialist review.
- ⬜ **m=1, q≥2**: triples face needs selection (S2X refuted there —
  exact certificates); queued after m=1, q=1.
- ⬜ **m≥2 selection faces** (V3 and exact F2/K43): open; deferred until
  \(m=1\) resolves (the OM machinery is the leading candidate to
  transfer). Historical F3/K46 is retired as unformulated; create a new
  precisely quantified backward-mass conjecture only if a future route
  needs one.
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
  `proofs/Msverify/K3/Q1/S2X.md`, `proofs/Msverify/K3/Q1/PC1D.md`,
  `proofs/Msverify/K3/Q1/reviews/InternalAudit.md`, MANUSCRIPT §§17.5–18.

No k=3 resolution follows: Q2 is still required.

### Q2 — PC2 (chain riding / covering induction)

State: (ν,π)-reformulation exact; relief calculus proved; no-relief
cuts impossible (pending the explicit placement table recorded in
`REVIEW.md`); for **finite-cap** cuts,
deficit ≤ km+1[t₃∈S]−1[s∈S] is proved;
bad-cut family near-laminar (4/48 crossing pairs).
**Session-5 refutation (falsify-first gate fired): the deficit-1
lemma is FALSE.** Exact flow realization `nu3-ferry` (demands
(9,8,5), m=q=1) has a cut with v₀(S)=2 — a weaving commodity-3 path
re-enters S four times (trunk ñ_lo=3 + three ferry re-entries ñ_lo=1
vs four mid exits, b(S)=0). Certificates:
`research/K3/Q2/certificates/nu2-deficit2-cert.jsonl` (ordered model, exact),
`research/K3/Q2/certificates/nu3-deficit2-flow.jsonl` (flow level, exact, audited
primitives, exhaustive cuts, control passed). The old "max deficit 1"
empirics were a random-sweep artifact. PC2 itself is NOT refuted: the
same weaving π relieves the cut up to 4 times (multi-relief).
The complete corrected record is
`proofs/Msverify/K3/Q2/DeficitBounds.md`.

Closed auxiliary audit:

1. The uniform deficit-one lemma is **refuted** by `nu3-ferry`.
2. One of the historical floating-point deficit-three hits has been
   rationalized and realized as a genuine 21-vertex DAG flow. Its
   finite-cap cut has v₀=3, so the uniform deficit-two lemma is also
   **refuted**.
3. The stronger claim “no absolute constant bound exists” is
   withdrawn. A single v₀=3 witness does not give an unbounded family;
   the exact absolute-bound question is open and is not a prerequisite
   for the next proof target.

Remaining, precisely:

1. **Covering induction, multi-relief form**: one s→t₃ path relieving
   every bad cut, where a weaving path may relieve a single cut
   multiple times (entering via lower-bound arcs, net of thin-exit
   penalties), handling non-laminar crossings and deficits beyond two
   without assuming any unproved constant cap. The exact
   `nu3-ferry` and deficit-three two-track instances are mandatory test
   cases. A useful sufficient target is the per-cut structural bound
   \(v_0(S)\le\#(\pi\text{-usable entries of }S)\), with all cuts
   covered simultaneously by the same path.

### Then (in order, unchanged gates)
- m=1,q=1 assembly + ground rule 5 (mass validation, FRESH literature
  sweep — Skutella group active — external review of the whole).
- m=1, q≥2 selection; then m≥2 (V3/F2), attempting OM-transfer.
  Historical F3/K46 is not a live theorem.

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
