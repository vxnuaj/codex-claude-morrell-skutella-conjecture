# Deliverable A — Audited theorem inventory (k=3 program)

**Current-status notice (2026-07-25).** This is the retained 2026-07-23
inventory, not the live checklist. Use
[`../../REVIEW.md`](../../REVIEW.md) for current certification status
and [`../../research/K3/Q2/HANDOFF.md`](../../research/K3/Q2/HANDOFF.md)
for the active Q2-09 continuation.

*Audit session 2026-07-23. Auditor: adversarial re-derivation of every claim in
`archive/failed-proof-attempts/PROOF-K3.md` (primary) and its dependencies in `proofs/Msverify/EstablishedBounds/Proof.md`. Every status label
below was independently re-checked; the manuscript's own labels were NOT
trusted. Status vocabulary (Part XX): Defined / Verified algebraically /
Lean-verified / Proved on paper / Proof sketch / Partially proved /
Computationally supported / Open / False / Obsolete.*

*Convention: "Proved on paper (audited)" means the auditor reconstructed a
complete proof; where the manuscript's own text had a hole but a complete proof
exists, the entry says so and the repaired proof appears in
`proofs/Msverify/K3/Core/Proof.md` with the repair stated as a separate lemma per Part III.*

Global setting for all entries (fixed once): finite DAG $D=(V,A)$, single
source $s$, terminals $t_1,t_2,t_3$ (not necessarily distinct from each
other or from internal vertices; $t_i \ne s$ WLOG), real demands
$d_1 \ge d_2 \ge d_3 > 0$ in the **open regime** $d_3 \nmid d_2$
(divisibility over $\mathbb R$: $a \mid b \iff b = ca$, $c \in \mathbb Z$);
fractional flow $x = x^1+x^2+x^3$ with commodity decomposition
($x^i$ an $s$–$t_i$ flow of value $d_i$).

---

## D0. Definitions block (archive/failed-proof-attempts/PROOF-K3.md "Setting") — **Defined** (audited, two clarifications required)

| symbol | definition | audit note |
|---|---|---|
| $e_3,e_2,e_1$ | $e_3=d_3$, $e_2=\lfloor d_2/d_3\rfloor d_3$, $e_1=\lfloor d_1/e_2\rfloor e_2$ | well-defined: $e_2\le d_2\le d_1$ so floor $\ge 1$; chain $e_3\mid e_2\mid e_1$ |
| $c,q,m$ | $c=e_2$, $q=e_1/e_2\in\mathbb Z_{\ge1}$, $m=e_2/e_3\in\mathbb Z_{\ge1}$ | |
| $\rho_1,\rho_2$ | $d_1-e_1\in[0,e_2)$, $d_2-e_2\in(0,e_3)$ | $\rho_2>0$ **uses** the open regime; $\rho_2<e_3$ by floor |
| $p_i$ | $x^i/d_i$, arcwise in $[0,1]$ | $p_i(a)\le 1$ needs the DAG hypothesis (path decomposition of a conservative single-commodity flow; arc load $\le$ value). **Clarification 1:** $p_i$ depends on the chosen commodity decomposition, which is FIXED once at the start; all windows $w,\ell$ inherit this dependence. |
| $x_3$ | $x^3$ (aggregate commodity-3 load); value $d_3=e_3$ | |
| $x'$ | $e_1p_1+e_2p_2+x_3$ | flow of value $e_1+e_2+e_3$ |
| $w(a)$ | $(\rho_2(1-p_2(a))-\rho_1p_1(a))^+$ | $\le \rho_2$ |
| $\ell(a)$ | $(\rho_2p_2(a)-\rho_1(1-p_1(a)))^+$ | $\le \rho_2 p_2(a)$ (algebraic; see AL-2) |
| $\beta_a$ | $x'_a-e_3\mathbf 1_{P_3}(a)$, for a fixed $s$–$t_3$ path $P_3$ | $\ge -e_3$; $<0$ only on $P_3$ arcs |
| $n_{\mathrm{lo}}, n_{\mathrm{hi}}$ | $\lceil\max(0,\beta+\ell-c)/c\rceil$, $\lfloor(\beta+c-w)/c\rfloor^+$ | |
| $b$ | $(q{+}1)@s,\ -q@t_1,\ -1@t_2$ | divergence convention: $\operatorname{div}(n)(v) = n(\delta^+(v))-n(\delta^-(v))$ |
| final-good | routing $(P_1,P_2,P_3)$ with $|y_a-x_a|\le d_1\ \forall a$, $y=\sum_i d_i\mathbf 1_{P_i}$ | weak inequalities (matches Conjecture 1) |

**Clarification 2 (regime reduction):** the restriction to the open regime is
legitimate only because $d_3\mid d_2$ implies the $(d_2,d_3)$ tail is a
divisibility chain, so Theorem B (proofs/Msverify/EstablishedBounds/Proof.md, audited below as T-B) settles
that case. This reduction must be (and in proofs/Msverify/K3/Core/Proof.md is) stated as an
explicit lemma, not ambient prose.

---

## C1. Lemma L1 (lower system feasible, $m\ge 2$)

- **Statement (precise).** For every $s$–$t_3$ path $P_3$ and $m\ge2$: the system
  $\{n\in\mathbb Z^A_{\ge0},\ n\ge n_{\mathrm{lo}},\ \operatorname{div}(n)=b\}$ is feasible.
- **Manuscript status:** proved. **Audited status: Proved on paper** — but the
  manuscript proof as written has a hole: it checks the Hoffman condition only
  at successor-closed $S$ with (implicitly) $s\notin S$. Successor-closed sets
  with $s\in S$ exist (e.g. $S=V$) and there the condition reads
  $\sum_{\delta^-(S)}n_{\mathrm{lo}}\le -b(S)=0$, which does NOT follow from the
  written argument. **Repair (separate lemma, proofs/Msverify/K3/Core/Proof.md Lemma U):** if
  $s\in S$ and $S$ is successor-closed then every vertex of $V\setminus S$ is
  unreachable from $s$, hence carries no flow and no $P_3$ arc, so
  $x'=\ell=0$ and $\beta=0$ on $\delta^-(S)$, giving $n_{\mathrm{lo}}=0$ there.
  With the repair the proof is complete (audited line-by-line; ceiling bound
  $\lceil z\rceil<z+1$, crossing identities, $\ell\le\rho_2p_2$,
  $(e_3+\rho_2)/c<1$ for $m\ge2$ all check).
- **Hypotheses:** open regime; $m\ge2$; $P_3$ any $s$–$t_3$ path; DAG; the fixed
  commodity decomposition.
- **Dependencies:** Hoffman/Gale feasibility for integral transshipment with
  lower bounds (classical; must be cited precisely — see proofs/Msverify/K3/Core/Proof.md §2),
  crossing identities (AL-3), unreachability lemma (Lemma U).
- **Downstream:** construction case $m\ge2$; units-of-n; FINAL-CAP.
- **Lean-suitable now?** The crossing identities and the ceiling arithmetic:
  yes (Layers 2–3). The full Hoffman reduction: no (needs flow-feasibility
  infrastructure).

## C2. Lemma L1′ ($m=1$ absorption)

- **Statement (precise).** Let $m=1$ (so $e_3=e_2=c$). Absorbed system:
  $\tilde n_{\mathrm{lo}}:=\lceil\max(0,x'+\ell-c)/c\rceil$,
  $\tilde b=(q{+}2)@s,-q@t_1,-1@t_2,-1@t_3$. Then (a)
  $\{\tilde n\ge\tilde n_{\mathrm{lo}},\operatorname{div}\tilde n=\tilde b\}$
  is integrally feasible; (b) any feasible $\tilde n$ yields, via path
  decomposition, a $t_3$-unit $\pi$ and $n:=\tilde n-\mathbf 1_\pi\ge0$ with
  $\operatorname{div}(n)=b$ and $cn_a+e_3\mathbf 1_\pi(a)\ge x'_a+\ell(a)-c$ on
  every arc.
- **Audited status: Proved on paper** (same $s\in S$ hole as C1, same repair;
  otherwise checks: $x'\ge0$ removes the $\varepsilon e_3$ correction;
  $\rho_2/c<1$ closes the ceiling count; DAG flow decomposition gives the
  $t_3$-unit).
- **Equivalence claim audit (Part IV):** the manuscript calls the absorbed
  system "*equivalent*" to the joint lower-window system in $(n,P_3)$. Audited:
  both directions hold and are elementary
  ($c\,n+e_3\mathbf 1_{P_3}=c\,\tilde n$ with $\tilde n := n+\mathbf 1_{P_3}$
  maps solutions both ways) — genuine equivalence, **but** the reverse
  direction (from a joint solution to an absorbed one) is not needed
  downstream; only (a)+(b) are used.
- **Downstream:** construction case $m=1$; FINAL-CAP $m=1$.

## C3. Master inequality $(\dagger)$

- **Statement (precise, as audited).** Fix a cap $\kappa\in\mathbb Z_{\ge0}$ at
  arc $a$ and suppose $\{n\ge n_{\mathrm{lo}},\ n_a\le\kappa,\
  \operatorname{div} n=b\}$ is infeasible while
  $\{n\ge n_{\mathrm{lo}},\operatorname{div} n = b\}$ is feasible (L1). Then
  there exists $S\subseteq V$ with $\delta^+(S)=\{a\}$ and
  $b(S)+\sum_{\delta^-(S)}n_{\mathrm{lo}}\ge\kappa+1$, and for any such $S$:
  $$\beta_a\ \ge\ (\kappa+1)c-\varepsilon e_3-\rho_2\bigl(p_2(a)+\mathbf 1[t_2\in S]-\mathbf 1[s\in S]\bigr),$$
  with $\varepsilon:=\#\{P_3\text{-arcs in }\delta^-(S)\}$, and the inequality
  is **strict** if $\sum_{\delta^-(S)}n_{\mathrm{lo}}>0$.
- **Manuscript status:** proved (strict form, unconditionally).
  **Audited status: Proved on paper with a stated correction** — the strict
  inequality requires $\sum_{\delta^-(S)}n_{\mathrm{lo}}>0$; when the entering
  lower bounds vanish only the weak form follows. Checked: every downstream
  use audited below survives with the weak form (the contradictions derived
  are all of the form $\beta_a<$ LHS with a strict gap elsewhere).
  Also audited: path-counting bounds $\varepsilon\le\mathbf 1[a\in P_3]$ when
  $s\in S$, and $\varepsilon\le\mathbf 1[a\in P_3]+\mathbf 1[t_3\in S]$ when
  $s\notin S$ (entries $\le$ exits $+\ \mathbf 1[\text{ends inside}]$; exits
  only via $a$). The second bound is NOT in the manuscript but is needed for
  C4 below.
- **Dependencies:** Hoffman condition for single-cap system; crossing identity
  for $\beta$ (AL-3); $p_2$ crossing identity; $\ell\le\rho_2p_2$.
- **Lean-suitable:** the algebraic assembly, yes (Layer 3); done abstractly.

## C4. Corrected thin-cap lemma

- **Manuscript statement.** Forced flow through a thin arc ($x_a<d_3$) is at
  most $1+\mathbf 1[a\in P_3]$ units; in the $m=1$ absorbed system, at most 1.
- **Audited status: Partially proved.** Precisely:
  - $m\ge2$, any witness: **Proved on paper.** ($s\in S$ witnesses:
    $\kappa_{\min}\le 1+\mathbf 1[a\in P_3]$, in fact $\le1$ when
    $a \notin P_3$; $s\notin S$ witnesses: with the corrected
    $\varepsilon$-bound, $\kappa_{\min}c<e_3+(1{+}\mathbf 1[a\in P_3])e_3+2\rho_2$
    gives $\kappa_{\min}\le1+\mathbf 1[a\in P_3]$ for $c \ge 2e_3$.)
  - $m=1$ absorbed, witnesses with $s\in S$: **Proved on paper**
    ($\kappa_{\min}\le1$).
  - $m=1$ absorbed, witnesses with $s\notin S$: **GAP (open).** The derivable
    bound is $\kappa_{\min}c<c+\rho_2(p_2(a)+\mathbf 1[t_2\in S])\le c+2\rho_2$,
    which for $\rho_2>c/2$ only yields $\kappa_{\min}\le2$. The claimed
    "$\le 1$" does not follow from $(\dagger)$ in the regime $m=1$,
    $\rho_2>c/2$, $t_2\in S$, $s \notin S$ — which is precisely the project's
    known killing regime. See audits/global/GAPS.md #G3.
- **Downstream:** "no thin arc forced to carry a $\{P_1,P_2\}$ pairing" —
  survives for $m\ge2$, $a\notin P_3$ only; the general form used by later
  assembly steps inherits the gap.

## C5. Corrected split-cap theorem

- **Part (a)** (failed $q$-cap impossible for $s\in S$, $a\notin P_3$;
  and for $s \in S$, $a\in P_3$ when $m\ge2$): **Proved on paper** (audited:
  $(\dagger)$ with $\kappa=q$ against $\beta_a< c\,n_{\mathrm{hi}}(a)+w(a)$,
  $n_{\mathrm{hi}}(a)\le q$ on the capped arc; both branches
  $w>0$/$w=0$ check; $c<\rho_2$ and $c<e_3+\rho_2\le 2e_3\le c$
  contradictions verified. Note $\beta< c\,n_{\mathrm{hi}}+w$ is STRICT always
  — slightly sharper than the manuscript's $\le$.)
- **Part (b)** (terminal-membership safety at forced bridges): the inequality
  chain ($x_a\ge\sum_{t_i\notin S}d_i$ via single-exit conservation; routings
  crossing only-outside-terminal commodities are upper-safe at $a$) is
  **Verified algebraically**; but as a safety statement it is CONDITIONAL on
  the routing having no excursion at $a$, which is not established here.
  Recorded as a conditional lemma, not a safety theorem.
- **Downstream:** split step of the construction; C6.

## C6. Split lemma

- **Statement (precise).** Let $O'\subseteq A$ and suppose $n_a\le q$ for all
  $a\in O'$. For any path $R$ ($=P_2$) and $h:=c(n-\mathbf 1_R)$: no arc of
  $O'\cap R$ has $h_a\ge e_1$. Consequently the full-value rule
  ($h_a=e_1\Rightarrow a\in P_1$) never forces $a\in P_1$ for $a\in O'\cap R$.
- **Audited status: Proved on paper** (one-line arithmetic:
  $h_a=c(n_a-1)\le c(q-1)<qc=e_1$). NOTE: the manuscript phrase "after step 3
  every arc of $O'$ has $n_a\le q$" is a property of the CONSTRUCTION
  (dependent on split-cap (a) applying, i.e. on its $s\in S$/$P_3$ side
  conditions); the lemma itself is stated here conditionally on $n\le q$ on
  $O'$.

## C7. Two-path selection lemma + forced-arc corollary

- **Statement (precise).** $n\in\mathbb Z^A_{\ge0}$ with
  $\operatorname{div}(n)=b$; $O'\subseteq\{a:n_a\le q\}$. Then there exist a
  directed $s$–$t_1$ path $Q$ and $s$–$t_2$ path $R$ with
  $\mathbf 1_Q+\mathbf 1_R\le n$ arcwise and $Q\cap R\cap O'=\emptyset$.
- **Audited status: Proved on paper.** Max-flow–min-cut on the auxiliary
  capacitated network (capacities $u=\min(n,1)$ on $O'$, $\min(n,2)$ off $O'$,
  super-sink arcs capacity 1). All four terminal-placement cases of the cut
  verification independently re-derived and correct; integral flow
  decomposition on the (still acyclic) auxiliary graph gives the two unit
  paths; capacity 1 on $O'$ forbids sharing there. Complete.
- **Corollary (forced arcs automatic).** For the extended decomposition
  $\{Q,R\}\cup\mathcal D(n-\mathbf 1_Q-\mathbf 1_R)$: if
  $n_a-\mathbf 1_R(a)=q$ then $a\in Q$; moreover $n_a\le q+\mathbf 1_R(a)$
  arcwise for decomposition pairs. **Proved on paper** (unit-counting: $q{+}1$
  units, resp. the $q$ non-$R$ units, all cross $a$).
  **Audit emphasis (Part X):** these conclusions hold for the SPECIFIC pair
  $(Q,R)$ produced/extended here, NOT for arbitrary paths satisfying
  $\mathbf 1_Q+\mathbf 1_R\le n$; downstream uses must (and in the audited
  manuscript do) carry the "decomposition pair" hypothesis explicitly.

## C8. Lower-side theorem

- **Manuscript statement.** If $c\,n_a+e_3\mathbf 1_\pi(a)\ge x'_a+\ell(a)-c$
  for all $a$ and (i) $\mathbf 1_Q+\mathbf 1_R\le n$, (ii) the full-value rule
  hold, then $y_a-x_a\ge-d_1$ on every arc.
- **Audited status: Partially proved as stated; Proved on paper after adding
  one hypothesis.** The case $a\in Q$, $a\notin R$, $n_a=q+1$ breaks the
  written proof: the cited justification "arc value of a flow is at most its
  value" yields only $n_a\le q+1$, and the target inequality
  $c\,n_a\le 2e_1+\rho_1-c$ is FALSE for $q=1$, $n_a=q+1$
  (it reads $2c\le c+\rho_1$). The missing hypothesis is
  $$\text{(ii′)}\qquad n_a\ \le\ q+\mathbf 1_R(a)\ \text{ arcwise},$$
  which holds automatically for decomposition pairs (C7 corollary). With
  (ii′) added, all remaining cases audited and correct (including the
  $w$/$\ell$ clipping and the $\pi$-substitution, which is exactly the window
  hypothesis whether or not $a\in\pi$). See audits/global/GAPS.md #G2.
- **Note (Part III):** hypothesis (i) is NOT used by the proof; recorded.
- **Downstream:** sufficiency theorem; every assembly.

## C9. Raw sufficiency theorem (upper side)

- **Statement (precise).** For any routing, $y_a=\sum_{i\in S(a)}d_i$ with
  $S(a)=\{i:a\in P_i\}$; hence $y_a-x_a\le d_1$ holds **iff**
  $x_a\ge\sum_{i\in S(a)}d_i-d_1$. The per-pattern thresholds (iii)
  ($x\ge d_2$ on $Q\cap R$; $x\ge d_3$ on $Q\cap\pi\setminus R$;
  $x\ge d_2+d_3-d_1$ on $R\cap\pi\setminus Q$; $x\ge d_2+d_3$ on
  $Q\cap R\cap\pi$; no condition on singleton/empty patterns since
  $d_i\le d_1$) are **exactly equivalent** to upper final-goodness.
- **Audited status: Verified algebraically** (trivial identity; equivalence,
  not merely sufficiency — one of the few genuine iff's in the file).
- Combined with C8: (window)+(ii′)+(iii) $\Rightarrow$ final-good:
  **Proved on paper** conditional on C8's amended hypothesis.

## C10. Consistency identities (window $\Rightarrow$ raw thresholds)

- **Statement.** On a window-satisfying arc ($\sigma_a := c\,n_a +
  e_3\mathbf 1_\pi(a) - x'_a \le c - w(a)$, with $n_a \ge \mathbf 1_Q +
  \mathbf 1_R$): if $a\in Q\cap R$ then $x_a\ge d_2$; if $a\in Q\cap\pi$
  then $x_a\ge d_3$. (Hence (iii) can bind only on window-violating arcs.)
- **Audited status: Proved on paper** — re-derived from scratch (see
  proofs/Msverify/K3/Core/Proof.md §5): from $n_a\ge2$ on $Q\cap R$,
  $\sigma\le c-w$ gives $x'\ge cn_a+e_3\mathbf 1_\pi-c+w\ge c+w$, and
  $x = x'+\rho_1p_1+\rho_2p_2 \ge c+w+\rho_1p_1+\rho_2p_2\ge c+\rho_2=d_2$
  using the pointwise identity $w+\rho_1p_1+\rho_2p_2\ge\rho_2$ (AL-4).
  The $Q\cap\pi$ case likewise with $n_a\ge1$, $\mathbf 1_\pi=1$:
  $x\ge e_3+\rho_2 \ge d_3$... audited variant: $x' \ge c + e_3 - c + w$;
  full derivation in proofs/Msverify/K3/Core/Proof.md. Both check.

*(Inventory continues in audits/global/INVENTORY-2.md: C11–C30 and the proofs/Msverify/EstablishedBounds/Proof.md items
T-MS4, T-L1, T-L2, T-A, T-B, T-C, T-D′, T-E, T-F, T-PE, T-PF.)*
