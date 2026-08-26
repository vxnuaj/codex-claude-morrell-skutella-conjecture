# Literature ledger

Purpose: every novelty-relevant claim in proofs/Msverify/EstablishedBounds/Proof.md is checked against
this ledger. Each entry states verification status. Rule: nothing enters
as "verified" without direct inspection (arXiv abstract or PDF); agent
sweep outputs are "reported" until verified.

## Sweep 2026-07-23 (external search agent: Grok 5; cross-checked items marked)

### Verified directly (initial fetch 2026-07-23; items 4--5 updated 2026-07-24)

#### Verified directly (arXiv fetch, 2026-07-23)

The nested historical heading is retained for the zero-loss migration
record; the parent heading records the later direct-source updates.

1. **Liu–Reis, arXiv:2511.18546** (ITCS 2026). Weighted chairman
   assignment / prefix discrepancy; confirms MS Conjecture 1 on the
   parallel-prefix graph family with bound (1 - 1/(2m-2))d_max.
   [Already in corpus; verified in prior session.]
2. **Almoghrabi–Skutella–Warode, arXiv:2412.05182** (IPCO 2025; Math.
   Prog. 2026). Two-sided strict ±d_max for ALL multiflows on
   series-parallel digraphs. [Already in corpus (one of the five
   reference papers). Consequence already integrated: any counterexample
   must be non-series-parallel.]
3. **Swamy–Traub–Vargas Koch–Zenklusen, arXiv:2510.21287** (SOSA 2026).
   MS two-sided conjecture ⟹ Goemans cost conjecture with 2·d_max
   violation. [Already in corpus.]
4. **Debgupta–Morell–Skutella, "Unsplittable Transshipments",
   arXiv:2602.07230; ICALP 2026, DOI
   10.4230/LIPIcs.ICALP.2026.74.** Direct PDF inspection completed
   2026-07-24. Theorem 3 gives an upper routing
   \(y^+_a<x_a+d_{\max}\); Theorem 6 gives a generally different lower
   routing \(y^-_a>x_a-d_{\max}\). These are separate one-sided
   theorems, not one simultaneous two-sided routing; the paper explicitly
   leaves that question open. Remark 5 refines the upper error to the
   minimum of the maximum supply and maximum demand. No overlap with
   Theorems A/B/C/D'/E/F.
   [Local PDF](../references/debgupta-morell-skutella-unsplittable-transshipments.pdf);
   [exact extraction](../proofs/Msverify/ExternalInputs/Proof.md#e11-unsplittable-transshipment-one-sided-theorems).
5. **Alemán-Espinosa–Kumar, arXiv:2505.13635** (May 2025). Direct PDF
   theorem inspection completed 2026-07-24: outerplanar undirected
   multicommodity; Theorem 3.1 gives
   \((2\alpha_{\rm RL}+1)d_{\max}\), hence \((18/5)d_{\max}\) from the
   cited ring-loading bound. This remains true but is superseded by item
   8 below. [Local PDF](../references/aleman-espinosa-kumar-outerplanar.pdf).

### Reported by sweep, not independently verified

- No 2025–2026 resolution (full or fixed-k) of Conjecture 1 anywhere;
  no k=2/k=3 claims; no residual-rounding / divisibility-chain-tail
  additive bounds; no Hoffman/grid-rounding approaches; no citations of
  Liu–Reis yet; no relevant theses/seminar claims (Skutella, Zenklusen,
  Traub, Olver, Morell pages). Ganian–Rocton–Unterberger (param.
  complexity) irrelevant to additive bounds.

### Impact on proofs/Msverify/EstablishedBounds/Proof.md novelty claims (as of this sweep)

Theorems A (k=2), B (chain tail), C/D' (additive), E (splice
equivalence), F (dichotomy) remain unclaimed in all sources found.
Standing caveat in proofs/Msverify/EstablishedBounds/Proof.md remark 1 unchanged: novelty is relative to
the reviewed corpus; specialist priority check still required before any
public claim.

## Sweep 2026-07-23b (external search agent: GPT 5.5) — reconciled

### Verified directly (2026-07-23; item 8 added 2026-07-24)

#### Verified directly (2026-07-23)

The nested historical heading is retained for the zero-loss migration
record; the parent heading records the 2026-07-24 addition.

6. **Traub–Vargas Koch–Zenklusen, "Single-source unsplittable flows in
   planar and bounded-genus graphs", Math. Programming, DOI
   10.1007/s10107-026-02365-x, published 2026-07-22.** Journal version
   of arXiv:2308.02651 (= the SODA 2024 planar paper already in our
   corpus), extended to bounded genus (reported: O(g^2 log g)·d_max,
   cost-preserving planar within 2·d_max). Existence + planar ±d_max
   verified via Springer listing & arXiv. Freshest possible confirmation
   that the general conjecture is open (reported: intro says so; the
   openness statement itself is behind the paywall — high confidence,
   not eyeballed).
7. **Morell, PhD thesis, TU Berlin 2025** (depositonce
   5fc68eb8-...). Verified via repository abstract: consolidates DGG
   one-sided (short proof), one-sided lower, and exact two-sided bounds
   "when demands are integer multiples of each other" — i.e., only the
   classical full-divisibility case. No chain-tail, fixed-k, or additive
   theorem in the abstract.
8. **Alemán Espinosa–Schlomberg, "Pinning on Tight Cuts: Improved
   Algorithm and Bounds for Unsplittable Multicommodity Flows in
   Outerplanar Graphs", arXiv:2606.04456; ICALP 2026, DOI
   10.4230/LIPIcs.ICALP.2026.11.** Direct PDF inspection completed
   2026-07-24. Theorem 1 gives additive capacity violation
   \(2d_{\max}\) for arbitrary demand graphs on undirected outerplanar
   supply graphs whenever the instance is feasible (equivalently, it
   satisfies the cut condition). Theorem 2 gives a lower bound of
   \((4/3-\varepsilon)d_{\max}\). This supersedes item 5's
   \(18d_{\max}/5\) upper bound. It concerns undirected multicommodity
   congestion, not approximation to a prescribed directed arc-load
   vector.
   [Local PDF](../references/aleman-espinosa-schlomberg-pinning-tight-cuts.pdf);
   [exact extraction](../proofs/Msverify/ExternalInputs/Proof.md#e12-outerplanar-cut-condition-congestion-bounds).

### Reported by sweep, not independently verified

- **Unsplittable Flow Cut Gap in Undirected Graphs** (Alemán
  Espinosa–Kumar–Poremba–Shepherd, SODA 2026): 2·d_max congestion under
  planarity condition, 1.5·d_max lower bound; undirected, adjacent.
- **Uncrossed Multiflows** (Chekuri–Naves–Poremba–Shepherd,
  arXiv:2511.00254): planar congestion-2 + d_max; adjacent.
- **Liu–Reis citation count**: GPT 5.5 found exactly one citing paper
  (Mendoza-Cadena–Merino–Nielsen–Schewior, ICALP 2026, perpetual
  scheduling — cites only, imports nothing). Grok 5 reported zero.
  DISCREPANCY resolved in favor of GPT 5.5 (more specific), unverified.
- **Seminar signals**: TU Berlin 2026-06-02 two-commodity
  cut-sufficiency talk (multiflow literature, NOT the k=2 conjecture);
  Olver talk 2026-04-24 "Unsplittable transshipment" (no manuscript).
- **Social-media claim (July 2026, LinkedIn)**: purported counterexample
  to the Goemans COST conjecture. Unverified, no preprint found by the
  sweep. NOTE: the cost conjecture is already exactly refuted in this
  project's problem statement (Appendix instance; verify_appendix.py:
  min cost 60 > 58 = c(x)) — a public cost-counterexample claim is
  consistent with known facts and does NOT touch Conjecture 1.

### Inter-sweep discrepancies and resolutions

#### Inter-sweep discrepancies (both agents fallible)

This historical heading is retained; the items below now include their
direct-source resolutions.

1. Transshipments lower bound: **resolved by direct PDF inspection on
   2026-07-24.** Theorem 6 does give a separate lower routing
   \(y^-_a>x_a-d_{\max}\), while Theorem 3 gives an upper routing
   \(y^+_a<x_a+d_{\max}\). The paper does not assert that these routings
   coincide; simultaneous two-sided transshipment rounding remains open.
2. Liu–Reis citations: 0 vs 1 — see above.

### Impact after the reconciled sweeps

#### Impact after both sweeps (position unchanged, confidence higher)

This historical heading is retained; the updated text below records the
later corrections without erasing the earlier audit checkpoint.

- Conjecture 1 open in general and for every fixed k ≥ 2 as of
  2026-07-22 (journal-dated evidence).
- Frontier: exact ±d_max on series-parallel digraphs (all k, multiflow)
  and planar single-source DAGs (+ genus extension). Our counterexample
  constraints (nonplanar, non-series-parallel) already reflect this.
- Theorems A/B/C/D'/E and corrected F′, together with the
  Hoffman/grid/(α′-a) program: still absent from the indexed literature
  per both sweeps (absence claims remain "reported"). This is a novelty
  record only; F′ is a conditional per-arc theorem and does not prove
  universal coupled feasibility.
- Methodological note (GPT 5.5): the series-parallel paper's local
  invariant "≤ 2 commodities fractionally interacting per component" is
  the closest published relative of a commodity-count reduction —
  echoes our two-commodity (e₁,e₂)-stage structure in the k=3 program;
  worth reading arXiv:2412.05182's decomposition when designing the
  general-k bridge.

### Pending

- If outreach is approved later: eyeball the planar journal intro's
  openness sentence and verify the Liu–Reis citing paper.


## Internal review ledger (proof of k=3)

- 2026-07-23 round 1 (GPT 5.5, via user): corrections to REPORT-era
  claims — adopted earlier (see HANDOFF).
- 2026-07-23 round 2 (GPT 5.5, via user): review of archive/failed-proof-attempts/PROOF-K3.md.
  Verdict: substantially correct; all six objections verified
  internally and integrated (HANDOFF §14). Key: Hoffman single-cap
  proofs repaired (sharper results); T3 restated non-circularly;
  honest open-theorem status restored. This ledger entry exists so no
  future session trusts pre-round-2 versions of thin-cap/L2.
- 2026-07-23 round 3 (external, via user): review of archive/failed-proof-attempts/PROOF-K3.md's
  closing sections. Five findings, ALL VERIFIED AND ACCEPTED:
  pi-escape count broken (terminal-placement assumption); historical
  excursion bound underived and now retired as unformulated K46;
  forced-full corollary FALSE (counterexample
  s->u->t2, S={s,t2}); T4 unwritten; FINAL-CAP m>=2 sketch-grade.
  Integrated: archive/failed-proof-attempts/PROOF-K3.md round-3 section (OVERRIDES its closing
  appendices), HANDOFF SS27 + SS0, CLAUDE.md. k=3 status: candidate
  proof, NOT proved. Do not trust the closing appendices of
  archive/failed-proof-attempts/PROOF-K3.md without the round-3 overrides.

- 2026-07-23 round 4 (internal fresh-context agent + external GPT-5.5,
  independently, on REVIEW-PACKET-2): CONCORDANT verdicts. V1Q2 SOUND,
  CAP-M1 SOUND (both channels). S2X: both found the SAME per-arc
  telescope error independently (internal witness d=(5,5,3), p1=1,
  p2=7/10, z=0: x=17/2 vs claimed 10; external scalar witness
  c=1, rho=0.4). Internal review went further: (i) the B=0/B=3
  "closed" cases inherit the hole; (ii) s∈S mixed-terminal B∈{1,2}
  cases were never addressed; (iii) graph-free aggregate inequalities
  PROVABLY cannot close the s∉S gap (+1-surplus abstract shapes
  exist), while 280k ordered-sequence LPs with DAG prefix constraints
  all come back infeasible — the missing S2X ingredient is an
  ORDERING/BACKWARD-MASS lemma, not more per-arc algebra. Also: the
  k=0 delegation in V1Q2/CAP-M1 is unnecessary (self-resolves), and
  thin arcs have n0lo = 0 even at m=1 (AL8(c) was needlessly weak).
  Channel calibration: the internal channel independently caught the
  external channel's error — both channels validated.

- 2026-07-23 round 5 (external GPT-5.5 on REVIEW-PACKET-3): substrate
  PRE/BUF/GAP proved (GAP strengthened: positive-part GAP+, INTERVAL,
  and s∈S PREFIX forms); MASTER/CORE/C12/corner-kill/B1-B3 proved,
  with CORE→CORE+/CORE++ and C12→C12+ material strengthenings and a
  thin-exit-admitting B1 kill (U ≥ 3n₃+1). THREE corrections adopted:
  (1) REL not reviewable from the packet (correspondence details
  omitted — packet supplement required before REL counts as
  externally reviewed); (2) "t1-A never helps" is a COEFFICIENT fact
  only — NOT a deletion rule for minimal violators (structural
  overreach caught); (3) ε-margin LP falsifiers should be upgraded to
  maximized-margin/exact certificates. NEW OBJECTS verified and
  adopted: the exact 14-slot near-miss (all global algebra + tight
  count, killed only by ordered refill: needs 8 exits, has 7) — the
  sharpest model of the remaining obstruction; an exact scalar-vs-
  classwise separation certificate (scalar telescoping PROVABLY
  insufficient); and DUAL-CHARGE — a composition-sensitive buffer
  dual (per-gap weight vectors, knapsack support functions, variation
  penalty) that is rigorous, strictly contains all prior GAP forms,
  and is the designated assembly tool. Internal packet-3 review still
  in flight at entry time (three-channel comparison pending).

- 2026-07-23 round 6 (internal fresh-context, REVIEW-PACKET-3; ~3.7M
  LPs): CONCORDANT with round 5 on everything overlapping, plus new
  findings. Verdicts: PRE/BUF/GAP SOUND; Item A SOUND (all 8 s∈S
  placements, no dropped terms); Item B SOUND (perturbations die;
  margins collapse to −1/3 near the mixed zone). NEW: (1) REL has a
  REAL t=0 entering-slot gap as stated in the packet (t≥1-only
  entries; real cuts can have ñlo=0 entering-support arcs) — note the
  ACTUAL falsifier (om2.py) already modeled these as ferry slots; the
  packet statement omitted them; t0-removal reduction partially
  proved, 607k t0-added LPs empirically benign; (2) the model
  statement must include per-exit commodity caps (X³≤c) or CORE is
  conditional; (3) t3-B and t≥4 entries are IMPOSSIBLE (proved) —
  T_A ≤ 3N_A legitimized; (4) MASTER′/CORE′ proved for s∉S: all-B
  and ρ₁≥3ρ₂ now dead on BOTH placements; (5) the z-cancellation in
  the family-1 kill must stay symbolic (early z≤c plugging fails at
  ρ₁=ρ₂); (6) DISCOVERY: an asymptotically-tight extremal family
  (margin law eps*(g) = −6/(29g+18) → 0⁻, machine-exact to g=40,
  123-slot instances) ⟹ NO proof with uniform per-slot margin can
  exist — the entire margin is the shared strictness of the exit-class
  caps; only exactly-telescoping potentials can close the assembly;
  (7) scalar insufficiency PROVED (second independent exact
  certificate; strengthened to all bounded-slack window schemes);
  (8) the two-ledger group system (m12,m3 with concave-envelope
  branch cuts + exit m3≤c): every row a proved graph fact, NEVER
  separated from the full model in 450k paired comparisons (margins
  IDENTICAL at ρ₁=ρ₂) — the internal channel's verified charging
  frame, to be reconciled with round-5's DUAL-CHARGE.
  Three-channel state: both reviews independently strengthened CORE,
  both proved scalar insufficiency with different certificates, both
  proposed composition-sensitive charging; each caught a distinct
  real defect (round 5: t1-A deletion overreach; round 6: t0/REL gap,
  exit-cap omission, symbolic-cancellation trap).

- 2026-07-23 round 7 (internal fresh-context; session-5 material:
  MANUSCRIPT §16, §15 addendum, §17/§17.1). Verdicts: §15 addendum
  (deficit-1 refutation via nu3-ferry) SOUND — full independent hand
  recomputation of the chain, trunk ñlo=3 (x'=1945/144, ℓ=287/144),
  per-vertex conservation, classes, v0=2, bound-consistency, and the
  ν-reformulation's exactness; reruns concur. §17/§17.1 (rule
  certificate) SOUND as computation — rows match the two-ledger frame
  (a true relaxation of D16.1; reviewer re-derived the concave
  envelope), Farkas logic correct, 1,144/1,144 reproduced, baseline
  certificate hand-summed (λᵀb=−132), LP cross-checks non-vacuous.
  DEFECTS FOUND & FIXED same session: (1) Theorem REL's hypothesis
  named the proved-feasible CAP-M1 system — VACUOUS as stated;
  restated for S2X (proof verbatim, reviewer-checked); (2) §16
  "stated in FULL"/corollary PC1d clause withdrawn — D16.1 cannot
  express the PC1d profile (a*, d₂ mid bound, z-flags); PC1d
  correspondence was open at round 7 (Q1.3; closed in session 6);
  (3) §17.1/NEXT "no search left"
  overclaim corrected — rule covers only the s∉S placement, and the
  two-ledger frame's general sufficiency is still the round-6
  CONJECTURE; (4) thread necessity qualified to the extremal regime
  ρ₁=ρ₂ (at ρ₁>ρ₂ a threadless variant certifies — reviewer
  verified); dual_verify docstring sign fixed; dual_extract
  parameterized so the three-point claim is reproducible (rerun
  confirms law match at (12,11,11) and the certificates at
  (12,11,6),(5,4,2)). Seven review rounds, 7/7 caught something
  real. Same-session postscript: the deficit-3 OM hunt (4.76M LPs)
  found 26 deficit-3 configurations at (9,9,5) all-terminals-inside
  and incorrectly inferred that no constant deficit bound exists.
  The 2026-07-24 deficit audit rationalized and flow-realized one hit,
  exactly refuting only the uniform bound \(v_0\le2\). The absolute
  constant question remains open; the live replacement target is the
  per-cut relief-capacity bound (docs/ROADMAP.md Q2).

- 2026-07-23 round 8 (internal adversarial review requested by user;
  MANUSCRIPT §§17.2–§17.4; full artifact
  `audits/2026-07-23/reviews/REVIEW-S17-ROUND8.md`).  Verdict: NOT SOUND AS WRITTEN;
  three exact local refutations, each separated from Lemma OM:
  (1) Proposition T1's RHS was correct but its iff omitted C3
  (no exit between first exit and first ferry); exact word
  `E3A X2 X2 E2B E3A` leaves a −ρ₂ column while satisfying old
  C1/C2/(★).  (2) S4's all-d₂ T2′ proof is false: four E1A tail
  anchors give exact RHS +736 at (12,11,11); the conclusion was
  repaired and proved with best anchor modes (counterexample then
  has RHS −276).  (3) the split-cost iff is false for incremental
  threads; exact law is
  R_split−R_one=cρ₂(1−g), with a word changing +5→−10 at g=2 while
  the old test predicts no benefit.  Further overclaims fixed:
  N3in≥N3−1 withdrawn; many-in-span-t3 localization demoted to
  heuristic; T1/T3 removed from the literal single-window family.
  Reproved on paper: P4, repaired S4, explicit master-span columns
  and RHS, CORE′ boundary implication, and disjoint multi-thread
  columns (internally audited; pending external review).
  Reproduction: review harness found 0 mismatches for the corrected
  identities (18,175 T1 cases; 19,400 P4; 38,800 S4; 80,505 master
  spans; 8,015 broken-box controls).  Length-6 gate reproduced
  179,729 words ×4, zero uncovered.  The pre-review length-7 gate
  contradicted the manuscript: 4 uncovered pairs, all exactly
  certified once the omitted master-span template is supplied.
  `master_weights_all` added; the repaired full length-7 run checked
  1,582,030 violating words at four parameter points with zero
  uncovered.  This is exact finite computational evidence, not a
  general proof.  At the end of round 8 the Coverage Theorem remained
  Open; session 6 later closed it at paper level.  No effect on PC2 or
  the conjecture.

- 2026-07-23 round 9 / session 6 (internal fresh audit of Q1;
  `proofs/Msverify/K3/Q1/reviews/InternalAudit.md`).  The review reconstructed the exact
  statements, full-model-to-grouped implications, certificate
  columns/RHS, max-plus inductions, and every source/terminal
  placement for the new all-length proofs in `proofs/Msverify/K3/Q1/S2X.md` and
  `proofs/Msverify/K3/Q1/PC1D.md`.  It found one expository omission—the strict
  difference \(1-\alpha\) was absent from a list although used
  correctly in the transition—and no substantive mathematical error.
  Status: S2X-q1, residual PC1(d), and Lemma OM/Q1 are proved on paper
  (internally audited; pending external specialist review).  Stronger
  exact gates subsequently passed: PC1d exact certificate
  reconstruction through length 5, 455,350 cases, and the independent
  state recurrence through length 6, 2,594,685 cases, both with zero
  failures.  These are computational evidence, not proof.  Q2 remains
  open; no \(m=1,q=1\), \(k=3\), or conjecture resolution follows.

- 2026-07-25 exact Lean correspondence audit. The arbitrary-length
  S2X-q1 and PC1(d) proofs were translated through literal Hoffman
  witnesses, ordered retention/compression, terminal placement closure,
  cut sufficiency, and integral carrier existence. The public theorem
  `K3.Q1.lemmaOM` proves their exact conjunction with zero `sorry`.
  No substantive gap was found; external specialist review remains
  pending. The finite campaigns retain evidence-only status, and Q2,
  \(k=3\), and the general conjecture remain open.
