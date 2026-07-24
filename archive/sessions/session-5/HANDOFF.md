# HANDOFF — session 5 (2026-07-23, late) — for any incoming agent

**SESSION-6 SUPERSESSION NOTICE.** This file is the historical handoff
for the state before Q1 was closed.  Its statements that the all-length
Coverage Theorem, the \(s\in S\) branch, PC1(d), or Lemma OM/Q1 are
open are superseded by `audit/Q1-S2X.md`, `audit/Q1-PC1D.md`, and the
fresh audit `audit/REVIEW-Q1-SESSION6.md`.  Q1 is proved on paper
(internally audited; pending external specialist review).  Q2 remains
open and is the only unresolved dependency for the \(m=1,q=1\)
assembly.  No \(m=1,q=1\), \(k=3\), or general-conjecture resolution
is claimed.  The live queue is `NEXT.md`.

Audience: a fresh agent (human or AI) taking over the k=3 program.
Read order: root `CLAUDE.md`/`AGENTS.md` (policy — MANDATORY, esp.
the 14-rule Mathematical Research Policy), then `solution/NEXT.md`
(current queue), then `solution/audit/MANUSCRIPT.md` §§15–17.4 (this
session's mathematics), then this file for the narrative + code map.
Statuses use only the approved vocabulary (policy rule 13).

## ROUND-8 ADVERSARIAL REVIEW (later same day) — supersedes §17.2–§17.4 headlines below

The requested adversarial review is recorded in
`audit/REVIEW-S17-ROUND8.md`; corrected mathematics is in MANUSCRIPT
§§17.2–§17.4 and the live queue is `NEXT.md`.

Three former “proved” local statements were false as written:

1. Proposition T1 omitted C3 (no exit strictly between the first exit
   and first ferry).  Exact counterexample: `E3A X2 X2 E2B E3A`.
   The RHS formula was correct; C3 repairs the column characterization.
2. S4's all-$d_2$ T2′ certificate fails on four target-1 tail anchors
   (exact RHS $+736$ at $(12,11,11)$).  S4's conclusion survives via
   the best-mode $d_2$ suffix window (exact general proof).
3. The split-cost iff was wrong for incremental threads.  The exact law
   is $R_{\rm split}-R_{\rm one}=c\rho_2(1-g)$: neutral at one exit,
   strictly better at two or more.  A length-8 exact example changes
   RHS $+5\to-10$ while the old criterion predicts no benefit.

Additional corrections: the claimed $N_3^{in}\ge N_3-1$ reduction is
withdrawn; “the residue is many-in-span-t3” is heuristic; T1/T3 are
not literally single-window extreme points.  P4, repaired S4, an
explicit master-span assignment and formula, the boundary implication,
and multi-thread column identities have been rederived and internally
audited (pending external review).

Gate record: length 6 reproduces with zero uncovered.  The pre-review
checked-in length-7 gate actually left four pairs uncovered, not zero;
all four have exact master-span certificates, and the omission was that
the code did not implement (M) although the prose counted it.
`master_weights_all` is now added and the full repaired length-7 rerun
checked 1,582,030 violating words at four parameter points with zero
uncovered.  This is exact finite computational evidence, not a proof
of the all-length Coverage Theorem.

At the end of session 5 the all-length Coverage Theorem remained
Open.  Session 6 closes it as stated in the supersession notice above.
No round-8 defect refuted the two-ledger frame, Lemma OM, JS, or
Conjecture 1.

## What k=3 needs (dependency chain, honest form)

k=3 (via the joint-selection route — SUFFICIENT, not known
necessary, audit gap G6)
← m=1, q=1 (smallest open case; all substrate proved + reviewed)
← Lemma OM ∧ PC2 (the two pillars; `audit/OPEN-THEOREM.md`)
← Lemma OM = queue item Q1.1: s∉S branch (then one open statement, see
below) + s∈S branch (mirror; §14 chains cover much) + PC1d model
extension (NOT mechanical — round-7 correction).
After m=1,q=1: still m=1 q≥2 (S2X refuted there — needs its own
selection), then m≥2 faces (V3/F2/F3). PC2 = covering induction,
multi-relief form (see below).

## Session-5 results (each banked in MANUSCRIPT / results/)

1. **PC2 deficit-1 lemma REFUTED, exactly** (§15 addendum).
   Flow-level counterexample `nu3-ferry`, demands (9,8,5), m=q=1:
   cut with baseline deficit v₀(S)=2 via a weaving commodity-3 path
   (4 re-entries). Exhaustive exact verification with the audited
   primitives; controls passed. PC2 itself HOLDS on the instance
   (multi-relief: 3/4 paths clear all cuts). Old "max deficit 1"
   empirics = random-sweep artifact. Deficit-3 hunt (4.76M LPs): 26
   OM configurations at (9,9,5) all-terminals-inside. **Later
   correction (2026-07-24):** the displayed implication to “no
   constant deficit bound” was invalid. One hit is now exact and
   flow-realized, proving only that \(v_0\le2\) is false; the absolute
   bound question is open. PC2's induction must bound deficit vs relief
   capacity per cut ("v₀(S) ≤ #(π-usable entries)"). Mandatory test
   case for any PC2 argument: nu3-ferry.
   Files: `results/nu2-deficit2-cert.jsonl`,
   `results/nu3-deficit2-flow.jsonl`; code `audit/code/nu2.py,
   nu2_cert.py, nu3.py, nu3b.py`.

2. **The certificate program for Lemma OM (s∉S, all-terminals-in)**
   (§17.1–§17.4). The two-ledger relaxation (round-6 frame; its
   general sufficiency is still CONJECTURE) admits an explicit
   rule-based Farkas-certificate family — the "box-compensated
   window frame" + threads:
   - Templates T0 (unthreaded skeleton), T1 (threaded; round-8
     corrected validity: C1 ∧ C2 ∧ C3 ∧ (★)), T2′ (suffix
     window, tail anchors at any position via B₁₂ boxes), T3
     (pure-B conservation, 3-line proof), T4/T4′ (prefix windows),
     T5 (unified window; exit-box identity: thin exit costs exactly
     c·d₂ = 1 target unit, mid = 2), windowed-T0, per-anchor and
     per-ferry mode choices. The single-window identities and the
     corrected incremental-thread identities are proved on paper
     (round-8 internally audited; pending external review).
   - Exhaustive gate (`audit/code/dichotomy_gate.py`): ALL words to
     length 7, full alphabet, 4 parameter points (extremal
     (12,11,11), killing band (12,10,8)/(12,11,9), generic):
     1,582,030 violating words.  The pre-review code left FOUR
     uncovered (not zero), all exactly covered by the master-span
     template that the prose counted but code omitted; repaired rerun
     has zero uncovered.  This is exact finite computational evidence,
     not an all-length proof.
   - **Position Lemmas P4/S4 (round-8 audited):** ≥4 target mass
     before the first exit (T4) or after the last exit (best-mode
     $d_2$ suffix, NOT all-$d_2$ T2′) ⟹ covered.
     Hence hard words carry ≤3 mass outside the exit interval per
     side.
   - **Master span-criterion (M) (proved):** validity of the
     grand-span certificate ⟺
     ρ₂(k_m+I_S+2) < c+cs+ρ₁(N_A−1)+ρ₂T_F+N₃ⁱρ₂(c−ρ₂)/c.
     The explicit T0+$\rho_2$-block assignment removes C1–C3.
   - **Boundary coincidence (proved):** (M)-hardness ⟹
     N_A(3ρ₂−ρ₁) ≥ c+2ρ₂−ρ₁ = EXACTLY the CORE′ chain's kill
     threshold (CORE′, §14 round-6, kills ≤). The weapons meet
     edge-to-edge.  The former further localization to
     many-in-span-t3 is only heuristic.
   - Other proved conditions: V6 (c-frame + t2-ferry upgrades):
     hardness needs ρ₂(k_m−N_F2) ≥ c−ρ₁−ρ₂+ρ₁N_A+cs.  Correct
     incremental split law:
     $R_{\rm split}-R_{\rm one}=c\rho_2(1-g)$.

3. **THE ONE OPEN STATEMENT of the s∉S branch** (§17.4): the broad
   all-length Coverage Theorem for words surviving the proved
   window/master/boundary tests, in the band
   ρ₂ ≤ ρ₁ < 2ρ₂+ρ₂²/c. Identified route: MULTI-THREAD
   certificates — one ρ₂-thread (P³ₒ@exit → P³ᵢ@heavy) per
   c3-refill epoch; m₃ > c−ρ₂ per t3-anchor is two-ledger-provable
   (branch-A row vs B₁₂ box). This is the §17 Ansatz's "position
   rule."  Round 8 proved the multi-thread column identities and
   exact split law. **CAVEAT: the alternating one-exit pattern is
   exactly NEUTRAL (no net gain)** — see
   §17.4's decision procedure: (1) optimize exact disjoint-block RHS
   with both boundary-t3 placements retained; (2) if neutral,
   extract LP duals from engineered long interleavings (len 10–16,
   including but not restricted to N₃≥3) — the
   dual-decoding step has revealed the true structure at every
   stage; (3) if some such word is LP-FEASIBLE, the frame
   conjecture is refuted → move to full-D16.1 arguments. Any
   outcome is decisive.

4. **Round-7 review** (LIT.md ledger): §15 addendum SOUND, §17
   computation SOUND; found + fixed: Theorem REL was stated over
   the proved-feasible CAP-M1 system (vacuous) → restated for S2X
   (proof verbatim); "stated in FULL"/PC1d clause withdrawn (PC1d
   not expressible in D16.1 — own model extension needed); "no
   search left" overclaim scoped; thread necessity = ρ₁=ρ₂ fact.
   Round 8 has now reviewed and corrected §§17.2–§17.4; repaired
   paper claims remain pending external review.

## Code map (all in `solution/audit/code/`, exact-arithmetic
verification throughout; scipy float LPs are evidence only)

- `dual_scan.py` — two-ledger LP builder (`build`) + dual extractor.
- `dual_verify.py` — rule-based T1 certificates, exact Farkas
  checker (`rows_exact`, `rule_weights`, `verify`).
- `dual_verify2.py` — T2′ + `check_farkas` (the reusable checker).
- `dichotomy_gate.py` — THE GATE: full template arsenal (T0–T5,
  corrected master spans, windows, modes, `master_weights_all`,
  `t5_weights_all`, `t0_weights_all`, T3),
  exhaustive word enumeration; from this directory run
  `uv run --with scipy python dichotomy_gate.py 6`.
- `review_s17.py` — round-8 independent exact harness: detects the
  former T1/S4/split defects, verifies corrected position/master
  formulas, and runs broken-box positive controls.
- `coverage_hunt.py`, `coverage_hunt2.py` — statistics-level
  hardness scans (candidate hard vectors; positions not modeled —
  candidates must be realized as words and run through the gate).
- `dual_extract.py` — extremal-family duals; reproduces the
  −6/(29g+18) law at (12,11,11).
- `nu2/nu2_cert/nu3/nu3b.py` — the PC2 deficit refutation pipeline.
- Older falsifiers: `om2.py` (ordered-model adversary), `fc_check`,
  `t1cap/t1zig/t1fat/t1dzig`, `fq1.py`.
- Regressions before trusting changes: `cd solution/code &&
  python3 verify_appendix.py && python3 test_controls.py`.

## Process rules that earned their place (do not skip)

- Falsify-first: every candidate lemma gets an exact falsifier with
  a positive control BEFORE proof investment. This session it
  killed deficit-1 (would have been a wasted proof effort) and
  caught the T1 template's incompleteness via a PREDICTED breaking
  word.
- Exact arithmetic decides; float LP hits get rationalized
  (`Fraction`) before being believed.
- Every new chain goes through review before assembly (7/7 rounds
  found something). The three-channel loop: internal fresh-context
  agent, external GPT-5.5, independent certificate verification.
- The extremal family E3A [X2 E1B E1B]^g X2 E3A has margin
  −6/(29g+18) → 0⁻: NO uniform-slack argument can work; only
  exactly-tight certificates. Test any new idea against it first,
  then against the killing band ρ₂ > c/2.
- Statuses: conjectured / heuristic / computationally supported /
  proof sketch / partially proved / proved on paper (audited) /
  pending external review / Lean-verified / false / obsolete.
