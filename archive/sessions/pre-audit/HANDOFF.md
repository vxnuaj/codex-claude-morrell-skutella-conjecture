# HANDOFF: complete context for continuing this work

## §-1. AUDIT SUPERSESSION (2026-07-23, after §0): read `audit/README.md` FIRST

The AUDITOR.md audit (`solution/audit/`, deliverables A–H) re-checked
every claim below independently. Where it disagrees with §0–§27, the
audit governs. Deltas vs §0: F1 (FINAL-CAP m≥2) is CLOSED by an audit
derivation (pending external review; falsify-first passed, 1,110 flows);
the m=1 FINAL-CAP chains re-verified correct; the lower-side theorem
as stated was false for q=1 and is repaired via units-of-n(3); the
"equivalence k=3 ⟺ native no-gap" is only proved one-way (no-gap ⟹
k=3); L1/L1′ had an s∈S hole (repaired, Lemma U); new open gaps: G3
(thin-cap m=1, s∉S, ρ2>c/2), G5 (Z-lemma s∉S); blocking-cut structure
downgraded to sketch; per-cut triple-capacity partially proved (q≥3
two-fat-exits uncovered). The open frontier is restated precisely as
Conjecture JS (`audit/OPEN-THEOREM.md`) with faces F2/F4/F5/F3; next
actions are `audit/TARGETS.md` T1–T5 (T1 = forced-full feasibility
falsifier+proof; smallest open case m=1, q=1).

## §0. EXECUTIVE SUMMARY (2026-07-23, end of the 24-hour k=3 session) — READ THIS FIRST

Sections §1–§27 below are a chronological log; many states are
SUPERSEDED by later ones. This summary is authoritative.

### Status in one paragraph

Theorems A/B/C/D'/E/F (incl. **k=2 of Conjecture 1 — proved**) stand as
before (`THEOREM.md`). For **k=3**: a complete CANDIDATE proof exists in
`PROOF-K3.md`, built and thrice-externally-reviewed during 2026-07-23;
**it is NOT a proof yet** — review round 3 (see the round-3 section at
the END of PROOF-K3.md, which OVERRIDES the optimistic labels in its
closing appendices) broke three of the final links and two were never
written. The general conjecture remains open; no counterexample by
~5,000 certifications.

### What is SOLID for k=3 (proved + survived review)

sufficiency theorem (raw thresholds form); lower-side theorem;
two-path selection lemma + automatic forced arcs; L1 (m>=2), L1'
(m=1 absorption); corrected single-cap Hoffman analysis; units-of-n
theorem; subtraction theorem; acyclicity shield (ALL-terminals-outside
form only); ultrathin identity (n_hi = 0 iff x < rho2); fractional
witness theorem; equivalence k=3 <=> native no-gap of the T3 system;
per-cut capacity + mass lemmas; nlo < x/c on support; m=1 FINAL-CAP
contradiction chains (checkable grade, pending line-by-line re-check).

### The open frontier: F1–F5 (all conclusions empirically perfect; proofs open)

- F1: FINAL-CAP at proof level for m>=2 — full signed Hoffman analysis
  with an explicit terminal-membership case table.
- F2: pi-escape with correct per-case crossing demands; the
  t1,t2-inside-U* case is THE hard case (terminal-placement trap hit
  three times this session — see process rules).
- F3: the excursion/backward-mass cut bound (asserted, never derived).
- F4: T1 closure at forced-full arcs — the old forced-full corollary
  is FALSE (counterexample: s->u->t2, S={s,t2}: exit then re-entry,
  no cycle). Needs a new argument.
- F5: the T4 discretionary-avoidance write-out (mixed-cut count).

### REFUTED — never retry (certificates/counterexamples on file)

L-C4; A1<1; T2 hard steering; T3 margin box; S*; (alpha'-a); SL-2R;
SL-2R''; forced-full corollary as argued; pi-escape count as written.
Also dead: single-commodity local search (NOTES-H1), TDI/pure-matrix
routes for no-gap (above-native gap witnesses exist:
results/t3gap-s972.jsonl — preserved as control set).

### Process rules (each one paid for)

1. Every cut-mass bound REQUIRES an explicit terminal-membership case
   table before being trusted (3 failures from skipping this).
2. End-of-session derivations get external review before any
   assembly-level claim (2 wrong "proofs" caught by review, both
   repaired into stronger theorems).
3. Falsify-first: m=1 & rho2 = e3-1 regime and the loaded sets
   (results/sstar-*.jsonl, results/astress-*.jsonl) BEFORE proving.
   c4d-s1-33 is S*-feasible — orthogonal hardness, not loaded here.
4. Exact arithmetic decides; ground rule 5 gates resolution claims.

### Empirical record (all exact arithmetic; zero failures ever)

t3direct: 1,647 small + 240 long-graph direct IP decisions of the
exact T3 statement; FINAL-CAP feasibility 360/360; thin-capped
construction 200/200; pi-escape conclusion (t3 in U*) 76/76;
t6pipe-family constructions 1,800+ (incl. pocket/pocket2/pocket3
adversaries); t3gap: native system never gaps (160+ scans);
t3vert: 79% of native LP vertices path-integral; t7edf deterministic
rule 99.4% single-pass. Key corpora persist as exact path weights in
results/*.jsonl (no RNG-replay fragility).

### Code map (new this session, in code/; all import-clean)

- sstar.py — exact S* tester (Hoffman enumeration + LP cross-check,
  controls PASS); the S*-infeasible loaded corpus generator
- sl2.py / sl2long.py — SL-2 falsifier family (small + long graphs)
- alpha.py / alphastress.py / fatcut.py / tightcut.py — (alpha'-a)
  program + stress + cut census (historical; alpha'-a refuted)
- escalate1.py — refutation-flow escalation (exact final-good checks)
- t6pipe.py — construction pipeline (grade A/B/F; 810+ all-A)
- pocket.py / pocket2.py / pocket3.py — targeted adversaries
  (funnels, double funnels, forced-excursion J*-flows)
- t3direct.py / t3dlong.py — decision-grade MILP for the exact T3
  statement (witnesses exact-verified incl. final-goodness)
- t3gap.py — LP/IP threshold-gap prober; t3vert.py — vertex
  integrality prober; t7edf.py — deterministic EDF-shaped rule
- liu-reis paper: references/liu-reis-2511.18546.pdf (EDF/telescoping
  architecture; port blueprint in PROOF-K3.md Appendix B)

### Next actions, in order

1. Fresh session (or external specialist): attack F1–F5 one at a
   time; write the terminal-membership case tables FIRST; falsify
   each sub-claim per process rule 3; route every new derivation
   through the external review channel before assembly.
2. Re-verify the m=1 FINAL-CAP chains line-by-line (currently the
   most likely salvageable major piece).
3. After F1–F5 close: re-run the full validation protocol, fresh
   literature sweep (see LIT.md; Skutella group is actively
   publishing), and only then any claim — per ground rule 5.
4. THEOREM.md (A–F, k=2) is self-contained and ready for specialist
   priority-check whenever the user chooses (their call; §6).

*(Historical log follows. §8→§27 supersede earlier optimistic
sections progressively; when in doubt, this §0 and PROOF-K3.md's
round-3 section govern.)*


*Written 2026-07-23 at the end of two intensive sessions. Everything a
fresh session needs. Companion to the root `CLAUDE.md` (operational
rules); this file carries the narrative, the exact technical state, and
the next actions in priority order.*

## 0. The mission and its current one-line status

Mission: prove or disprove Morell–Skutella Conjecture 1
(`../morell-skutella-prompt.md`). Status: **conjecture open in general;
k ≤ 2 proved (new result); k = 3 reduced to one explicit coupled
feasibility statement (S\*\*) with a proved dichotomy structure behind it
and an unbeaten constructive algorithm implementing it.** No
counterexample found by any instrument; the evidence strongly favors the
conjecture being true.

## 1. What happened, in order (two days compressed)

**Act I (2026-07-22).** Read all five reference papers (verbatim
extraction of MS Theorem 4/Cor 4/Prop 2 — verified directly from PDF).
Built exact-arithmetic verification + a MILP adversary that certifies
whole instances (max over ALL fractional flows of min over routings of
worst violation). Verified the prompt's Appendix exactly. Proved
Theorems A/B/C/D′ via bottom-up demand rounding + riding residuals
(k=2 done; chain-tails done; Σdᵢ−d₍₂₎ additive bound; k=3 within
d_min/3). Ran ~4,700 adversary runs: 3,837 numerical holds-certificates,
0 counterexample candidates ever, max adversary value exactly 0 (tight
instances only). Campaign infrastructure: parallel driver, positive
controls, exact upgrades of flagship worst cases.

**Act II (2026-07-22 night).** First-principles program: Theorem E
(Conjecture 1 ⟺ statement about ordered splice-closed path systems —
all graph theory removed). Local-search program: proved the reduction
"strict local minima good ⟹ Conjecture 1", then REFUTED the hypothesis
on long layered graphs with margin-strict certificates (h1lp3.py; 28
certs, all still conjecture-satisfiable). Conclusion: single-commodity
descent cannot prove the conjecture; coordination essential. Built the
enumeration-free adversary (bigadv.py) for long graphs (the
path-enumeration blind spot); no counterexample there either.

**External review (2026-07-23).** A GPT-5.5 referee report was
scrutinized: ~10 corrections adopted (additive-bound overclaim, wrong
demand-tail table row, barycenter-not-convexity cost explanation,
terminology qualifications, Theorem E positioning vs Hoffman abstract
networks, Route A/B plan fixes). Critically, its strict-vs-weak
local-min objection was settled EXPERIMENTALLY in our favor after first
finding my original evidence insufficient (check_strictness.py: old
certs were weak-only; h1lp3.py then produced genuinely strict ones).

**The k=3 program (2026-07-23).** Executed `NEXT.md`:
- E1 gate: H-k3 ("some rounding-good routing is final-good") survived
  2,200 adversarial MILP runs, 0 refutations (detector proven by a
  planted-failure control at shrunken budget).
- Lemma ladder calibrated by exact certificates:
  L-C4 (all rounding-good routings final-good): FALSE (1,677 certs).
  A1 < 1 (every mixture has an undamaged member): FALSE (5 certs on
  instance c4d-s1-33 — the canonical hard case, demands (5,3,2)).
  L-HULL (x′ in conv of doubly-good loads): perfect record everywhere.
- Damage-set analysis re-derived rigorously (NOTES-K3.md): damage needs
  a sharing pattern + near-extremal divisible deviation + p-imbalance.
- T-series on the MS4 peel-and-round tree: T0/T1 (tree always reaches a
  final-good leaf): PASS universally (450 instances + hard flows).
  T2 (hard steering): FALSE. T3 (margin box): FALSE (~5%, at d1≈d2).
- **Theorem F (Dichotomy Lemma) PROVED** (in THEOREM.md): per-arc
  necessity conditions for damage in the tree; the safe stage-A window
  [ℓ(a)−e₃, e₃−w(a)] has width 2e₃−(ρ₂−ρ₁) > e₃ so always contains a
  grid offset; level-2 version for the joint (α,β) offsets. Corollary:
  an arc is constrained only when x′ is within w/ℓ of the grid, and then
  toward the NEAREST grid point.
- T6: the level-1 constrained rounding is feasible on ~80% of flows —
  each such flow is fully settled by Theorem F alone.
- (♠) inequality PROVED: any infeasibility of a window-rounding system
  requires a cut whose forced-margin mass exceeds the grid spacing.
- S* (single-shot e₂-window rounding with a P₃ shift): **FALSE** — 230
  exact counterexamples. Consequence (important): no window-only
  statement can close k=3; the peel/sharing structure carries
  irreducible load on ~19% of flows.
- t5rule.py: the deterministic algorithm (soft-steered roundings +
  exhaustive peel pair) — **unbeaten: 3,041/3,041**, including 8/8
  canonical hard flows and 33/33 margin-impossible flows.

## 2. The exact remaining statement (S\*\*)

> **S\*\*.** For every k=3 instance in the open regime (d₁≥d₂≥d₃,
> d₃∤d₂, floor chain e₃|e₂|e₁) and every fractional flow, there exist an
> e₂-integral flow g for demands (e₁@t₁, e₂@t₂), an s→t₃ path P₃, and
> peels P₂ (from g), P₁ (from g − e₂1_{P₂}) such that every arc
> violating its Theorem-F window is neutralized by its sharing pattern
> (upper-violating arcs not in P₁∩P₂; lower-violating arcs covered by
> P₂; or the exact per-arc h-level inequalities of Theorem F hold).

S\*\* ⟹ H-k3 ⟹ **Conjecture 1 for k = 3** (first commodity-count case
beyond k=2; also the most credible bridge to general k, since the
mechanism is not k-specific).

## 3. The proof plan for S\*\* (assets in NOTES-K3.md)

Geometric picture: *round where the windows allow; route the peels
around the cuts where they don't.*
1. By Theorem F + (♠): the window-rounding can only fail across cuts
   carrying > grid-worth of forced margin; margins are ρ₂-sized and tied
   to p₁, p₂ (arcs with large w carry almost no commodity-1/2 flow;
   ℓ-margins sum against commodity-2's cut-crossing mass).
2. Those (♠)-cuts are therefore few, thin in commodity-1/2 flow, and
   localized; the peels P₁, P₂ have routing freedom exactly where the
   commodities have flow. Show: P₂ can cover the lower-violating arcs
   and avoid pairing with P₁ on upper-violating arcs across each
   (♠)-cut. (This resembles the k=2 cover/avoid analysis from Act I —
   heavy arcs form chains, Propositions E/F in THEOREM.md may help.)
3. Watch the known danger: damage correlation along comparable chains
   (referee's warning, twice validated) — argue per (♠)-cut with
   entry/exit events, not per-arc.
4. Fallbacks if S\*\* resists: adaptive chain choice (vary q per
   instance — Corollary D′ machinery); port Liu–Reis's weighted
   chairman technique (arXiv:2511.18546 — coordinated assignment
   argument, beats d_max on prefix graphs); or target the ≤2-paths
   sign-matrix subcase first.

**Test protocol for any S\*\* sub-lemma (mandatory):** run its falsifier
against (a) the c4d-s1-33 flows, (b) the 33 T3-failure flows (regenerate:
seed 13 stream, see inline code pattern in session logs / t5rule.py
t3fail comments), (c) T6-infeasible flows (seed 17 stream), (d) fresh
corpus. Only then attempt proof. Five lemmas died this way in hours
each; that is the intended workflow, not a failure mode.

## 4. Code map (all in `code/`, all working)

| tool | role |
|---|---|
| `usflow.py` | core: instances, exact Fraction checks, MILP adversary, `_solve_milp_highspy` |
| `e1.py` | H-k3 adversarial falsifier (E1 gate; passed) + chain builders `make_chain`, `sort_commodities` |
| `c4direct.py` | L-C4 refuter; source of the 1,677 damaged-member certificates |
| `a0.py`/`a0adv.py`/`a1adv.py` | mixture LPs: min-expected-damage, adversarial flows, max-damaged-weight |
| `t1tree.py` | MS4 tree descent (grid_round, peel_path); T0/T1 |
| `t5rule.py` | THE candidate algorithm (unbeaten); `hard` mode = canonical hard flows |
| `bigadv.py` | enumeration-free adversary for long graphs (counterexample hunting) |
| `descend*.py`, `h1lp*.py`, `check_strictness.py`, `holes.py` | Act II local-search program |
| `campaign.py`/`pcampaign.py`/`pretry.py`/`tally.py` | Act I campaign machinery |
| `verify_appendix.py`, `test_*.py`, `exact_upgrade.py` | regressions — run before trusting changes |
| `verify_counterexample.py` | standalone exact checker for any claimed counterexample |

Results/logs: `results/` (JSONL per run; `SUMMARY.md` regenerable by
`tally.py`). Canonical hard instance: replay `c4d-s1-33` via
`a1adv.replay_c4d_instances` (RNG-faithful).

## 5. What NOT to redo

- Do not re-attempt: L-C4, "every mixture has undamaged member",
  hard steering (T2), window-margin lemmas (T3, S*) — all exactly
  refuted; certificates in `results/`.
- Do not build single-commodity local-search proofs (NOTES-H1.md).
- Do not trust path-enumeration searches to cover long graphs.
- Do not claim novelty/openness without a fresh literature search
  (check at least: Liu–Reis arXiv:2511.18546 follow-ups, Skutella group
  pages, "single-source unsplittable flow" on arXiv since Nov 2025).

## 6. Recommended external step (user-approved direction, pending)

The theorem note (THEOREM.md: A/B/C/D′/E/F) is self-contained and ready
for specialist eyes (e.g., Skutella's group, or Liu/Reis). Purposes:
priority check, correctness check, and possibly a fast close of S\*\* by
someone whose home terrain this is. The user has been advised of this;
whether/when to reach out is the user's call — ask before any external
communication.

## 7. Success criteria (from the problem statement)

A proof of k=3 does NOT resolve the prompt's task (the conjecture is for
all k) — it would be a major partial result. Full resolution =
general-k proof or an exact counterexample (which must be nonplanar,
non-series-parallel, k≥3, non-chain tail, violation < d_min/3 at k=3,
and would be verified by `verify_counterexample.py` in pure rationals).
Any claimed resolution must be independently checkable — that standard
is non-negotiable in this project.

## 8. UPDATE (2026-07-23c session): S** reduced to one counting lemma

Read `NOTES-K3.md` final section ("The S** capacity-repair program").
Summary: S* apparatus rebuilt as durable code (`sstar.py`, controls
PASS, historical 19% rate reproduced); the mixture-hard c4d-s1-33 flows
turn out S*-FEASIBLE (hardness axes orthogonal — loaded set for S** is
now the persisted S*-infeasible corpus); the SL-2 falsifier ladder
(SL-2 -> SL-2R -> SL-2R'', increasingly structured witnesses) survived
everything including 240 flows on long layered graphs; the repair
induction (P2) and the full safety algebra (P3) are DONE (window =>
safe in all sharing cases, all q; O-arcs with n <= 1 and singleton
sharing unconditionally safe). k=3 now rests on a single open counting
lemma:

  (alpha'-a): at every violated Hoffman cut of the window system,
  #(thin out-arcs) >= deficit.   [thin: x' - e3*1P3 < w(a), i.e.
  nhi = 0; empirically TIGHT (slack 0 occurs), 1,739/1,739 cuts pass,
  fat forced arcs present at 26% of cuts but never dominant]

Next actions in order: (1) attack (alpha'-a) via cut-crossing p-mass
conservation (per-arc identity in NOTES cannot separate thin from fat);
(2) formalize the peel-compatibility clause of SL-2R'' (unit-capacity
O-arcs => rerouting freedom); (3) keep the falsifier hierarchy as the
gate for every sub-claim; (4) write THEOREM.md entries for (P2)+(P3)
once (alpha'-a) lands, or earlier as conditional results.

## 9. CORRECTION to §8 (same day, after stress testing)

The counting lemma (alpha'-a) of §8 is REFUTED, along with SL-2R and
SL-2R'' — exact certificates in `results/astress-s511.jsonl` and the
astress-L files; the killing regime is m = e2/e3 = 1 with
rho2 = e3 - 1 (demands like (45,11,6), (16,15,8)), which the standard
DEMANDS list never generates. Falsify in that regime FIRST from now on.
Conjecture 1 is unharmed there (exhaustive exact checks pass; SL-2
witnesses are final-good routings).

The surviving statement — now the k=3 target — is plain **SL-2**
(NOTES-K3 final sections): hard lower windows, small repair set O on
the violated cuts, P1 cap P2 avoiding O, final-good. Record: ~2,100
flows, zero failures, all regimes. Open obligation: (gamma) — prove the
joint (g, P3, O, P2, P1) choice always exists. Facts banked toward it:
width-1 cuts never violated; width-2 violated cuts always admit a
pairing split; the danger configuration (g-support concentrated on one
arc of a wide violated cut with both peels forced through) has never
been produced by any falsifier — characterize or refute it next.

## 10. ENDGAME (2026-07-23c, final): read solution/PROOF-K3.md FIRST

k=3 is now a five-step constructive proof (P3 choice -> min-overflow
flow -> split step -> peel avoidance) with every component PROVED
except two: L1' (P3-consistency across tight sets, m=1 only; expected
routine uncrossing) and gamma2 (simultaneous peel-avoidance
connectivity; the one substantive lemma). Proved this session: L1
(m>=2), the per-cut m=1 inequality + funnel impossibility, L2
(forced-full-bridge safety, all cases), the split lemma (no full-value
arc in O cap P2), and the safety algebra. The construction is
implemented in code/t6pipe.py: 807/807 grade A in exact arithmetic
(204 loaded + 300 extreme + 300 standard + killing-regime flows),
zero grade B (slack never needed), zero F. Next session: prove gamma2
(blocking cuts need >= 2 forward P2-crossings — rule out via
p2-monotone P2 / uncrossing over the small set O), then L1', then
assemble PROOF-K3.md into THEOREM.md and run the full validation
protocol (thousands of instances, fresh literature check, external
review flag) BEFORE claiming k=3.

## 11. gamma2 PROVED; one lemma left (2026-07-23c, last update)

Read PROOF-K3.md (now in LaTeX). New this update: (1) the TWO-PATH
SELECTION LEMMA is proved (max-flow/min-cut; u = min(n,1) on O',
min(n,2) elsewhere; every cut has capacity >= 2), giving pairing
avoidance on O' outright, and the forced-arc rule holds automatically
for any decomposition pair; (2) the residual P3-interaction cases
({1,3},{2,3} at overflow arcs) were isolated exactly (Z-sets), the
single-crossing case is proved impossible, and with a lexicographic
overflow penalty the pipeline shows ZERO Z-activation on 810 flows;
(3) L1' is reduced to Menger form (P3 avoids B; per-set safe arcs
proved to exist). THE ONE REMAINING LEMMA for k=3: P3-SELECTION -- an
s-t3 path avoiding B and thin excursions. Then: assemble, re-validate
at scale, literature re-check, external review (ground rule 5).

## 12. T3 DISASSEMBLED (2026-07-23c, final update): assembly step only

PROOF-K3.md is the authoritative state. New PROVED this update:
ultrathin identity (n_hi = 0 iff x < rho2); per-cut triple-capacity
theorem (all deficient exit-multisets mass-eliminated; open regime
d2 > d3 is exactly what kills two-thin-exit cuts); blocking-cut
structure theorem (counterexample needs all-thin-overflow exits +
forced backward mass > k(1 - rho2/c)); CHAIN LEMMA (m=2 arcs pairwise
comparable, 2+2>3, with automatic inter-chain connectivity);
unblockability of x3-carrying fat arcs; distinct-arc counting (>=4
thin arcs at full-crossing forced cuts, >=3 at two-terminal cuts).
Lemma T3 is now an ASSEMBLY: a finite induction over blocking-cut
interactions, each individually excluded by the proved ingredients.
Targeted pocket falsifier (thin funnels + heavy pockets, adversarial
thin flows): 480/480 grade A over three seeds; total pipeline record
1,290+/1,290+ across all corpora and regimes, exact arithmetic.
NEXT SESSION: write the T3 assembly induction (the last formal text),
then the ground-rule-5 protocol: mass validation, literature re-check,
external review. Only then may "k=3 proved" be claimed.

## 13. T3 ASSEMBLY WRITTEN (2026-07-23c, closing update)

PROOF-K3.md now contains the full T3 assembly: the self-contained
raw-form sufficiency (i)-(iii); the lower-side theorem RE-PROVED
directly in the final architecture (three cases, full-value rule
load-bearing twice); the window/raw consistency identities (green +
pairing => raw threshold automatically, exact equalities); the
blocking case analysis with t1-or-t2-outside cases CLOSED
(distinct-arc counting + unblockability), and Case A reduced through
four proved rings (k>=2; J* >= q volume threshold; antichain mass
bound k > qm(1-rho2/c); exit-freeing exchange) to ONE sub-lemma:

  (T3-A) two-gap spanning: in the blocking configuration, some
  n-unit (or splice of units) spans two adjacent inside-support gaps
  in one excursion. Equivalently: forced all-unit excursion through
  thin overflow exits cannot coexist with graph-inside connectivity.

Falsification: pocket2.py (the EXACT Case-A double-funnel topology,
adversarial flows): 150/150 grade A. Total: 1,440+ flows, zero
failures, all exact. EVERYTHING else in the k=3 proof is written and
proved. Next session: prove T3-A (attack: splice the excursion units
along the outside transshipment; alternatively strengthen n's choice
with a spanning-preference objective and prove exchange-optimality),
then ground-rule-5 protocol before any claim.

## 14. REFEREE ROUND 2 INTEGRATED (2026-07-23c, closing)

A second GPT-5.5 review of PROOF-K3.md was substantially CORRECT and
has been fully integrated:
- ACCEPTED + FIXED: thin-cap and L2 Hoffman proofs were incomplete
  (nlo-inflow term omitted). Re-derived with the full condition via
  the master inequality (dagger); the corrected results are SHARPER:
  thin-arc forced flow <= 1 + 1[a in P3]; split-cap failure is
  IMPOSSIBLE except (m=1 and a in P3) or s-outside cuts; forced-bridge
  safety now argued by terminal membership, with excursion cases
  folded into the open lemma.
- ACCEPTED + FIXED: Case-A vertex-set/residual-subgraph error and the
  quantifier circularity (A depends on (Q,R)). Lemma T3 restated as
  the joint pattern-constrained selection (per-arc families depend
  only on (n,x) - non-circular).
- ACCEPTED + FIXED: single-exit argument corrected (only commodity-3
  mass need cross; x >= x3 >= d3 still suffices).
- ACCEPTED + FIXED: construction rewritten as two architectures
  (m>=2: undiscounted n then free P3; m=1: absorbed ntilde then joint
  decomposition); objectives now well-defined at optimization time.
- ACCEPTED: "everything else proved" was overclaiming; the honest
  status section now lists the single open theorem: the GLOBAL
  SELECTION step of Lemma T3 (rerouting/linkage face + no-forced-
  excursion face); the two-gap reduction is a proof PLAN, not a proof.
- NEW EVIDENCE: pocket3.py - hand-engineered Case-A flows with forced
  excursion volume (J* up to ~3q/4-scale gammas, 384 engineered
  configurations): 384/384 grade A. Total record now 1,800+ flows,
  zero failures, exact arithmetic.

State: one open theorem (global selection), formally stated without
circularity; all supporting structure proved with corrected proofs.
Next: prove the global selection theorem (augmenting-path/min-max
formulation over the pattern families is the designated route), then
ground-rule-5 protocol.

## 15. LEMMA T3 PINNED + EXCHANGE LEMMA FORMALIZED (final entry 2026-07-23c)

- code/t3direct.py: DECISION-GRADE test of Lemma T3 itself (MILP over
  (n,Q,R,pi) with (L),(i),(ii),(iii); witnesses exact-verified
  INCLUDING final-goodness, independently re-validating the
  sufficiency theorem each time). Record: 807/807 (204 loaded + 300
  extreme + 300 standard) + 3/3 killing-regime flows. T3 the
  STATEMENT is now anchored, independent of any construction.
- PROOF-K3.md: the joint class-capacitated formulation (u_I, u_II,
  J-caps; full-value automatic; beta-elimination justifies J=1 on all
  thin arcs) and the EXCHANGE LEMMA — the single open kernel:
  topological-order commitment preserving residual cut conditions.
  Induction on it = Lemma T3 = k=3. Base case proved (per-cut
  theorem); uncrossing for plain/J-caps is classical; the open work is
  the uncrossing WITH the n-primal (L)-coupling, where the mass lemmas
  enter.
NEXT SESSION = prove the Exchange Lemma. That is the entire remaining
task for k=3.

## 16. FINAL REDUCTION: k=3 <=> native no-gap (2026-07-23c, last)

PROVED tonight (one page, independently checkable): the FRACTIONAL
WITNESS THEOREM — (n,Q,R,pi) := (q p1 + p2, p1, p2, x3/e3) satisfies
every LP constraint of the T3 system, always (each row is a one-line
inequality; see PROOF-K3.md). Hence:

    Conjecture 1 for k=3  <=>  the T3 system has no LP/IP
    feasibility gap AT THE NATIVE THRESHOLDS.

Decisive experiment (t3gap.py): native system: NO gap ever (160/160
flows, both regimes; + 807/807 direct IP decisions). Inflated
thresholds (mu >= 3/2): 3 gap witnesses exist (results/t3gap-s972).
=> TDI/pure-matrix routes are DEAD; the no-gap proof must consume the
native mass relations (the witness's slack structure). Designated
final attack: vertex/iterative-rounding argument on the T3 polytope
driven by the witness slacks; the tightened-gap witnesses are the
control set (any proposed argument must break exactly above native).

Chain of established reductions (all in PROOF-K3.md, referee-hardened):
sufficiency theorem (raw form) + lower-side theorem + two-path lemma
+ corrected Hoffman analyses + per-cut capacity theorems + fractional
witness theorem. Single remaining statement: NATIVE NO-GAP. Everything
else about k=3 is proved.

## 17. VERTEX DIAGNOSIS + LOOP CLOSURE (2026-07-23, 04:45)

t3vert.py: 79% of native LP vertices are path-integral; fractional
cores are small (3-4 path-vars). A dumped fractional vertex shows the
fractionality is (L)-RHS-trivial (lower-window row with rational RHS
pins n fractionally; IP must ceil it) — i.e., the witness-LP, the
ceiled (nlo) system, the exchange lemma, and native no-gap are ONE
problem, now proved equivalent in all directions. The genuine cores
are the rare small path-splits. The open kernel is unchanged and is
now certified to be reformulation-invariant: further mechanical
reformulation cannot close it; it needs a new idea (rounding argument
consuming the native mass slacks on the small cores) or specialist
machinery. All large-scale validation continues in background
(t3d-s953: 200-instance extreme t3direct; t3gap-s973: 60-instance
extreme gap probe).

## 18. TERMINAL SESSION STATE (2026-07-23, ~05:00)

Final additions: t3dlong.py — direct Lemma-T3 decisions on LONG
layered graphs: 240/240 ok (enumeration-free). Subgraph-restriction
lemma (proved, small): for m>=2 the ceiled lower system is feasible
WITHIN supp(x1+x2) (L1's successor-closed argument restricts
verbatim). Reformulation-invariance certified: sequential-Menger <=>
ceiled system <=> exchange lemma <=> native no-gap <=>
core-resolution — all equivalences established; every route re-enters
the same kernel; vertex fractionality diagnosed as (L)-RHS-trivial +
rare small path-split cores.

CUMULATIVE VALIDATION LEDGER (all exact arithmetic, zero failures
ever): t3direct 1,407 + t3dlong 240 direct IP decisions; t6pipe-family
1,800+ construction runs incl. pocket/pocket2/pocket3 adversaries;
t3gap 280 threshold scans (native never gapped; 5 above-native gap
witnesses preserved as controls); t3vert 300 vertex draws (79%
path-integral, cores diagnosed).

WHAT IS PROVED (referee-hardened, in PROOF-K3.md): the sufficiency
theorem; lower-side theorem; consistency identities; two-path
selection lemma + automatic forced arcs; L1 (m>=2, + subgraph
restriction); L1' (m=1 absorption); corrected single-cap Hoffman
analysis; split lemma; ultrathin identity; per-cut triple-capacity
theorem; chain lemma; unblockability; distinct-arc counting;
blocking-cut structure theorem; FRACTIONAL WITNESS THEOREM; the
equivalence k=3 <=> native no-gap; TDI-impossibility (above-native
gaps exist).

WHAT REMAINS: one theorem — native no-gap / the exchange lemma — now
proved reformulation-invariant. It requires a genuinely new idea:
a rounding argument resolving small path-split cores using native
mass slacks, constrained to break exactly above native thresholds
(control witnesses preserved). Every tool, test set, and equivalence
needed to attack or to hand to a specialist is in this repo.

## 19. THE NEW IDEA FOUND: LIU-REIS EDF PORT (2026-07-23, ~05:20)

Read Liu-Reis at last (PDF now in references/liu-reis-2511.18546.pdf;
technique extracted via arXiv HTML): Earliest-Deadline greedy with a
FAILURE-BACKTRACKING TELESCOPING contradiction (Tijdeman-style; their
Lemmas 6/7/8, eps = 1/(2m-2)). This architecture needs NO per-step
invariant preservation and NO uncrossing — only per-interval mass
accounting at a hypothetical failure — which is exactly what this
project's proved mass lemmas provide. Full correspondence table and
the three port obligations: PROOF-K3.md Appendix B.

Falsify-first validation of the port's operational core (t7edf.py):
the deterministic witness-following rule with pattern-respect
(pi -> R -> Q sequential, exact Hoffman n-completion, NO search):
179/180 standard + 179/180 extreme (99.4%); both failures at the
n-stage = exactly the pinch their deadline-correction resolves.

STATE: the missing idea is identified, sourced, blueprinted, and
operationally validated. The k=3 finish = executing the three port
obligations (candidate-existence <- per-cut theorem; lower bound <-
lower-side theorem; telescoping contradiction <- crossing identities
+ mass lemmas at the backtrack interval). Everything needed is in
this repository.

## 20. UNITS-OF-N THEOREM: THE ARCHITECTURE COLLAPSE (2026-07-23, ~05:45)

Proved (PROOF-K3.md, three lines each): for ANY L1-feasible n and ANY
paths with 1_Q+1_R <= n: (1) at tight successor-closed sets n = nlo
arcwise on the entering boundary (crossing identity + n >= nlo) —
units enter tight sets heavily automatically; (2) the WHOLE class-A
Hoffman family holds identically (max(nlo, Q+R) <= n, sum = R(S));
(3) the n-completion is n itself (caps and full-value automatic).
CONSEQUENCE: the budget game, deadlines, class-B, and n-completion
feasibility (Appendix C's P1/P3 as stated) are VACUOUS. Lemma T3
reduces to T3-final: pure path selection (Q,R <= n; pi free/absorbed)
under the four raw x-threshold rows. Remaining terrain, entire:
(a) tight-set entry discipline vs T-rows (the q<=2, m=1, rho2>c/2,
single-heavy-arc corners); (b) the pi-interaction chains (Z-sets,
exit-freeing) — now WITHOUT any n-side constraints (n freely
reroutable above nlo; no windows, no overflow). The EDF/Liu-Reis
machinery remains relevant only if (a)/(b) need sequencing; they may
now fall to direct mass arguments. NEXT: attack T3-final's two
terrains; falsify-first any sub-claim on the corner regimes
((5,5,3)-type and single-heavy-arc tight sets FIRST).

## 21. PATCH (a) THREE SQUEEZES PROVED (2026-07-23, ~06:00)

Tight-entry discipline vs T1 (PROOF-K3.md): proved safe for c >= 2rho2
(squeeze 1: forced co-location => nlo >= 2 => x > 2c - rho2 >= d2);
proved safe for q >= 3 in the corner (squeeze 2: unique-service
structure caps other slots, nlo(a*) >= q => x > qc - rho2 > d2);
proved danger additionally requires rho1 < rho2 (squeeze 3: linear
subtraction). REMAINING UNPROVED CONTENT OF k=3, complete list:
(i) patch-(a) corner: m=1, q<=2, rho2>c/2, rho1<rho2, x in a window
of width < 2rho2 - c, forced-unique assignments — two named squeezes
queued (x3-term via the absorbed system at doubly-heavy entries;
reachability-pattern elimination);
(ii) patch (b): pi-interaction chains (Z-sets / exit-freeing), now
with n freely reroutable above nlo and NO window constraints.
Falsify-first mandatory on (5,3,2)/(5,5,3)/(7,5,3)-band demands with
rho1 < rho2 before proving any corner claim.

## 22. SUBTRACTION THEOREM: PATCH (a) COMPLETE (2026-07-23, ~06:20)

PROVED (PROOF-K3.md): the subtraction theorem — keeping x3 symbolic,
slot-inequality minus danger-assumption cancels exactly and leaves
rho1 < rho2 - c < 0 (or stronger): EVERY slot-entry co-location
danger (T1, T2, T3, T4 rows) is arithmetically impossible, all q, all
m. The corner is VACUOUS. Forced-full arcs: t2 outside the witness
cut (acyclicity) => x >= d2 => T1-safe. PATCH (a) IS FULLY PROVED.

REMAINING UNPROVED CONTENT OF k=3 (one item): patch (b)'s coverage
coupling — the three-path thin-cap max-flow (formulated in
PROOF-K3.md; min-cut verified by mass counts) produces (Q,R,pi) with
all thin/threshold co-locations excluded; it remains to prove its
(Q,R) extend to a unit-decomposition of some n >= nlo (the
(q-1)-unit coverage residual). Attack: L1-style ceiling count for the
residual system {n >= max(nlo, 1_Q+1_R), div = b} — note this is
NOT the old Hoffman wall: class-A is automatic (units-of-n theorem)
once n >= 1_Q+1_R exists; the question is that single system's
feasibility, i.e. sum over successor-closed S of
max-terms <= R(S) — Q,R enter tight sets via slots ONLY IF the
3-path flow is refined to respect slots at tight entries (slots are
non-thin, so cap-1-on-thin does not conflict; add slot-preference to
the 3-path caps and re-run the min-cut count). Falsify-first:
implement the 3-path+slot-preference flow and test on all corpora.

## 23. FINAL-CAP: THE LAST STATEMENT (2026-07-23, ~06:40)

The entire remaining content of k=3 is now ONE Hoffman feasibility
statement (PROOF-K3.md "final reduction"): n >= nlo, n <= 1 on thin
arcs, div = b(-absorbed). If it holds, the proof assembles end to end
via: units-of-n + subtraction theorem + bad-arcs-flow-free +
two-path lemma + forced-full corollary. Its supporting mass count is
sketched with the exact margin to verify (entering-nlo vs the
(rho1+rho2)/c surplus; acyclicity-shield bounds apply). NEXT ACTION,
falsify-first: test (FINAL-CAP) exactly on all corpora (Hoffman
enumeration, small graphs; min-cut, long graphs) — a one-hour job
with existing tooling (sstar.hoffman machinery + t7edf box checker);
then prove the count. If (FINAL-CAP) fails anywhere, its failure
cuts are the true final objects.

## 24. FINAL-CAP VERIFIED 360/360 (2026-07-23, ~06:50)

Exact Hoffman enumeration of (FINAL-CAP) on 180 standard + 180
extreme-regime flows: 100% feasible. THE COMPLETE STATE OF k=3:
every component proved (units-of-n, subtraction theorem, bad-arcs
-flow-free, two-path lemma, forced-full corollary, acyclicity shield,
L1/L1', lower-side theorem, sufficiency theorem) + ONE counting
inequality (FINAL-CAP's Hoffman margin: all-thin cuts have more thin
exits than b(S) + entering-nlo; mass count gives the q+2+(rho1+rho2)/c
surplus; the entering-nlo bound via acyclicity-shield machinery is
the single unproved line) — verified 360/360 exactly, sketch written,
one careful page from closure. Assemble + T4/T1 write-out + protocol
(mass validation, literature re-check, external review) = the k=3
paper.

## 25. (FINAL-CAP) DERIVED — SKELETON COMPLETE (2026-07-23, ~07:10)

The last line is derived (PROOF-K3.md): nlo < x/c per support arc
(via l <= rho2 p2), exact conservation, thin exits, demand identity;
contradictions: full unit (m=1, s in S), rho2 > c (m=1, s notin S,
via the rho1-extraction and p1-entering >= 1), m-scaled margins
(m >= 2, worst sub-case checked). ASSEMBLY CHAIN WRITTEN: FINAL-CAP
=> thin-capped n => T2/T3 vacuous => T1 via two-path lemma +
forced-full => T4 via subtraction + avoidance => sufficiency theorem
=> k=3. STATUS: skeleton complete; the derivation is FRESH AND
UNREVIEWED (tonight's thin-cap/L2 lesson applies with full force).
MANDATORY BEFORE ANY CLAIM: (1) numerical falsify-first of every
FINAL-CAP inequality (per-arc nlo < x/c; the s-notin-S chain; the
m>=2 margins) on all corpora + adversarial cuts; (2) write out the
T4 discretionary step; (3) referee round on the new derivations;
(4) ground-rule-5 protocol. Only then: "k=3 proved".

## 26. SKELETON COMPLETE IN ALL CASES (2026-07-23, ~07:40)

m=1: assembly COMPLETE (pi absorbed; thin-cap covers all three
units). m>=2: pi-escape lemma derived by FINAL-CAP-style counting
(free thin exits >= (q+2)(m-1)-(q+1) >= 1; reachability gives
simultaneity; T4 mixed-cut variant same shape). EVERY link of the
k=3 proof is now a written derivation in PROOF-K3.md. Remaining
before "proved": adversarial review of tonight's derivations
(FINAL-CAP chains, pi-escape/excursion bounds, T4 mixed count) +
ground-rule-5 protocol. Nothing else. The reviewer's checklist is
the file itself, top to bottom.

## 27. REVIEW ROUND 3: CLOSING SECTIONS PARTIALLY REFUTED (2026-07-23)

External review (verified internally point-by-point, all five findings
accepted): pi-escape BROKEN (terminal-placement error, third
occurrence of this trap); excursion bound NOT DERIVED; forced-full
corollary FALSE AS ARGUED (counterexample s->u->t2, S={s,t2}: exit
and re-entry with no cycle — acyclicity shield needs ALL terminals
outside); T4 unwritten; FINAL-CAP m>=2 sketch-grade. k=3 IS NOT
PROVED. Survivors: nlo < x/c inequality, m=1 FINAL-CAP chains
(pending re-verification), units-of-n, subtraction theorem, and all
round-2-hardened components. The corrected frontier is F1-F5 in
PROOF-K3.md's round-3 section. PROCESS RULE (now thrice-earned):
any cut-mass bound must come with an explicit terminal-membership
case table before being trusted; end-of-session derivations get
review before assembly-level claims.
