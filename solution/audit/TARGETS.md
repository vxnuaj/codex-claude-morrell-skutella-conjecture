# Deliverable H — Next research targets (exactly five; each precise)

**Session-6 supersession notice.**  T1–T5 below are the audit-era
global target list.  In the live \(m=1,q=1\) queue, the Q1
coverage/PC1(d) obstruction has since been proved on paper and
internally audited (`Q1-S2X.md`, `Q1-PC1D.md`,
`REVIEW-Q1-SESSION6.md`).  The immediate and only remaining target for
that restricted assembly is Q2/PC2: prove or refute the multi-relief
covering induction stated in `../NEXT.md`.  The targets below remain a
historical/global map for later regimes.

**T1 (F4 face — forced-full arcs).** Prove or refute:
> For every open-regime instance, flow, and decomposition, and every arc
> $a$ with $x_a<d_2$: the system $\{n\ge n^{(0)}_{\mathrm{lo}},\
> n_a\le q,\ n\le1$ on thin arcs$,\ \operatorname{div}(n)=b\}$
> (absorbed variant for $m=1$) is feasible.
Equivalently: thin-capped carriers never force $n_a=q{+}1$ on an
$x_a<d_2$ arc. *Method:* Hoffman witness analysis à la Theorem FC — the
witness has $\delta^+(S)=\{a\}\cup\{\text{thin arcs}\}$; write the full
terminal-membership case table; the master-inequality technique applies
with the cap $q$ at one distinguished exit. *Falsifier first:* per-arc
exact Hoffman enumeration over all corpora incl. killing regime
(extend `audit/code/fc_check.py`); a single infeasible instance refutes
and localizes F4. If proved, Theorem TP immediately closes ALL
$Q\cap R$ thresholds — T1 alone eliminates one of the two open faces
for $m=1$.

**T2 (F2 face — π-escape, correct counting).** Prove or refute:
> ($m\ge2$) Let $n$ be the FC carrier and let
> $U^\ast:=\{v:$ $v$ reachable from $s$ using only arcs with ($x_a\ge
> d_3$) or ($x_a<d_3$ and $n_a=0$)$\}$. Then $t_3\in U^\ast$.
*Method:* per-placement mass counting at $\delta^+(U^\ast)$ (every exit
is thin with $n\ge1$); the three placements of $\{t_1,t_2\}$ relative to
$U^\ast$ must be handled separately — for $t_1,t_2\in U^\ast$ only $d_3$
crosses net and the needed bound must come from the backward-mass
structure (this is where target T3 feeds in). *Falsifier first:* compute
$U^\ast$ exactly per flow/carrier on all corpora; any flow with
$t_3\notin U^\ast$ refutes and is the first genuine F2 obstruction
witness.

**T3 (F3 face — excursion bound).** Derive, with full terminal case
table, an explicit bound of the form:
> for the FC carrier $n$ and any $S\ni s$ whose exits are all thin with
> $n\ge1$: $n(\delta^-(S))\le g(k,m,q,\rho_1,\rho_2)$
with $g$ strictly small enough that $n(\delta^+(S))=b(S)+n(\delta^-(S))
<k$ leaves a free exit ($n=0$) — or exhibit a family where backward
mass grows without bound. *Method:* the FC proof's chains already bound
$n^{(0)}_{\mathrm{lo}}(\delta^-(S))$; the new content is bounding the
CHOSEN $n$ above its lower bound across such cuts (minimal-overflow
selection of $n$ is available as a hypothesis). This is the exact
statement round 3 flagged as "asserted, never derived".

**T4 (F5 face — discretionary triples).** Formulate and decide:
> given the FC carrier and $(Q,R)$ from Theorem TP, does there always
> exist a $t_3$-unit $\pi$ (for $m=1$: a unit of $\tilde n$; for
> $m\ge2$: any path) such that no arc with $x_a<d_2+d_3$ carries all
> three paths?
*Method:* on $m=1$ the candidate set is the $\ge3$-multiplicity arcs of
$\tilde n$ (a chain by Lemma CH applied to any 3-unit sub-decomposition
— make this precise); on $m\ge2$ combine with T2's $U^\ast$. *Falsifier
first:* exhaustive $\pi$-enumeration on small corpora restricted to
flows where a triple-threshold arc exists at all (collect statistics on
how often the constraint even binds).

**T5 (G6 — settle the reduction's direction).** Decide:
> does there exist an open-regime instance, flow, and decomposition
> admitting a final-good routing but with infeasible T3 IP?
*Method:* computational search first (MILP infeasibility of D7.1 +
exhaustive routing check for final-goodness, both exact); any hit proves
the no-gap route is strictly stronger than $k=3$ and redirects effort to
JS directly; a proof of the converse implication would re-establish
"native no-gap" as THE open kernel and revalidate the
reformulation-invariance program. Either outcome sharpens the target.

*(Excluded near-misses: "finish the proof", "explore more" — see
AUDITOR.md; the five above are each a decidable proposition or a
bounded search with a defined refutation event.)*

---

## Outcome log (2026-07-23, post-audit session)

- **T1: DECIDED (split verdict).** (a) Simultaneous form at q=1, m≥2:
  **REFUTED** — exact zigzag certificates (NEG-V1, MANUSCRIPT §12;
  results/t1zig-cert.jsonl). (b) q≥2, m≥2: **PROVED** (Theorem V1Q2).
  (c) m=1 caps (1/thin, q+1/mid): **PROVED** (Theorem CAP-M1).
  (d) Per-arc forced-full: never observed (588 flows); per-arc
  exclusion PROVED for s∈S placements and for ρ2 ≤ c/2 at m=1; the
  ρ2 > c/2, s∉S corner remains open (= G3, now the designated core).
  Consequence: the Q∩R face's correct open statement is the JOINT
  selection V3 (carrier + two-path flow chosen together), not a capped
  carrier plus TP.
- **FC m≥2 review gate: passed** (two independent adversarial reviews,
  SOUND; see MANUSCRIPT §12).
- New falsifiers: audit/code/t1cap.py (simultaneous+per-arc+joint MILP),
  audit/code/t1zig.py (zigzag adversary — the tool that produced the
  refutation), audit/code/t1zig2.py (m=1 attack + V3 probe).
