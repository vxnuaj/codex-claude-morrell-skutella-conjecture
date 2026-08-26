# Deliverable G — The central open theorem (joint selection)

**Session-6 status notice (supersedes the older Q1 statuses in the
addenda below).**  In the \(m=1,q=1\) decomposition, S2X-q1 and the
residual PC1(d) crossing case—together Lemma OM / queue item Q1—are
proved on paper and internally audited, pending external specialist
review (`proofs/Msverify/K3/Q1/S2X.md`, `proofs/Msverify/K3/Q1/PC1D.md`,
`proofs/Msverify/K3/Q1/reviews/InternalAudit.md`).  Q2/PC2, the multi-relief covering
induction, remains open.  Thus Conjecture JS at \(m=1,q=1\), \(k=3\),
and Conjecture 1 remain open.

**2026-07-25 dependency-scope clarification.** Q2 is the only open
mathematical input in the present \(m=q=1\) conditional assembly; it is
not the only open input to general JS or \(k=3\). The selected
target-rooted program also has separate open JS leaves for
\(m=1,q\ge2\), \(m\ge2,q=1\), and \(m\ge2,q\ge2\). See
[`../../proofs/Msverify/K3/Live/Proof.md`](../../proofs/Msverify/K3/Live/Proof.md).

All notation is proofs/Msverify/K3/Core/Proof.md §0 (D0.1–D0.6). Fixed data: a finite DAG
$D=(V,A)$; source $s$; terminals $t_1,t_2,t_3\ne s$; real demands
$d_1\ge d_2\ge d_3>0$ with $d_3\nmid d_2$ (open regime — the complementary
case is settled by Theorem B); a fractional flow $x=x^1+x^2+x^3$ with a
fixed commodity decomposition; the floor chain $e_3=d_3$,
$e_2=c=\lfloor d_2/d_3\rfloor d_3$, $e_1=qc$, $m=c/e_3$,
$\rho_1=d_1-e_1$, $\rho_2=d_2-c\in(0,e_3)$; $x'=e_1p_1+e_2p_2+x^3$;
$\ell(a)=(\rho_2p_2(a)-\rho_1(1-p_1(a)))^+$; supplies
$b=(q{+}1)\mathbf 1_s-q\mathbf 1_{t_1}-\mathbf 1_{t_2}$,
$\tilde b=b+\mathbf 1_s-\mathbf 1_{t_3}$.

## G.1 The theorem (Conjecture JS)

> **Conjecture JS (joint selection).** There exist an integral vector
> $n\in\mathbb Z^A_{\ge0}$ and directed paths $Q:s\to t_1$, $R:s\to t_2$,
> $\pi:s\to t_3$ such that:
> 1. (divergence) $\operatorname{div}(n)=b$;
> 2. (lower windows) $c\,n_a+e_3\mathbf 1_\pi(a)\ \ge\ x'_a+\ell(a)-c$
>    for every $a\in A$;
> 3. (domination) $\mathbf 1_Q(a)+\mathbf 1_R(a)\le n_a$ for every $a$;
> 4. (sharing thresholds) for every $a\in A$:
>    if $x_a<d_2$ then not both $a\in Q$ and $a\in R$;
>    if $x_a<d_3$ then not both $a\in Q$ and $a\in\pi$;
>    if $x_a<d_2+d_3-d_1$ then not both $a\in R$ and $a\in\pi$;
>    if $x_a<d_2+d_3$ then not all three of $a\in Q$, $a\in R$,
>    $a\in\pi$.
>
> (No thin-cap restriction is part of the statement; thin caps are a
> PROVED device — Theorem FC — available to any proof attempt.)

**Proved (proofs/Msverify/K3/Core/Proof.md Theorems LS, UN, SUF/DA):** JS for a given
$(instance, x)$ implies a final-good routing for $(instance, x)$; hence
JS for all data implies Conjecture 1 at $k=3$. The converse implication
is NOT known (audits/global/GAPS.md #G6): JS is one sufficient route.

## G.2 Exact negation

> **¬JS.** There exist a finite DAG $D$, terminals, open-regime demands,
> a fractional flow $x$, and a commodity decomposition of $x$, such that
> for EVERY integral $n\ge0$ with $\operatorname{div}(n)=b$ and EVERY
> triple of paths $(Q,R,\pi)$: (2) fails at some arc, or (3) fails at
> some arc, or some threshold in (4) fails at some arc.

(If ¬JS held for every decomposition of some $x$ it would still NOT
directly refute Conjecture 1 at $k=3$ — only this route to it.)

## G.3 Strongest proved necessary conditions (on any putative failure)

For a violating configuration to defeat all choices, by the audited
results the failure must involve at least one of:
- an arc with $x_a<d_2$ where every admissible $n$ has $n_a=q+1$
  (else Theorem TP with $O'=\{a:x_a<d_2,\ n_a\le q\}$ removes all
  $Q\cap R$ threshold failures) — the F4 face;
- ($m\ge2$) a thin arc shared by $\pi$ and $Q$ (or $R$) forced across
  every $s$–$t_3$ "escape" — the F2 face; by Lemma DC any all-thin
  separating cut with $s$ inside and two (three) terminals outside has
  $\ge3$ ($\ge4$) arcs, and by FC-C the carrier can be chosen with
  $Q,R$ never sharing thin arcs;
- a discretionary triple: an arc with $n_a\ge2$ (resp. $\tilde n_a\ge3$),
  $x_a<d_2+d_3$, and $n^{(0)}_{\mathrm{lo}}(a)\le1$ (resp.
  $\tilde n_{\mathrm{lo}}(a)\le2$) — the F5 face; at tight-set entries
  Corollary SUB-T excludes this.
Additionally: no failure can occur at any arc satisfying its upper
window (Lemma CI), nor on thin arcs for $m=1$ (Corollary FC-C), nor at
any entering arc of a tight successor-closed set (SUB-T), nor at a
single-exit all-terminals-outside bridge (Lemma ASH: $x_a=\sum d_i$, all
patterns safe).

**Stage-3 statement audit (2026-07-24).** The exact global propositions
behind F2, F4, and F5 are respectively K43, K44, and K45 in
`proofs/Msverify/K3/Core/OpenFaces.md` and its definition-only Lean
companion. Historical F3/K46 is not a fourth theorem face: its `bwd`
quantity, carrier/cut selection, and quantifiers were never defined, so it
is preserved as an obsolete proof mechanism with no live dependency edge.
K43--K45 are auxiliary targets of this proof architecture, not necessary
conditions for the truth of JS and not an equivalent reformulation of it.

## G.4 Strongest proved sufficient conditions

JS holds for $(instance,x)$ whenever any one of:
1. the T3 IP (D7.1) is feasible for $x$ (Theorem RED chain) — the
   no-gap route;
2. $m=1$ AND no arc has ($x_a<d_2$ with forced $\tilde n_a-\mathbf
   1_\pi(a)=q+1$... precisely: the thin-capped $\tilde n$ of FC admits
   $(Q,R)$ via TP with $O'=\{x<d_2,\ n\le q\}$ covering ALL $x<d_2$
   arcs) AND no discretionary triple arises: then FC-C + CI + SUB-T
   close every threshold. (Conditional statement; the two provisos are
   exactly F4 and F5.)
3. $d_3\mid d_2$ — outside the open regime (Theorem B; not strictly a
   JS case but the complementary regime of $k=3$).

## G.5 Known special cases (proved unconditionally)

- $k=2$ (drop commodity 3): Theorem A.
- Chain-tail $k=3$ ($d_3\mid d_2$): Theorem B.
- Any instance whose T3 IP is feasible: per-instance certificate
  (1,647 + 240 instances decided IP-feasible — evidence for ubiquity,
  proof per instance).
- Accuracy $d_{\min}/3$ relaxation: Corollary D′ (bound
  $d_{\max}+d_{\min}/3$ instead of $d_{\max}$).

## G.6 Smallest unresolved case

$m=1$, $q=1$ (i.e. $d_3<d_2<2d_3$ and $d_2\le d_1<2e_2$; smallest
integer demand pattern $(5,3,2)$-type, killing regime
$(d_1,2k{-}1,k)$): here $n$ has value $2$ ($\tilde n$ value $3$), every
quantity is minimal.  The session-6 Lemma OM proof closes the Q1
selection/cap obstruction at paper level.  The only remaining
dependency in the proved \(m=1,q=1\) assembly is Q2/PC2: a
multi-relief \(s\)-to-\(t_3\) path satisfying the exact relief inequality
on every finite-cap cut. A proof or
refutation of JS restricted to $m=1$, $q=1$ would be decisive for the
program's viability.

## G.7 Computational evidence — evidence only, not proof

- Direct IP decisions of the T3 system: 1,647 small + 240 long-graph
  flows, all feasible; witnesses re-verified final-good in exact
  arithmetic (`t3direct.py`, `t3dlong.py`).
- Construction pipeline realizations: 1,800+ runs incl. engineered
  adversaries (`t6pipe.py`, `pocket*.py`), all grade A, exact.
- FINAL-CAP: 360/360 (project) + 1,110 flows exhaustive-cut audit
  falsifier (`audits/2026-07-23/verification/fc_check.py`), zero violations.
- No LP/IP gap ever observed at native thresholds (160+ scans); gaps
  exist at inflated thresholds $\mu\ge3/2$ (3 witnesses preserved,
  `experiments/legacy/results/t3gap-s972.jsonl`) — so no proof may rely on matrix form
  alone.
- Whole-conjecture adversary: ~5,000 instance certifications, no
  counterexample candidate ever.

Per Part XI: this theorem may contain the full difficulty of $k=3$.
The concentration of all remaining uncertainty here is a statement about
the program's bookkeeping, not about the theorem's difficulty.

---

## Addendum (session 3 cont.; Q1 statuses historical): the refined m=1, q=1 decomposition

After CAP-M1 (proved), NEG-V1/S2X-refutations (certificates), and the
external-review correction, the complete remaining content of
Conjecture JS at $m=1$, $q=1$ is the conjunction of THREE statements
(each with falsifier status noted):

**S2X-q1 (caps kill triples).** The system $\{\tilde n\ge
n^0_{\mathrm{lo}},\ \tilde n\le1$ thin$,\ \tilde n\le2$ on
$d_3\le x<d_2+d_3,\ \operatorname{div}=\tilde b\}$ is feasible.
*Status: Open; repair plan with proved per-arc fragments in
MANUSCRIPT §12; survived all engineered attacks (fat-exit, deficit-
steered, downstream). If false, triples at q=1 need selection like
q≥2.*

**PC1 (no t₃-blind forcing).** With $U_3:=\{v: v\not\rightsquigarrow
t_3\}$ (successor-closed; $x^3\equiv0$ on/inside): no instance/flow
has a mid arc $a$ ($d_3\le x_a<d_2$) with $\mathrm{head}(a)\in U_3$
such that EVERY CAP-M1-feasible $\tilde n$ has $\tilde n_a=2$.
*Status: PARTIALLY PROVED (MANUSCRIPT §12): witness classes s∈W (all
q), W⊆U₃, and W⊇U₃ all impossible; OPEN only for crossing witnesses
(W straddling U₃) — targeted falsifier next. Earlier fragments:
single-entry
$U_3$-regions force $x_a\ge d_1+d_2$ (Lemma B), tight-boundary shared
entries are SUB-safe. A PC1 counterexample = forced $\{Q,R\}$ pairing
at $x<d_2$ = JS-m=1 broken (conjecture then checked directly on the
witness).*

**PC2 (chain riding).** If every forced-$\tilde n{=}2$ mid arc has
$t_3$-reachable head, then some CAP-M1-feasible $\tilde n$ admits a
3-unit decomposition whose $t_3$-unit traverses ALL its
$\tilde n{=}2$ mid arcs. *Status: Open. Proved fragments: those arcs
form a chain with supp-internal connectivity between consecutive
members (Lemma CH + pigeonhole); the open content is that the
chain-riding path can be taken as the $t_3$-unit AND end at $t_3$
(the final-segment reachability from the last chain arc).*

**Assembly (proved, conditional):** CAP-M1 ∧ S2X-q1 ∧ PC1 ∧ PC2
$\Rightarrow$ JS at $m=1,q=1$ $\Rightarrow$ Conjecture 1 restricted to
$m=1,q=1$ (via LS/UN/SUF/DA as audited). PC1 is the decisive fork:
its failure would be the program's closest approach to a
counterexample; its proof plus PC2 and S2X-q1 closes the smallest
open case of the conjecture.

---

## Addendum 2 (session 3 close): PC2 made precise; queue state

**PC2 exact reduction (audited).** For fixed CAP-M1-feasible $\tilde n$:
a decomposition with the $t_3$-unit through arc $a$ exists **iff**
some $s\to t_3$ path $P\ni a$ has $\mathbf 1_P\le\tilde n$ (then
$\tilde n-\mathbf 1_P\ge0$ has divergence $q@s\to t_1,\ 1@s\to t_2$
and decomposes on the DAG). Consequently
$$\text{PC2}\iff\exists\ \text{CAP-M1-feasible }\tilde n\ \text{and an
}s\to t_3\ \text{path within }\operatorname{supp}(\tilde n)\text{
through ALL mid arcs with }\tilde n_a=2,$$
which is EXACTLY the joint system already implemented as the V2 MILP
(`t1cap.joint_milp_m1`): 375/375 feasible + adversarial sweeps.
**Audit warning recorded:** the naive chain-riding plan has a real
gap — PC1's $t_3$-reachability is GRAPH-reachability, not
supp($\tilde n$)-reachability; the final chain-to-$t_3$ segment is
not automatic. The proof shape is a repair-path/covering induction
(π crossing every deficient cut through a mid exit — same family as
the S**-era P2 induction, proved in that context), or Lemma OM's
PC1d-profile machinery. Status: **Open**, precisely reduced,
heavily falsified.

**Queue state at session close (honest):**
- OM substrate + pump lemmas (PRE/Z-REGION/REL/OM-M): **Proved.**
- OM assembly: archetype sub-cases proved (branch-B-only κ₂=0;
  ρ₁≥3ρ₂); the mixed-branch killing band (ρ₂≤ρ₁<3ρ₂) and κ₂≥1
  cases remain **Open** — this is the residual mathematical content
  of S2X-q1 ∧ PC1(d).
- PC2: reduced as above; **Open**.
- Assembly (CAP-M1 ∧ S2X-q1 ∧ PC1 ∧ PC2 ⟹ m=1,q=1): conditional
  statement proved; awaits the two open items.

---

## Addendum 3 (session 6): Q1 closed; Q2 remains

The session-3 queue state immediately above is historical.  The exact
current decomposition is:

- **S2X-q1:** proved on paper for both source placements, all terminal
  placements, and all word lengths by the enhanced-run/four-level
  potential (`proofs/Msverify/K3/Q1/S2X.md`).
- **PC1 / PC1(d):** the three earlier witness classes plus the separate
  designated-exit REL-PC1D correspondence and terminal-thread
  max-plus proof close every witness class on paper
  (`proofs/Msverify/K3/Q1/PC1D.md`).
- **Lemma OM / Q1:** proved on paper, internally audited, and exactly
  graph-level Lean-verified; pending external specialist review
  (`proofs/Msverify/K3/Q1/reviews/InternalAudit.md`).
- **PC2 / Q2:** Q2-01--Q2-04 are fully graph-level Lean-verified; Q2-09
  is open. Its deficit-one and deficit-two lemmas are false
  by exact graph-flow certificates. The former assertion that no
  absolute constant bound exists was unsupported and is withdrawn;
  that separate question is open. The replacement must select one
  possibly weaving \(s\)-to-\(t_3\) path whose used lower-positive
  entries, minus its thin exits, dominate every finite-cap cut's
  baseline deficit. Q2-09a now supplies a path-independent shifted
  residual in Lean. Q2-09b is adversarially audited and Lean-verified:
  a fixed integral carrier with a feasible fractional \(t_3\)-unit
  already admits one integral path. The remaining
  existence/projection problem is stated in
  `research/K3/Q2/HANDOFF.md`.
  Exact residual-first positive controls show that neither an arbitrary
  Q2-09a residual nor forced-arc cardinality with arbitrary tie-breaking
  selects the path; unrestricted Q2 remains feasible on both controls.
  A further positive-support control refutes the universal claim that
  every minimum-doubled-mid carrier is labelable. The weaker existential
  minimum-carrier claim and its lexicographic red-box-overlap tie-break
  remain finitely supported conjectures, not proved Q2 implications.
  A second positive-support control refutes globally minimizing the full
  red-box distance as an every-minimizer rule; it does not refute the
  lexicographic selector or Q2.
  A third has a unique nonlabelable carrier nearest to the normalized
  aggregate \(p_1+p_2+p_3\); all of its minimum-doubled-mid carriers
  label, and Q2 remains feasible.

Accordingly, the proved conditional assembly now waits on one item:
\[
 \mathrm{CAP\!-\!M1}\ \land\ \mathrm{Q1}\ \land\ \mathrm{Q2}
 \Longrightarrow \mathrm{JS}(m=1,q=1).
\]
This is not a proof of Q2, JS, \(k=3\), or Conjecture 1.
