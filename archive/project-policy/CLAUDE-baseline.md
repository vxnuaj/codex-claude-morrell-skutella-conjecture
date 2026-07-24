# Project: Resolve Morell–Skutella Conjecture 1

The task (full statement: `morell-skutella-prompt.md`): prove or disprove
Conjecture 1 — every fractional flow x on a single-source DAG admits an
unsplittable flow y with x_a − d_max ≤ y_a ≤ x_a + d_max on every arc.
Reference papers are in `references/` (all five have been read; verbatim
statements of everything relied on were extracted and verified).

## SESSION 6 (2026-07-23): CURRENT STATE — read this first

Entry points (in order): this file's Mathematical Research Policy
(mandatory) → `solution/NEXT.md` (queue) →
`solution/audit/REVIEW-Q1-SESSION6.md` (fresh adversarial audit) →
`solution/audit/Q1-S2X.md` and `Q1-PC1D.md` (full proofs) →
`solution/audit/MANUSCRIPT.md` §§17.5–18. Headlines: queue item Q1
(Lemma OM: S2X-q1 plus PC1(d)) is **proved on paper, internally
audited, pending external specialist review**.  The all-length
Coverage Theorem is closed by an enhanced run score and four-level
potential for both source placements and all terminal placements.
PC1(d) is closed by its own designated-exit model, REL, and a
terminal group-3 thread; it is not incorrectly folded into D16.1.
Exact gates: S2X 1,893,888 placement-complete cases through length 5
with exact columns and 15,774,060 formula cases through length 6;
PC1d 455,350 exact cases through length 5, 5,100,250 formula cases
through length 6, and 2,594,685 independent state-recurrence cases
through length 6; zero failures.  These gates are evidence, not the
all-length proofs.  Q2 (multi-relief covering induction) is now the
only open object for m=1,q=1.  PC2's deficit-1 lemma remains exactly
refuted (nu3-ferry).  This historical snapshot then asserted, without
support, that no constant deficit bound exists; the 2026-07-24 audit
withdrew that assertion and left the absolute-bound question open.
Consequently m=1,q=1, k=3, and the general conjecture are NOT proved.
`AGENTS.md` is a symlink to this file (for codex/GPT agents).

## AUDIT (2026-07-23, later): `solution/audit/` SUPERSEDES the status labels below

A full adversarial audit + Lean formalization (AUDITOR.md deliverables
A–H) now lives in `solution/audit/` — start at `audit/README.md`.
Headlines: FINAL-CAP proved in BOTH regimes (m≥2 closed former F1;
pending external review); lower-side theorem repaired (needed
n ≤ q + 1_R, supplied by units-of-n(3)); "k=3 ⟺ native no-gap" demoted
to one-way (no-gap ⟹ k=3 only); L1/L1′ s∈S Hoffman case repaired;
new open gaps G3/G5 recorded; k=3 remains NOT proved — the single open
statement is the joint-selection theorem (`audit/OPEN-THEOREM.md`),
smallest open case m=1, q=1; next targets: `audit/TARGETS.md` (T1–T5).
`audit/MANUSCRIPT.md` is the only proof-status-clean document; the Lean
project `audit/msverify/` compiles with zero sorry. Where labels below
disagree with the audit, the audit governs.

## Mathematical Research Policy (mandatory; governs every session)

The goal is to discover mathematical truth, not to complete a proof.
These rules extend the "Epistemic ground rules" below; where they
overlap, both apply.

1. **Never optimize for a completed proof.** Do not prefer a proof over
   identifying a flaw. A correct "this fails here" is strictly better
   than an incorrect proof.
2. **Every theorem is false until fully proved.** Treat every claimed
   theorem as a conjecture until every logical step has been verified.
   Do not mentally promote partially justified statements into
   established facts.
3. **Never silently strengthen statements.** Always distinguish: A ⇒ B;
   A ⇔ B; a sufficient condition; a necessary condition; a proof
   architecture; an equivalent formulation. Never substitute one for
   another. (Lesson on file: "k=3 ⟺ native no-gap" was only ever
   proved one-way — audit gap G6.)
4. **Never solve a different problem.** Before proving anything,
   restate the exact theorem; verify every later argument proves THAT
   statement, not a stronger, weaker, or modified one.
5. **Never reuse an old lemma after changing assumptions.** When
   hypotheses change: recheck every downstream theorem, verify every
   dependency, and invalidate outdated lemmas until re-proved
   (recompute the dependency graph — `solution/audit/deps.json`).
6. **Banned connectives.** "Same argument", "similarly", "routine",
   "obvious", "it follows", "margins scale" — unless the omitted
   derivation has actually been checked and cited. Otherwise write
   **GAP:** with the exact missing implication.
7. **Every global argument must be checked against all local
   configurations.** For every cut, reachability, or induction
   argument: explicitly enumerate terminal placements (s ∈ S / s ∉ S
   and every subset of terminals inside/outside). Never assume the
   generic case is the only case. (This trap fired three times in this
   project — π-escape died on it.)
8. **Counting proofs must count the required object.** Number of exits,
   reachable exits, usable exits, free exits, label-compatible exits,
   capacity, and support are all different quantities; every inference
   between two of them requires its own proof.
9. **Evidence is not proof.** MILP verification, random testing, and
   exhaustive finite search increase confidence but prove nothing about
   the general theorem. Label such results "Computational evidence;
   not a proof." Never cite computational success to justify a
   mathematical implication.
10. **When a proof becomes simpler, restart the audit.** Do not patch
    old proofs; re-derive from scratch in the new architecture and
    delete obsolete arguments rather than carrying them forward.
11. **Prefer identifying the remaining obstruction.** If ten pages
    reduce to one unresolved theorem, state that theorem precisely
    (current one: `solution/audit/OPEN-THEOREM.md`). Never claim the
    proof is nearly complete because only one theorem remains — the
    last theorem may contain essentially the whole difficulty.
12. **Adversarial mode is the default.** After every claimed proof:
    attempt a counterexample; hunt for a missing hypothesis; hunt for
    a hidden case split; try to invalidate each implication. Only
    after these fail may confidence increase.
13. **Confidence is earned incrementally.** Never say "proved",
    "complete", or "resolved" unless every logical dependency has been
    audited. Use explicit statuses only: conjectured / heuristic /
    computationally supported / proof sketch / partially proved /
    proved on paper (audited) / pending external review / formally
    (Lean-) verified / false / obsolete.
14. **The objective is mathematical truth.** Not elegance, not
    completion, not optimism. Truth has absolute priority over
    progress.

## Current state (end of sessions 2026-07-22/23) — READ THIS FIRST

- **PROVED** (in `solution/THEOREM.md`, machine-validated in exact
  arithmetic, novelty checked against the 5 papers + a live web search):
  - Theorem A: Conjecture 1 for k = 2 commodities.
  - Theorem B: Conjecture 1 whenever the k−1 smallest demands form a
    divisibility chain.
  - Theorem C/D/D′: additive bound Σdᵢ − d₍₂₎ for arbitrary demands;
    k = 3 correct within d_min/3.
  - Theorem E: graph-free equivalence (ordered splice-closed path systems).
  - Theorem F: the Dichotomy Lemma for k=3 (per-arc necessity conditions
    for damage in the MS4 peel-and-round tree; safe rounding window wider
    than the grid at every arc, at two levels).
- **REFUTED with exact certificates** (do NOT retry these): L-C4,
  "A1 < 1", T2 hard steering, T3 margin box, S* window rounding — ledger
  in `solution/NOTES-K3.md`. Also: single-commodity local-search proofs of
  the general conjecture are dead (`solution/NOTES-H1.md`, margin-strict
  certificates).
- **k = 3 STATUS (final, after review round 3 — 2026-07-23): NOT
  PROVED; a nearly-complete candidate proof exists.** Authoritative
  document: `solution/PROOF-K3.md` — but its **round-3 section (at the
  end) OVERRIDES the optimistic labels in its closing appendices**;
  read that section first, then the body. Executive summary in
  `solution/HANDOFF.md` §0.
  - **Solid** (proved + survived external review rounds 1–3):
    sufficiency theorem (raw form); lower-side theorem; two-path
    selection lemma (+ automatic forced arcs); L1 (m≥2) and L1′
    (m=1, absorption); corrected single-cap Hoffman analysis;
    units-of-n theorem; subtraction theorem; acyclicity shield
    (**all-terminals-outside form only**); ultrathin identity;
    fractional witness theorem; equivalence k=3 ⟺ native no-gap;
    per-cut capacity/mass lemmas; nlo < x/c; the m=1 FINAL-CAP chains
    (checkable-grade, pending detailed re-verification).
  - **Open frontier F1–F5** (stated in PROOF-K3.md round-3 section;
    conclusions all empirically perfect, proofs open): F1 FINAL-CAP
    at proof level for m≥2 (full signed terminal-membership case
    table); F2 π-escape with correct per-case crossing demands (the
    t₁,t₂-inside case is the hard one); F3 the excursion/backward-mass
    cut bound; F4 a T1 closure at forced-full arcs (the old corollary
    is FALSE — counterexample in HANDOFF §27); F5 the T4 write-out.
  - **REFUTED — do NOT retry**: L-C4, A1<1, T2 steering, T3 margins,
    S*, (α′-a), SL-2R, SL-2R″, the forced-full corollary as argued,
    the π-escape count as written (certificates/counterexamples in
    `results/` and HANDOFF §§13–27).
  - **Empirical record**: 4,500+ exact validations, zero failures
    ever — incl. t3direct 1,647+240 direct IP decisions of the exact
    T3 statement, FINAL-CAP 360/360, thin-capped construction
    200/200, π-escape conclusion 76/76, t6pipe-family 1,800+.
  - **Process rules (thrice-earned)**: every cut-mass bound requires
    an explicit terminal-membership case table BEFORE being trusted;
    end-of-session derivations get external review before assembly
    claims; falsify-first on the m=1/ρ₂=e₃−1 regime and the loaded
    sets (`results/sstar-*.jsonl`, `results/astress-*.jsonl`);
    c4d-s1-33 is S*-feasible (orthogonal hardness — not loaded for
    this program). Ground rule 5 gates any resolution claim.
- **General conjecture**: open; no counterexample found by ~5,000
  whole-instance certifications + directed searches. Any counterexample
  must be nonplanar, non-series-parallel, k ≥ 3, non-chain demand tail,
  violation < d_min/3 (k=3).

## Read order for a fresh session

1. `solution/HANDOFF.md` §0 (executive summary) — current state,
   supersession guide, next actions
2. `solution/PROOF-K3.md` — the k=3 candidate proof; read the ROUND-3
   section at the end FIRST (it overrides the closing appendices)
3. `solution/THEOREM.md` — the solid published-grade results
   (A/B/C/D′/E/F; k=2 is proved)
4. `solution/LIT.md` — literature + review ledgers (novelty status)
5. `solution/NOTES-K3.md`, `solution/HANDOFF.md` §§1–27 — full history
   of the k=3 program (what was tried, refuted, superseded)
6. `solution/REPORT.md`, `solution/NOTES-H1.md`, `solution/NEXT.md` —
   older background
7. `solution/results/SUMMARY.md` — campaign tallies + results-file
   inventory

## Epistemic ground rules (these earned their place — follow them)

1. **Falsify before proving.** Every candidate lemma gets a computational
   falsifier (with an exact-arithmetic gatekeeper and a positive control)
   BEFORE proof investment. This killed five wrong lemmas cheaply.
2. **Exact arithmetic decides.** Float results are evidence; only
   `fractions.Fraction` verification (see `usflow.py` patterns) justifies
   words like "certificate" or "refuted".
3. **Label every claim**: proved / exact-certificate / numerical evidence
   / conjecture. Never claim novelty without a live literature search
   (lesson: Liu–Reis arXiv:2511.18546 was missed by the provided corpus).
4. **Test on the hard set first**: instance `c4d-s1-33` flows, the 33
   T3-failure flows, and long layered graphs (path enumeration hides
   them — that blind spot cost half a day).
5. **Never claim k=3 or the conjecture is resolved** without: end-to-end
   exact validation on thousands of instances + fresh literature check +
   flagging for external specialist review.

## Operational gotchas (hard-won)

- Use `highspy` directly (see `usflow._solve_milp_highspy`), NOT
  scipy's HiGHS wrapper (errors at tolerance boundaries).
- HiGHS `objective_bound` acts as a cutoff: "infeasible" can mean
  "nothing beats the cutoff" — only treat as infeasible if the model is
  not provably always-feasible (see comments in `bigadv.py`).
- RNG-replay of instances must reproduce EVERY rng call of the original
  generator loop, including `shuffle` consumption (see `a1adv.py` fix).
- TU box-flow feasibility needs only LP, not MILP (integrality free).
- Regressions before trusting any changed code:
  `cd solution/code && python3 verify_appendix.py && python3
  test_controls.py && python3 test_k2_theorem.py 3 40 && python3
  test_k3_bound.py 2 40`.
- Long-running sweeps: background bash + monitor; wall budgets always.

## Environment

Python 3.13, numpy/scipy/networkx/highspy/pypdf installed. 12-core
Apple M4 Pro, 48 GB. Parallel driver pattern: `solution/code/pcampaign.py`.
MILP/GPU note: branch-and-bound is CPU; MPS/GPU does not help.
