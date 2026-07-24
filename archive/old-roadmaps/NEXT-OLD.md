> **STATUS UPDATE (2026-07-23, end of session): this plan was EXECUTED.**

*(SUPERSESSION NOTE, 2026-07-23: this file is the historical k=3
program log. The S** program below was superseded by the T3/PROOF-K3
architecture; see HANDOFF.md §0 and PROOF-K3.md (round-3 section
governs). Refutation ledgers here remain valid.)*

> E1 passed (0 refutations / 2,200 runs); Route A evolved through the
> lemma ladder into Theorem F + the S\*\* statement. The live plan is now
> in [the pre-audit handoff](../sessions/pre-audit/HANDOFF.md) §2–3
> and [the K3 notes](../failed-proof-attempts/NOTES-K3.md).
> This file is kept for the original reasoning and the fallback routes
> (§4 fallbacks remain valid).

# Next target: exact k = 3 (written before execution, epistemics first)

*Status of this document: a plan. Nothing below is claimed as proved unless
explicitly labeled as already-proved elsewhere in this repo. Written
2026-07-23, to be executed after the long-graph sweep completes.*

## 1. Where k = 3 stands (proved, THEOREM.md)

Sort d1 ≥ d2 ≥ d3 > 0. If d3 | d2: Conjecture 1 holds (Theorem B). The
open content of k = 3 is therefore exactly: **d3 ∤ d2, close the residual
gap** — currently bounded by
min(d2 mod d3, d3 − d2/⌈d2/d3⌉) ≤ d_min/3 (Corollary D′).

Notation for below: chain e3 = d3, e2 = ⌊d2/d3⌋d3, e1 = ⌊d1/e2⌋e2;
residuals ρ1 = d1 − e1, ρ2 = d2 − e2; rounded flow x′ = Σ (e_i/d_i)x^i.
MS Theorem 4 gives a **convex combination** x′ = Σ_r λ_r y^r of
unsplittable flows for demands (e1, e2, e3), each within ±e1 of x′
(upper side refined by MS Corollary 4 to +max demand through the arc).

## 2. The damage-set analysis (rigorous, small; re-derive before use)

Riding the residuals on member r's paths (y(r) = y^r + ρ1·1_{P1} + ρ2·1_{P2}),
the deviation identity of Lemma 2 localizes all possible budget excess:

- **Upper side:** excess only on arcs in P1^r ∩ P2^r, of size ≤ ρ2
  (elsewhere Corollary 4's refinement + ρ-accounting closes to ≤ d1 or ≤ d2).
- **Lower side:** excess only on arcs a ∉ P2^r with x²_a > 0, of size
  ≤ ρ2·(x²_a/d2) − ρ1·(1 − (x¹_a/d1)·1[a ∉ P1^r]), and only when this
  quantity is positive. (Note: NOT simply "arcs avoided by both"; the
  precise inequality matters and must be re-derived carefully at execution
  time — this summary was written from working notes.)

So a member r of the mixture proves Conjecture 1 for (x, d) iff its two
damage sets are empty (or their excesses cancel against slack elsewhere in
the divisible bound, which the crude triangle-inequality accounting gives
away — a second source of recoverable slack).

## 3. The falsifiable core hypothesis

**H-k3.** *For every k=3 instance and fractional flow x, some routing that
satisfies the divisible bounds for (x′, e) also satisfies the d_max bounds
for (x, d).*

H-k3 ⟹ Conjecture 1 for k = 3 (immediately, since MS4 guarantees the
divisible-good set is nonempty). H-k3 is strictly stronger than needed
(the satisfying routing could lie outside the divisible-good set), so its
*failure* would not disprove the conjecture — only this route.

**Experiment E1 (run FIRST, before any proof investment).** Adversarial
falsification of H-k3 on small instances: enumerate the divisible-good set
R_dg(x) and ask a MILP for x maximizing the minimum final-bound violation
over R_dg(x). Reuses the Act-I adversary machinery with the option pruning
recomputed for the two-level bound structure; exhaustive check in exact
arithmetic for any candidate. Also re-run the E1 analogue restricted to
adversarial deep-hole flows from `results/holes.jsonl`.
- If a genuine H-k3 counterexample appears: record it (it constrains route
  A/B below and redirects to route C).
- Survival across ≥ a few thousand instances incl. the k3-frontier demand
  patterns: proceed to proof routes.

## 4. Proof routes, in order of attack

**Route A (averaging over the MS4 mixture).** Show the mixture must assign
positive weight to a damage-free member. Ingredients: (i) mixture marginals
are pinned — Σ_r λ_r y^r_a = x′_a exactly — so Markov-type bounds control
the λ-fraction of members sharing a given arc between commodities 1 and 2
(sharing forces y^r_a ≥ e1 + e2, so that fraction is ≤ x′_a/(e1+e2));
(ii) upper-side damage additionally requires y^r_a near its allowed max —
a second, independent Markov constraint; (iii) a union bound over dangerous arcs — with an important caveat
(referee-corrected): total demand caps only the *width* of the
dangerous-arc partial order (Proposition E bounds antichains), NOT its
length: a single high-flow path can carry arbitrarily many comparable
dangerous arcs, and damage events along such a chain are highly
correlated. A naive per-arc union bound therefore cannot close; Route A
must exploit that correlation — e.g., control damage along a comparable
chain by its entry/exit events rather than arc-by-arc.

**Route B (exchange within the divisible-good set).** OPEN PREMISE, to
be investigated, not assumed: whether the divisible-good routings
reachable by MS4's iterated-TU-rounding moves form a connected set under
suitable elementary exchanges, and whether such exchanges can eliminate
damage arcs without leaving the divisible-good region. If connectivity
fails, Route B falls back to analyzing only the component containing the
MS4 output. This is a
*coordinated* (multi-commodity) exchange — consistent with the Act-II
finding that the tested single-commodity descent schemes fail on long
graphs.

**Route C (adaptive chain, if A and B stall).** The chain (e1, e2, e3) was
chosen independently of x. Corollary D′ already shows optimizing the chain
base helps; the full version optimizes the chain *against x* (e.g., choose
q so that the dangerous-arc set is empty by construction). This turns the
remaining gap into a finite case analysis per instance; even a proof of
"for every (d, x) SOME chain in a fixed finite family works" resolves k=3.

**Fallbacks (independent of the above):**
1. Port Liu–Reis's weighted-chairman algorithm (arXiv:2511.18546) beyond
   prefix-structured graphs — it is a coordinated argument of exactly the
   kind Act II says is necessary, and it beats d_max by a margin on its
   class.
2. The coordinated-move lemma: mine the 141 certified stuck-configuration
   escapes (results/h1lp2-*.jsonl) for the invariant their escaping
   multi-commodity moves preserve.
3. Exact k = 3 restricted to ≤ 2 paths per commodity (the sign-matrix /
   linear-discrepancy formulation of REPORT §5), as a warm-up theorem.

## 5. Epistemic guardrails for execution

- E1 (falsification) strictly precedes proof investment in A/B; any lemma
  formulated during A/B gets its own falsifier before writing proofs.
- The damage-set inequalities of §2 must be re-derived from Lemma 2 at
  execution time, not trusted from this summary.
- Any claimed k=3 proof must be validated end-to-end in exact arithmetic
  (test_k3_bound.py pattern: verify the constructed routing on thousands of
  random instances), AND checked against a fresh literature search (the
  corpus lesson of 2026-07-22: novelty and openness claims are only as good
  as the last live search).
- Failure of every route is a publishable negative result only with
  certificates (as with H1); otherwise it is just fatigue.
