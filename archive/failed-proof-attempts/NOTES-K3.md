# k=3 program workspace (Route A groundwork)

*(SUPERSESSION NOTE, 2026-07-23: this file is the historical k=3
program log. The S** program below was superseded by the T3/PROOF-K3
architecture; see HANDOFF.md §0 and PROOF-K3.md (round-3 section
governs). Refutation ledgers here remain valid.)*


*Working notes, started 2026-07-23 during the E1 sweep. Everything here is
labeled. The damage-set derivation below is the guardrail-mandated
re-derivation from Lemma 2 (THEOREM.md); it CORRECTS AND SHARPENS the
summary that was in NEXT.md §2.*

## Setup

$d_1 \ge d_2 \ge d_3 > 0$; chain $e_3 \mid e_2 \mid e_1$ with $e_i \le d_i$;
residuals $\rho_i = d_i - e_i$ ($\rho_3 = 0$ for the floor chain;
$\rho_3 \ge 0$ for the q-opt chain). $x = \sum x^i$,
$x' = \sum (e_i/d_i) x^i$. For a routing $r = (P_1,P_2,P_3)$ write
$S(a) = \{i : a \in P_i\}$, $D_a = y^e_a - x'_a$ (divisible deviation),
$p_i(a) = x^i_a / d_i \in [0,1]$ (fractional presence).

**Exact identity (from Lemma 2's proof):**
$$y_a - x_a \;=\; D_a + \sum_i \rho_i\,\gamma_i(a), \qquad
\gamma_i(a) = \mathbf 1_{P_i}(a) - p_i(a).$$

Budget: $|y_a - x_a| \le d_1 = e_1 + \rho_1$.

Two routing families (keep distinct — they support different bounds):
- **(T4) plain divisible-good:** $|D_a| \le e_1$ both sides.
- **(C4) members of the MS Corollary-4 mixture:** lower $D_a \ge -e_1$,
  upper $D_a \le \max_{i \in S(a)} e_i$ (zero if $S(a) = \emptyset$).

## Damage sets, re-derived (rigorous, floor chain; $\rho_3 = 0$)

**Upper side.** $y_a - x_a = D_a + \rho_1\gamma_1 + \rho_2\gamma_2$, and
$\gamma_i \le 1 - p_i(a)$ when $i \in S(a)$, $\gamma_i = -p_i(a) \le 0$
otherwise. Worst case $D_a = e_1$ (T4/C4 with $1 \in S$):

- If $2 \notin S(a)$: $y - x \le e_1 + \rho_1(1-p_1) \le e_1 + \rho_1$. ✓ never damaged.
- If $\{1,2\} \subseteq S(a)$:
  $y - x \le e_1 + \rho_1(1-p_1) + \rho_2(1-p_2)$, so
  **excess $\le \rho_2(1 - p_2(a)) - \rho_1 p_1(a)$**, positive only when
  $$\rho_2\,(1 - p_2(a)) \;>\; \rho_1\, p_1(a). \tag{U}$$
- If $1 \notin S(a)$ (so under C4 $D_a \le e_2$):
  $y - x \le e_2 + \rho_2 = d_2 \le d_1$. ✓ never damaged (C4 members).
  Under T4 only: $D_a \le e_1$ gives possible excess
  $\rho_2(1-p_2) - \rho_1$ — weaker; another reason Route A should use C4.

**Lower side.** Worst case $D_a = -e_1$; only $i \notin S(a)$ contribute
negatively: $y - x \ge -e_1 - \sum_{i \notin S(a)} \rho_i p_i(a)$.
Excess $= \sum_{i \notin S(a), i \ge 2} \rho_i p_i(a) - \rho_1
(1 - p_1(a) \mathbf 1[1 \notin S(a)])$... case-split (floor chain):

- $1 \in S(a)$, $2 \notin S(a)$: excess $\le \rho_2 p_2(a) - \rho_1$,
  positive only when $p_2(a) > \rho_1/\rho_2$. **In particular: if
  $\rho_1 \ge \rho_2$ there is NO lower damage on any arc of $P_1$.**
- $1 \notin S(a)$, $2 \notin S(a)$: excess
  $\le \rho_2 p_2(a) - \rho_1(1 - p_1(a))$, positive only when
  $$\rho_2\, p_2(a) \;>\; \rho_1\,(1 - p_1(a)). \tag{L}$$
- $2 \in S(a)$: excess $\le -\rho_1(\cdot) \le 0$ ✓ never damaged.

**Three simultaneous requirements for any damage (the Route-A levers):**
1. a *sharing pattern*: $\{1,2\} \subseteq S(a)$ (upper) or
   $2 \notin S(a)$ (lower);
2. a *near-extremal divisible deviation*: $D_a$ within the residual gap of
   $\pm e_1$ (else the slack absorbs the excess — quantitatively, upper
   damage needs $D_a > e_1 - [\rho_2(1-p_2) - \rho_1 p_1]$);
3. a *p-imbalance*: (U) resp. (L), i.e. commodity 2's fractional presence
   must be low exactly where $P_2$ travels (upper) or high exactly where
   $P_2$ is absent (lower), relative to the ratio $\rho_1/\rho_2$.

Corollary of (U)+(L): all damage vanishes if $\rho_2 = 0$ (Theorem B) and
shrinks linearly in $\rho_2/\rho_1$; instances with $\rho_1 \ge \rho_2$
have no lower damage on $P_1$ and upper damage only where
$p_1(a) < \rho_2/\rho_1 \cdot (1 - p_2(a))$.

*(q-opt chain: same derivation with extra $\rho_3$ terms; upper damage can
additionally occur when $\{2,3\} \subseteq S(a)$ and $d_1 - d_2 < \rho_3$,
and C4's $1 \notin S$ case is no longer automatically safe. Route A should
first run on the floor chain, where the structure is cleanest.)*

## Route A target, restated with the levers

Over the C4 mixture $\{(\lambda_r, y^r)\}$ with
$\sum_r \lambda_r y^r = x'$ exactly:

- The marginal identity pins, for every arc,
  $\sum_r \lambda_r \mathbf 1[i \in S_r(a)] \cdot e_i \le x'_a$-type bounds
  (sharing is rare where $x'$ is small);
- damage requires the conjunction of levers 1–3, each of which is a
  $\lambda$-measure constraint;
- the open combinatorial risk (referee-corrected): damage events along a
  *comparable chain* of arcs are correlated; entry/exit-event accounting,
  not per-arc union bounds.

**Falsifiable sublemma to test before proving (A0):** in the C4 mixture,
is the expected number of damaged arcs per member bounded below 1 for all
(instance, x)? Testable on small instances by computing an MS4-style
mixture explicitly (via LP: find any convex combination of divisible-good
routings with barycenter $x'$ — a feasibility LP over enumerated
routings; its support serves as a stand-in for the constructive MS4
mixture, noting the caveat that MS4's specific mixture may differ).

## Findings so far (2026-07-23, labeled)

The lemma ladder, with the empirical verdict on each rung:

| statement | strength | verdict |
|---|---|---|
| **L-C4**: every C4-good routing is final-good | strongest | **FALSE** — 1,677 exactly-verified counterexamples (`c4direct.py`); damaged members are abundant |
| **L-A0-0**: $x'$ lies in the convex hull of the loads of *doubly-good* (C4-good ∧ final-good) routings | middle | surviving: min expected damage $= 0.000$ on 3,000 random flows AND on all MILP-adversarial flows tested (`a0.py`, `a0adv.py`) |
| **H-k3**: some T4-good routing is final-good | weakest sufficient (⟹ k=3) | **E1 gate PASSED (final)**: 2,200 adversarial runs (1,100 instances × 2 chains), 2,082 survives, 118 solver-limited, **0 refutations**; detector validated by positive control (`e1.py`) |

Interpretation: the direct route is dead (L-C4), but the mixture
*mechanism* is real — the barycenter constraint always leaves room to
avoid every damaged member. The proof target is H-k3 (or L-A0-0, whose LP
formulation is what the evidence actually tests); the proof must explain
why the marginal identity $\sum_r \lambda_r y^e_r = x'$ is incompatible
with all-members-damaged. The three levers (sharing, near-extremal $D$,
p-imbalance) each give a Markov-type weight bound; the 1,677 damaged-member
certificates are the dataset for checking any proposed counting argument
before proving it.

## The pinch inequalities (first proof-phase pass; rigorous but partial)

Fix an arc $a$ and a valid mixture $\lambda$. Let
$W_a = \{r : \{1,2\} \subseteq S_r(a)\}$ with weight $\mu_a$, and
$W_a^{dmg} \subseteq W_a$ the members upper-damaged at $a$, weight
$\mu_a^d$. Write $w(a) = \rho_2(1-p_2(a)) - \rho_1 p_1(a)$ (damage
requires $w(a) > 0$; the damage window is $D^r_a \in (e_1 - w(a),\, e_1]$).

**(P1)** Members of $W_a$ carry $y^e_r(a) \ge e_1 + e_2$, so the barycenter
identity gives $\mu_a \le x'_a / (e_1 + e_2)$; in particular $W_a \ne
\emptyset$ forces $x'_a \ge e_2$ (via the C4 ceiling).

**(P2)** Damaged members carry $y^e_r(a) > x'_a + e_1 - w(a)$, so
$x'_a \ge \mu_a^d\,(x'_a + e_1 - w(a))$, i.e.
$$\mu_a^d \;\le\; \frac{x'_a}{x'_a + e_1 - w(a)} \;<\; 1
\qquad (w(a) \le \rho_2 < e_3 \le e_1).$$

**(Q)** The mixture's commodity-wise presence
$q_i(a) = \sum_r \lambda_r \mathbf 1[i \in S_r(a)]$ satisfies the
aggregate identity $\sum_i e_i q_i(a) = \sum_i e_i p_i(a)$ arc-wise
(commodity-wise equality can FAIL — MS Fig. 2), and each $q_i$ is itself
a feasible unit $s$–$t_i$ flow (the mixture's commodity-$i$ path marginal).
Upper damage at $a$ contributes to $q_1(a)$ and $q_2(a)$ simultaneously,
while condition (U) forces $p_1(a) < (\rho_2/\rho_1)(1 - p_2(a))$ there:
damage lives exactly where the mixture's presence must exceed the flow's
presence — the tension a full proof must quantify.

**The identified obstacle (matches the referee's warning):** (P2) is a
per-arc cap and cannot be union-bounded over arcs (caps don't sum below 1;
damaged arcs on a common path are correlated). The missing piece is a
*charging scheme*: assign each damaged member to a structure whose total
mixture weight is conserved — candidates: the first damaged arc along
$P_1$ (charging against the unit flow $q_1$), or entry/exit events of the
damage window along comparable chains.

**Next falsifiable step (before more proving): the measurement harness.**
Over the A0 mixtures and the 1,677 damaged-member certificates, empirically
measure $(\mu_a, \mu_a^d, x'_a, w(a), q_i, p_i)$ and test candidate
charging inequalities (e.g. "$\sum_{a \in \text{first-damage antichain}}
\mu_a^d \le q_1$-flow value") against data before attempting proofs.

## A1: the quantified proof target (measured 2026-07-23)

$A1(x) := \max\{\sum_{r\,\text{damaged}} \lambda_r\}$ over valid mixtures
(C4-good members, barycenter $x'$). If $A1 < 1$ then every valid mixture —
in particular MS4's — contains an undamaged member: H-k3, hence k=3.

Measured: over 150 instances × 2 flows (floor chain), worst
$A1 = 0.826 < 1$; damaged members NEVER spanned $x'$ (0 of 300).
So the charging lemma has an explicit quantitative form:

> **Target lemma (k=3):** for every instance in the open regime and every
> fractional flow, the C4-good *damaged* members satisfy
> $\max_\lambda \sum_{dmg} \lambda_r \le 1 - \delta$ for some
> $\delta > 0$ (empirically $\delta \ge 0.17$ on the corpus; conjecturally
> an explicit function of $\rho_1, \rho_2, e_i$).

Proof ingredients available: (P1), (P2), (Q), and the three damage levers.
Still needed: the charging scheme over correlated damaged arcs (per-arc
caps don't sum), and the A1 measurement at *adversarial* flows (only
random flows measured so far — the standing caveat of this whole program).

## Final refinement of the target (2026-07-23, end of session)

A1 at damage-optimized certificate flows: worst $A1 = 1.0$ — on instance
`c4d-s1-33` (demands $(5,3,2)$, chain $(4,2,2)$), five flows admit
all-damaged mixtures. **The "every valid mixture contains an undamaged
member" strengthening is FALSE.** However at those same flows: undamaged
members exist in bulk (e.g. 131 of 422), and the A0-hull LP still returns
min expected damage $= 0$.

**The surviving ladder (final form):**

| statement | verdict |
|---|---|
| L-C4 (all C4-good members final-good) | FALSE (1,677 certs) |
| A1 < 1 (every mixture has an undamaged member) | FALSE (5 certs, c4d-s1-33) |
| **L-HULL: $x'\in\mathrm{conv}\{y^e_r : r$ C4-good AND final-good$\}$** | **perfect record, incl. at all hard flows** |
| H-k3 (some doubly-good routing exists) | implied by L-HULL; perfect record (1,500+ adversarial instances) |

**L-HULL is the theorem to prove.** Its shape is significant: it says the
MS4 convex-combination property *survives intersection with the final
bounds* — a self-strengthening of MS Theorem 4 on the rounded instance.
Since MS4's own proof is an induction (peel the smallest commodity, apply
TU integrality, recurse), the natural proof attempt is: **carry
final-goodness through MS4's induction as an invariant** — i.e., show the
iterated rounding can always be steered so that every member it produces
respects the original (unrounded) bounds. If that induction closes, k=3
follows; and because the induction is structural rather than k-specific,
it is also the most credible bridge to general k.

Next session: (1) A1/E1-mode adversarial sweep completion for the record;
(2) attempt the L-HULL induction, testing each inductive invariant against
the c4d-s1-33 hard flows (the new canonical hard case) before proving.

## The T-series: probing the L-HULL induction (2026-07-23, late)

Testing the "carry final-goodness through MS4's peel-and-round induction"
plan, falsify-first. The decomposition tree: round $x'$ to an
$e_3$-integral flow in its grid box → peel $P_3$ → round to
$e_2$-integral → peel $P_2$ → round to $e_1$-integral $= e_1 \cdot P_1$.
Budget fact (rigorous, from grid alignment): stage moves at any arc are
bounded by $e_3$ (strict), $e_2 - e_3$, $e_1 - e_2$ respectively; peels
cancel exactly in the deviation identity.

| test | statement | verdict |
|---|---|---|
| **T0** | strictly-C4 doubly-good routings exist (necessary for tree-reachability) | pass, 450 instances + all hard flows |
| **T1** | the tree reaches a final-good leaf | **pass everywhere** — 450-instance corpus (0 failures) and every hard flow (first random descent sufficed) |
| **T2** | crude steering: stage-A can round down on ALL of $A_U$ and up on ALL of $A_L$ simultaneously | **FALSE** (526/750 infeasible) — full direction-forcing is too strong; conservation resists |
| **T3** | margin lemma: a routing exists with $y^e$ in the $w$-tightened box (per-arc margins, ignoring sharing structure) | **FALSE** on ~5% of flows — concentrated at $d_1 \approx d_2$ (e.g. $(3,3,2)$, $(5,5,3)$); there the $S$-dependent slack (big $D_a$ is harmless when $2 \notin S(a)$) is genuinely needed |

**Rigorous fragment banked:** if stage A rounds down at arc $a$, then $a$
is upper-safe in EVERY leaf below (since later up-moves total
$\le e_1 - e_3 < e_1 - w(a)$, as $w(a) \le \rho_2 < e_3$); symmetrically
up ⟹ lower-safe. This is a per-arc safety switch — T2 only shows it
cannot be thrown everywhere at once, not that it is useless.

**Where this leaves the proof:** the empirical truth is exactly
"the tree always contains a final-good leaf" (T1), and both
structure-blind sufficient conditions are false (T2, T3). The proof must
therefore couple the rounding choices with the peel choices — use the
stage-A safety switch on the arcs where conservation permits it, and
discharge the remaining danger arcs via the sharing structure (a danger
arc is harmless unless $P_1$ and $P_2$ both cross it — and the peels
decide that). Next session's concrete attack: a two-commodity
alternating argument at the $(e_1, e_2)$ stage — choose $P_2$ and the
final rounding jointly so that $P_1 \cap P_2$ avoids the unswitchable
$A_U$ arcs; the c4d-s1-33 flows and the 33 T3-failure flows are the
loaded test set.

## T5: the candidate ALGORITHM (end state of the E2E push, 2026-07-23)

`t5rule.py` — fully deterministic pipeline:
1. danger weights $w(a), \ell(a)$ from $x$ (upper/lower windows);
2. stage-A rounding = box-grid flow minimizing
   $\sum_a (w(a)-\ell(a))\, z_a$ (SOFT steering: pushes down on
   upper-danger, up on lower-danger, as far as conservation allows —
   the feasible relaxation of the infeasible hard steering T2);
3. peel $P_3$ (damage-irrelevant in the floor chain; up to 6 retries);
4. stage-B rounding with the same steering objective;
5. exhaustive final stage: all $(P_2, P_1)$ support-path pairs (with the
   forced-arc condition: arcs at full value $e_1$ must lie on $P_1$),
   first final-good pair wins.

**Validation record (this session): unbeaten.**
- canonical hard flows (`c4d-s1-33`): 8/8
- T3-failure flows (margins provably insufficient there — the rule must
  exploit sharing structure): 33/33
- smoke corpus: 180/180; **full-scale sweep: 3,000/3,000** (1,000
  instances × 3 flows, zero failures).

**What remains for exact k=3 — the single obligation:** prove the rule
(or any rule) always succeeds. Precise shape: show that below the
soft-steered $(z, g)$, some support-path pair $(P_2, P_1)$ satisfies the
three damage conditions. Available ingredients: the stage-A safety
switch (arcs steered down are upper-safe below, up are lower-safe,
unconditionally); the exact deviation identity
$D_a = \sigma_a + e_1\mathbf 1_{P_1}(a) - h_a$ with
$\sigma = g + e_3\mathbf 1_{P_3} - x'$, $|\sigma| < e_2$; and the
characterization that $P_1$ ranges over ALL support paths of
$h = g - e_2\mathbf 1_{P_2}$. The residual danger arcs (steered the
wrong way by conservation) must be dodged by the peel pair — the exact
two-commodity cover/avoid structure that the ancient k=2 analysis (R1/R2,
session start) exhibited, now with quantified slack. That is the lemma;
everything else is assembled.

## S*: the final statement in its cleanest form (derived at session end)

The tree is a vehicle only; Theorem F's necessity analysis needs just
$h = g - e_2\mathbf 1_{P_2}$ $e_2$-integral and the full-value/forced-arc
facts. Hence the single-shot sufficient statement:

> **S\*.** There exist an $e_2$-integral flow $g$ for demands
> $(e_1@t_1, e_2@t_2)$ and an $s$–$t_3$ path $P_3$ such that
> $G = g + e_3\mathbf 1_{P_3}$ satisfies, on every arc,
> $$G_a - x'_a \;\in\; [\,\ell(a) - e_2,\; e_2 - w(a)\,].$$

If S\* holds, then **every** completion (any $P_2$ peelable from $g$, any
$P_1$ in the support of the remainder) is final-good — no coordination
needed downstream — so S\* ⟹ H-k3 ⟹ Conjecture 1 for $k=3$.

Per-arc, S\* is guaranteed by the (e₂-scale) dichotomy: at least one
$e_2$-grid neighbor of $x'_a$ lies in the window (width
$2e_2 - (\rho_2-\rho_1) > e_2$; forced arcs are exactly those with
$e_2$-fractional part below $w(a)$ [round down] or above $e_2 - \ell(a)$
[round up]). What is OPEN is only the conservation coupling: Hoffman
feasibility of the forced rounding. The precise potential obstruction,
isolated by the cut analysis: a cut $S$ with
$\sum_{a \in D^+(S)} w(a) + \sum_{a \in U^-(S)} \ell(a) > e_2$
(many near-grid forced arcs across one cut). The p-mass structure fights
this ($w \approx \rho_2$ forces $p_1, p_2 \approx 0$ — arcs carrying
almost nothing — and $\ell$-sums over cuts are bounded via commodity-2's
crossing mass), and the $P_3$ term plus level-2 slack provide rescue
channels; the deterministic algorithm exploiting exactly these never
failed (3,041/3,041). Completing the cut-configuration case analysis —
or finding a Hoffman-violating configuration that defeats every rescue —
is THE remaining task for exact $k=3$.

## S* refuted; S** is the true remaining statement (final, 2026-07-23)

Exact test of S\* (per-$P_3$ TU box-flow LP, integrality free by total
unimodularity): **S\* is FALSE** — 230 of 1,200 flows admit no
$(g, P_3)$ meeting the windows on all arcs, nearly the same set where
level-1 fails (T6). Yet the full algorithm remains unbeaten on those
flows. Conclusion (now forced by data, not speculation): window-only
sufficient conditions worst-case away the sharing pattern, and on ~19%
of flows that slack is genuinely needed. The correct final statement is:

> **S\*\*.** For every instance/flow in the open regime there exist
> $(g, P_3)$ and peels $(P_2, P_1)$ such that every window-violating arc
> is neutralized by its sharing pattern: upper-violating arcs are not in
> $P_1 \cap P_2$; lower-violating arcs have $2 \in S(a)$ (or meet the
> weaker $h$-level inequalities of Theorem F's exact conditions).

S\*\* ⟺ H-k3 (up to the exact per-arc conditions), and S\*\* is
precisely what `t5rule.py` searches; its record stands at 3,041/3,041.

Cut-analysis assets for the S\*\* proof (rigorous, this session):
infeasibility of any window-rounding system requires a cut with
forced-margin mass $> $ grid (inequality (♠), derived via Hoffman);
margins are $\rho_2$-sized and tied to $p_1, p_2$; the violating cuts
are therefore few and carry little commodity-1/2 flow — the peels can
be routed relative to those cuts. That geometric picture — round where
possible, peel around the (♠)-cuts where not — is the proof to write.

**Ledger of killed lemmas (all with exact certificates): L-C4, A1<1,
T2 steering, T3 margins, S\*.** Five wrong precise statements eliminated
at a total cost of hours; the surviving statement S\*\* has survived
everything, including adversarial attack on every component.

## E1 design soundness (recorded)

The E1 MILP's divisible-escape option requires clearing $e_1$ by a margin
$\kappa > 0$; this only under-approximates escapes, so it cannot
manufacture false refutations; every candidate passes an exact rational
verifier (weak inequalities) before "refuted" is recorded. Positive
control (budget shrunk to $0.5\,d_1$): 11/11 planted failures detected
and exactly verified. Survival at full budget is evidence, not a
certificate.

## The S** capacity-repair program (session 2026-07-23c) — S** reduced to one counting lemma

*All apparatus rebuilt as durable code this session: `sstar.py` (exact S*
tester: Hoffman-cut enumeration in exact arithmetic + float-LP cross-check,
controls PASS), `sl2.py` (SL-2 falsifier family), `alpha.py` (repair-count
checker), `sl2long.py` (long-layered-graph campaign, enumeration-free),
`fatcut.py` (cut-composition measurement). The previously-inline S* test
was never persisted; it is now, and reproduces the historical rate
(18.1% infeasible, was ~19%).*

### New structural facts (all exact-arithmetic, corpus sizes noted)

1. **The canonical mixture-hard flows (c4d-s1-33) are S*-FEASIBLE (8/8).**
   Mixture-hardness (A1 = 1) and window-hardness (S* infeasibility) are
   orthogonal axes. The loaded test set for S** work is the S*-infeasible
   corpus, NOT c4d-s1-33.
2. **(♠)-cut deficits are tiny: mean 1.02, max 2** over 1,739 violated
   cuts (204 S*-infeasible flows, every P3, every violated subset,
   exhaustive 2^V enumeration).
3. **SL-2 ladder — every rung SURVIVED adversarial falsification:**
   - SL-2 (hard lower windows; upper violations only on arcs where P1,P2
     do not pair; final-good): 204/204 loaded + 300/300 fresh.
   - SL-2R (+ violating arcs carry n_a <= 1 g-unit, so pairing is
     structurally impossible): 204/204 + 300/300 + 300/300 q=1 stress.
   - SL-2R'' (+ P3 never pairs with P1/P2 on violating arcs, so every
     O-arc's sharing pattern is a singleton or empty): 204/204 + 240/240
     LONG LAYERED graphs (12-30 layers; enumeration-free MILP).
   Min-|O| witnesses: |O| mean 1.09, max 3 (small), max 9 (long).
4. **(alpha'-a) per-cut repair counting NEVER fails**: at every violated
   cut, #(thin out-arcs) >= deficit. Worst slack = 0 (TIGHT). Verified
   exhaustively on all 1,739 small-graph cuts and at every min-cut of
   every repair loop on long graphs (0 failures, up to 22 raises/flow).
   Thin := out-arc with x' - e3*1P3 < w(a)  (nhi = 0; bottom grid cell).
5. **Fat forced arcs DO occur at violated cuts** (458/1,739 have fat
   forced-down out-arcs, 578 have forced-up in-arcs) yet never push
   deficit past the thin count. The law is global, not per-arc.

### The reduction (proved this session, modulo writing up)

**(P2) Repair induction — DONE.** If every violated cut of the window
system has >= deficit(S) thin out-arcs (this is (alpha'-a)), then raising
nhi: 0 -> 1 on one thin arc of the current minimal violated cut at a time
preserves the invariant "#unraised-thin(S) >= current-deficit(S) for all
violated S" (raising a reduces deficit and unraised-count of exactly the
cuts it crosses, by 1 each) and strictly decreases total deficit, hence
terminates in a feasible repaired system. No Hall-type condition needed.

**(P3) Safety algebra — DONE (to be written up).** For any valid
(g, P3, P2, P1) from the repaired system (conservation, e2-integrality,
peels with the forced-arc rule):
- Hard lower windows imply NO lower damage anywhere, all q (uses
  h <= e1 - e2 off P1 via the forced-arc rule; at repaired arcs h <= 1
  unit and q = 1 full-value arcs are forced onto P1).
- Upper safety at window-satisfying arcs holds in ALL FOUR sharing cases
  (exact thresholds: A: sigma <= h - wtilde; B: sigma <= h + rho1 p1 +
  rho2 p2; C: sigma <= h + e1 + rho1(1+p1) - rho2(1-p2); D: ~always).
  The q=1/case-C worry dissolves: when w > 0 the threshold exceeds the
  window bound by exactly h + rho1 >= 0; when w = 0, wtilde <= 0 gives
  the same. WINDOW => SAFE, unconditionally.
- At O-arcs with n <= 1 and singleton/empty sharing (SL-2R'' form):
  upper-safe UNCONDITIONALLY (y - x <= d_i - x <= d1). The only
  conditional cases are P3-pairings ({1,3}: x >= d3; {2,3}: x >=
  d2+d3-d1), which SL-2R'' forbids and the MILP never needed.

**Therefore: SL-2R'' (existence of the repaired structure with compatible
peels) implies S** implies k=3.** And within SL-2R'', existence of the
repaired g is implied by (alpha'-a) via (P2); what (alpha'-a) does not yet
give is the peel-compatibility clause (P1/P2/P3 each avoiding O where
required) — empirically free (the min-o witness always found them), and
plausibly provable because each O-arc carries at most one unit: at most
one path can even fit, and rerouting the OTHER two commodities' paths off
a unit-capacity arc is a flow-decomposition freedom, not a constraint.
[conjecture — formalize next]

### The one remaining lemma, and the identified obstacle

**(alpha'-a) [OPEN, the k=3 keystone]:** at every violated Hoffman cut S
of the window system (any P3), #(thin out-arcs of S) >= deficit(S).

Exact per-arc decomposition derived (recovers (♠) as a corollary): with
c = e2, beta_a = x'_a - e3*1P3(a), r_a = beta_a mod c,

  deficit(S) = SUM_{forced arcs} (positive term < rho2/c each)
             - SUM_{unforced arcs} (nonnegative penalty),

where out-arcs contribute r_a/c iff forced-down (r_a < w(a)) — thin
(beta < w) and fat (beta >= c) IDENTICALLY — and in-arcs contribute
l(a)/c - frac((beta+l)/c) iff forced-up. Hence deficit >= 1 needs
> c/rho2 >= 2 forced arcs per unit, but nothing per-arc separates thin
from fat: **the thin-count law must come from conservation / p-mass
across the cut** (fat forced arcs have x' >= e2, eating crossing mass;
Sum+ p_i - Sum- p_i = 1). This is the exact point to attack next.

Fallback if (alpha'-a) fails on some exotic instance: repairs on fat
arcs give n = nhi+1 >= 2 (pairing possible again), but the h-level slack
of Theorem F may still rescue — S** has strictly more room than SL-2R''.
The falsifier hierarchy SL-2R'' => SL-2R => SL-2 => S** is all
empirically unbroken.

### Test protocol note

Loaded test sets for any (alpha'-a)-related claim: (a) the 204
S*-infeasible flows (regenerate: `sstar.py corpus` seeds 201/211/212/213
+ smoke; flows persisted as exact path weights in the jsonl records —
RNG-replay-free), (b) long-graph corpora (sl2long seeds 401/411/412/413),
(c) fatcut.py cut census. The c4d-s1-33 flows are NOT loaded for this
program (S*-feasible; see fact 1).

## (alpha'-a) REFUTED; ladder collapses to SL-2 (2026-07-23c, continued)

**Stress campaign** (`alphastress.py`): the standard DEMANDS list never
probes the regime m = e2/e3 = 1 with rho2 = e3 - 1 (d2 = 2*d3 - 1 etc.).
Targeted demand triples there ((45,11,6), (16,15,8), (12,11,6), ...)
produce, on both small and long graphs:

- **(alpha'-a) is FALSE as a universal statement**: violated Hoffman
  cuts with ZERO thin out-arcs (repairable = []) exist; worst slack -1.
  Exact certificates: `results/astress-s511.jsonl` (3 flows on
  as-s511-48, exhaustive cut enumeration) + 45 long-graph repair-loop
  failures (`astress-L521/522.jsonl`).
- **SL-2R and SL-2R'' are FALSE**: MILP-infeasible (3/3 small flows,
  4/45 long flows) — the n <= 1 capacity cap on violating arcs cannot
  be met; repairs must pass through FAT arcs (n >= 2). The capacity
  route was an artifact of the standard-demand corpus. DO NOT RETRY.
- **Conjecture 1 unharmed**: exhaustive exact check on the small
  refutation flows — final-good routings exist (3/3); on long flows the
  exactly-verified SL-2 witnesses are themselves final-good routings.
- **Plain SL-2 SURVIVES everywhere tested**, including the refutation
  flows (|O| = 1-2 small, 5-7 long-extreme): hard lower windows +
  upper violations only on non-paired arcs + final-good. Zero failures
  across: 204 loaded + 600 fresh + 300 q=1 + 240 long (standard
  demands) + 48 extreme-regime flows (+ extreme corpora in flight).

**Program restructure (the honest state):**

- Repair EXISTENCE is trivial (raising upper caps never breaks
  Hoffman); the counting lemma is dead; hard lower windows still hold
  (notable: the lower-side P2-cover mechanism of original S** has
  never yet been needed).
- The whole proof weight moves to the coordination obligation:
  **(gamma): the repair set O (small, localized on the violated cuts)
  and the peels can be chosen jointly so that P1 cap P2 avoids O**
  (plus P3-compatibility / h-level safety at O per the exact algebra).
  This is HANDOFF SS3's original cover/avoid picture, now sharpened by:
  hard lower windows (one side gone), exact per-arc safety cases, and
  small localized O.
- Width-1 cuts are never violated (beta integral across a bridge);
  width-2 violated cuts always admit a pairing split (both arcs carry
  n >= 1 in the no-thin case). Failure of (gamma) would need g-support
  concentrated on one arc of a wide violated cut with both peels forced
  through it — no such configuration found by any falsifier yet;
  formalizing why it cannot occur (or finding it) is the next lemma.

**Loaded test set additions**: the extreme-regime failure flows
(astress-s511/L521/L522 records, exact flows persisted) join the 204
S*-infeasible flows as mandatory pre-proof falsification targets. Any
future sub-lemma must be tested on the m=1, rho2 = e3-1 regime FIRST.
