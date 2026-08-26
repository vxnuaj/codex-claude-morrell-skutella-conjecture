# Deliverable B — Audited manuscript: the $k=3$ program for Morell–Skutella Conjecture 1

*This document contains only: precise definitions; theorems in final audited
form; complete proofs (atomic steps, every inequality sourced); and explicitly
marked open obligations. Nothing here relies on computational evidence for its
proof status. Historical, obsolete and refuted material lives in the project's
older files and in INVENTORY*.md; it is intentionally absent here.*

*Every result carries a dependency block. A result is labelled **Proved** only
if its "Unproved claims used" line is empty. New derivations produced during
the 2026-07-23 audit are additionally tagged `[AUDIT-NEW — pending external
review]` per the project's process rule 2.*

**Session-6 supersession notice (2026-07-23, later).** Sections
§17.5–§18 below supersede every “Coverage Open”, “s-in-S Open”, and
“REL-PC1d Open” status in §§13–17.4.  The enhanced run-frame proof
closes S2X-q1 for both source placements and all terminal placements;
the separate designated-exit model and terminal-thread proof close
the residual PC1(d) crossing case.  The adversarial review is
`proofs/Msverify/K3/Q1/reviews/InternalAudit.md`.  Queue item Q1 is therefore proved on paper
(internally audited; pending external specialist review).  Q2 remains
open, so \(m=1,q=1\), \(k=3\), and Conjecture 1 remain unproved.

---

## §0. Setting, conventions, and standing assumptions

**D0.1 (graph).** $D=(V,A)$ is a finite directed acyclic graph (DAG). Arcs are
ordered pairs; parallel arcs are permitted (treat $A$ as an abstract finite
set with tail/head maps). For $S\subseteq V$:
$\delta^+(S):=\{a\in A:\operatorname{tail}(a)\in S,\ \operatorname{head}(a)\notin S\}$,
$\delta^-(S):=\delta^+(V\setminus S)$. A set $S$ is **successor-closed** if
$\delta^+(S)=\emptyset$.

**D0.2 (instance).** A $k=3$ instance is $(D,s,t_1,t_2,t_3,d_1,d_2,d_3)$ with
$s,t_i\in V$, real demands $d_1\ge d_2\ge d_3>0$. Standing assumptions:
(i) $t_i\ne s$ for each $i$ (a commodity with $t_i=s$ has $x^i\equiv0$ on a
DAG and is routed by the empty path; dropping it changes nothing);
(ii) every vertex lies on some $s$-leading path (unreachable vertices carry no
flow — Lemma U — and may be kept; no result below assumes they were pruned).
Terminals may coincide with each other or with internal vertices.

**D0.3 (flows).** For $f\in\mathbb R^A$ and $v\in V$,
$\operatorname{div}(f)(v):=f(\delta^+(\{v\}))-f(\delta^-(\{v\}))$.
A **fractional flow** is $x=x^1+x^2+x^3$ where $x^i\ge0$ and
$\operatorname{div}(x^i)=d_i(\mathbf 1_s-\mathbf 1_{t_i})$ (an $s$–$t_i$ flow
of value $d_i$). The commodity decomposition $(x^1,x^2,x^3)$ is FIXED once for
the instance; all derived quantities below depend on it.

**D0.4 (routings).** An **unsplittable routing** is a triple of directed paths
$P_i:s\to t_i$; its load is $y=\sum_i d_i\mathbf 1_{P_i}$, and
$S(a):=\{i:a\in P_i\}$. The routing is **final-good** if
$|y_a-x_a|\le d_1$ for every $a\in A$. Conjecture 1 at $k=3$ asserts a
final-good routing exists for every instance and flow.

**D0.5 (chain and residuals).** $e_3:=d_3$, $e_2:=\lfloor d_2/d_3\rfloor d_3$,
$e_1:=\lfloor d_1/e_2\rfloor e_2$ (well-defined: $e_2\le d_2\le d_1$).
$c:=e_2$, $q:=e_1/e_2\in\mathbb Z_{\ge1}$, $m:=e_2/e_3\in\mathbb Z_{\ge1}$,
$\rho_1:=d_1-e_1\in[0,c)$, $\rho_2:=d_2-e_2$.

**Lemma R (regime reduction).** If $d_3\mid d_2$ (over $\mathbb R$:
$d_2=cd_3$, $c\in\mathbb Z$) then Conjecture 1 holds for the instance, by
proofs/Msverify/EstablishedBounds/Proof.md Theorem B (audited: INVENTORY-2 T-B). **Standing assumption for
the rest of this document: the open regime $d_3\nmid d_2$, equivalently
$\rho_2\in(0,e_3)$.**

**D0.6 (windows).** $p_i:=x^i/d_i$ (arcwise), $x_3:=x^3$,
$x':=e_1p_1+e_2p_2+x_3$,
$$w(a):=\bigl(\rho_2(1-p_2(a))-\rho_1p_1(a)\bigr)^+,\qquad
\ell(a):=\bigl(\rho_2p_2(a)-\rho_1(1-p_1(a))\bigr)^+ .$$
For a fixed $s$–$t_3$ path $P_3$: $\beta_a:=x'_a-e_3\mathbf 1_{P_3}(a)$,
$$n_{\mathrm{lo}}(a):=\Bigl\lceil\tfrac{\max(0,\ \beta_a+\ell(a)-c)}{c}\Bigr\rceil,
\qquad n^0_{\mathrm{lo}}(a):=\Bigl\lceil\tfrac{\max(0,\ x'_a+\ell(a)-c)}{c}\Bigr\rceil$$
(the **discounted** and **undiscounted** lower bounds; $n^0_{\mathrm{lo}}$ is
the $P_3$-free version, $n_{\mathrm{lo}}\le n^0_{\mathrm{lo}}$).
Supplies: $b:=(q{+}1)\mathbf 1_s-q\mathbf 1_{t_1}-\mathbf 1_{t_2}$ and (for
$m=1$) $\tilde b:=(q{+}2)\mathbf 1_s-q\mathbf 1_{t_1}-\mathbf 1_{t_2}-\mathbf 1_{t_3}$.
An arc is **thin** if $x_a<d_3$. ("Thin" is used below only with this exact
meaning.)

---

## §1. Elementary flow facts (complete proofs)

**Lemma F1 (arc-load bound).** A nonnegative conservative $s$–$t$ flow $f$ of
value $F$ on a DAG satisfies $f_a\le F$ for every arc, and decomposes as a
nonnegative combination of directed $s$–$t$ paths of total weight $F$.
*Proof.* Standard flow decomposition: repeatedly extract a path from
$\operatorname{supp}(f)$ from $s$ to $t$ (exists while $f\ne0$: follow
positive out-arcs from $s$; conservation and acyclicity force arrival at $t$;
acyclicity guarantees termination), subtract the bottleneck. No cycles remain
because $D$ has none. Each arc's load is the sum of weights of the paths
through it, hence $\le F$. $\square$
**Dependencies:** none. **Assumptions:** DAG. **Unproved claims used:** none.

**Lemma F2 (crossing identity).** For any conservative flow $f$ with
$\operatorname{div}(f)=\sum_v\lambda_v\mathbf 1_v$ and any $S\subseteq V$:
$f(\delta^+(S))-f(\delta^-(S))=\lambda(S):=\sum_{v\in S}\lambda_v$.
*Proof.* Sum $\operatorname{div}(f)(v)$ over $v\in S$: arcs with both ends in
$S$ cancel; arcs of $\delta^+(S)$ contribute $+f_a$; arcs of $\delta^-(S)$
contribute $-f_a$. $\square$
**Dependencies:** none. **Assumptions:** none (not even acyclicity).

**Lemma F3 (path crossings).** Let $P$ be a directed $u$–$v$ path,
$S\subseteq V$. Then $|P\cap\delta^+(S)|-|P\cap\delta^-(S)|=
\mathbf 1[u\in S]-\mathbf 1[v\in S]$. Consequences used later:
(o) if $\delta^+(S)=\emptyset$ then
$|P\cap\delta^-(S)|=\mathbf 1[v\in S]-\mathbf 1[u\in S]$ — a path starting
outside a successor-closed $S$ enters it exactly once if it ends in $S$ and
never otherwise, and a path starting inside never enters;
(a) if $\delta^+(S)=\{a\}$ and $u\in S$:
$|P\cap\delta^-(S)|\le\mathbf 1[a\in P]$;
(b) if $\delta^+(S)=\{a\}$ and $u\notin S$:
$|P\cap\delta^-(S)|\le\mathbf 1[a\in P]+\mathbf 1[v\in S]$.
*Proof.* $P$ is a simple path (a DAG path visits distinct vertices);
apply F2 to $f=\mathbf 1_P$, $\lambda=\mathbf 1_u-\mathbf 1_v$ for the first
identity. For (a): exits of $P$ from $S$ all use arcs of $\delta^+(S)=\{a\}$,
and a simple path uses $a$ at most once, so $|P\cap\delta^+(S)|\le\mathbf
1[a\in P]$; entries $=$ exits $+\mathbf 1[v\in S]-\mathbf 1[u\in S]\le$ exits
(as $u=s\in S$), giving (a). For (b): entries $=$ exits
$+\mathbf 1[v\in S]\le\mathbf 1[a\in P]+\mathbf 1[v\in S]$. $\square$
**Dependencies:** F2.

**Lemma U (unreachability).** If $S$ is successor-closed and $s\in S$, then
every $v\notin S$ is unreachable from $s$; consequently $x_a=x'_a=\ell_a=
w_a-w_a=0$... precisely: $x^i_a=0$ for all $i$ and $x'_a=\ell(a)=0$,
$\beta_a=0$, and $n_{\mathrm{lo}}(a)=n^0_{\mathrm{lo}}(a)=0$ for every
$a\in\delta^-(S)$; moreover all terminals lie in $S$ and $b(S)=\tilde b(S)=0$.
*Proof.* A path $s\to v$ with $v\notin S$ must use an arc of
$\delta^+(S)=\emptyset$: none exists. A commodity path through
$a\in\delta^-(S)$ visits $\operatorname{tail}(a)\notin S$ — impossible; hence
$x^i_a=0$ (F1 decomposition), so $p_i(a)=0$, $x_3(a)=0$, $x'_a=0$, and
$\ell(a)=(0-\rho_1)^+=0$. $P_3$ never visits $V\setminus S$ (it is an
$s$-path), so $\mathbf 1_{P_3}=0$ on $\delta^-(S)$ and $\beta_a=0$; the
ceilings of $\max(0,-c)/c$ vanish. Terminals are reachable from $s$
(a commodity flow of positive value ends there; F1), so $t_i\in S$ and
$b(S)=(q{+}1)-q-1=0$, $\tilde b(S)=(q{+}2)-q-1-1=0$. $\square$
**Dependencies:** F1. **Note.** This lemma repairs the $s\in S$ hole found by
the audit in L1/L1′ (audits/global/GAPS.md #G1).

**Theorem H (Gale–Hoffman, integral form; cited).** Let $\ell,u:A\to
\mathbb Z\cup\{+\infty\}$ with $0\le\ell\le u$, and $b:V\to\mathbb Z$ with
$b(V)=0$. The system $\{n\in\mathbb Z^A:\ \ell\le n\le u,\
\operatorname{div}(n)=b\}$ is feasible **iff** for every $S\subseteq V$:
$b(S)\le u(\delta^+(S))-\ell(\delta^-(S))$.
*Source:* Hoffman's circulation theorem with the standard transshipment
reduction and integral form; see Schrijver, *Combinatorial Optimization*
(2003), Theorem 11.2 and Corollary 11.2f. Schrijver uses the opposite
divergence convention, so the displayed form follows by taking complements.
The exact sign conversion, the transshipment reduction, and the
\(+\infty\)-upper-bound extension are proved in
[`../../ExternalInputs/Proof.md`](../../ExternalInputs/Proof.md#e02-gale--hoffman-integral-bounded-transshipment).
Necessity is F2 plus the bounds. This is classical and used as stated; it is
the only imported feasibility theorem in this document.

**Convention.** All Hoffman applications below verify the condition for
EVERY $S\subseteq V$, splitting by (a) $\delta^+(S)$ containing a
$u=\infty$ arc (condition vacuous), (b) the placement of $s$, and (c) the
placement of each terminal. No case is discharged by symmetry unless the
symmetry is exhibited.

---

## §2. Scalar window algebra (complete proofs)

**Lemma AL (window inequalities).** Pointwise on every arc:
1. $0\le p_i(a)\le1$ and $x_3(a)\le e_3$  [F1 applied to $x^i$];
2. $\ell(a)\le\rho_2p_2(a)\le\rho_2$ and $w(a)\le\rho_2(1-p_2(a))\le\rho_2$
   [drop a nonnegative subtrahend from each clipped expression];
3. $x_a-x'_a=\rho_1p_1(a)+\rho_2p_2(a)\ \in[0,\rho_1+\rho_2]$
   [$x=\sum(e_i+\rho_i)p_i$ with $\rho_3=0$; $x_3=e_3p_3$];
4. $w(a)+\rho_1p_1(a)+\rho_2p_2(a)\ge\rho_2$
   [$w\ge\rho_2(1-p_2)-\rho_1p_1$ unclipped; add];
5. $x'_a+\ell(a)\le x_a$  [by 2 and 3: $\ell\le\rho_2p_2\le x-x'$];
6. on $\operatorname{supp}(n^0_{\mathrm{lo}})$:
   $n^0_{\mathrm{lo}}(a)<\dfrac{x'_a+\ell(a)}{c}\le\dfrac{x_a}{c}$, and the
   sharper $n^0_{\mathrm{lo}}(a)<\dfrac{x_a-\rho_1p_1(a)}{c}$
   [$\lceil z\rceil<z+1$ with $z=(x'+\ell-c)/c>0$; then 5; for the sharper
   form: if $\ell(a)>0$ then $x-(x'+\ell)=\rho_1p_1+\rho_2p_2-\rho_2p_2
   +\rho_1(1-p_1)=\rho_1\ge\rho_1p_1$; if $\ell(a)=0$ then
   $x-(x'+\ell)=\rho_1p_1+\rho_2p_2\ge\rho_1p_1$];
7. $x_a\ge\rho_1p_1(a)$ [3 and $x'\ge0$]; and $x_a<\rho_2\Rightarrow w(a)>0$
   [if $w(a)=0$ then $\rho_2(1-p_2)\le\rho_1p_1\le\rho_1x_a/d_1
   <\rho_1\rho_2/d_1$, while $x<\rho_2$ gives $p_2<\rho_2/d_2$ so
   $1-p_2>c/d_2$ and $\rho_2(1-p_2)>\rho_2c/d_2\ge\rho_2\rho_1/d_1$ because
   $cd_1\ge\rho_1d_2$ ($c>\rho_1$, $d_1\ge d_2$) — contradiction].
Each bracket is the complete proof of its line.
**Dependencies:** F1. **Assumptions:** open regime only where $\rho_2>0$ is
used (line 7).

**Lemma AL8 (ultrathin).** (a) $n^0_{\mathrm{hi}}(a)=0\iff x'_a<w(a)\iff
x_a<\rho_2$ (with $n^0_{\mathrm{hi}}:=\lfloor(x'+c-w)/c\rfloor^+$).
(b) If $m\ge2$ and $x_a<d_3$ then $n^0_{\mathrm{lo}}(a)=0$.
(c) If $m=1$ and $x_a<d_3$ then $n^0_{\mathrm{lo}}(a)\le1$.
*Proof.* (a) $n^0_{\mathrm{hi}}=0\iff x'+c-w<c\iff x'<w$. If $w>0$:
$x'<w\iff x'+\rho_1p_1+\rho_2p_2<\rho_2$ (add AL.3 to the unclipped $w$)
$\iff x<\rho_2$. If $w=0$: $x'<w$ is impossible ($x'\ge0$), and $x<\rho_2$
forces $w>0$ by AL.7 — so both sides are false. (b) $x'\le x<e_3$ (AL.5,
thinness) and $\ell\le\rho_2<e_3$ (AL.2, D0.5), so
$x'+\ell<2e_3\le c$ and the ceiling vanishes. (c) $x'+\ell<e_3+\rho_2<2c$
($m=1$: $e_3=c$), so the ceiling is $\le1$. $\square$

---

## §3. The lower systems L1 / L1′

**Theorem L1 ($m\ge2$).** For every $s$–$t_3$ path $P_3$ (and also for the
undiscounted bounds $n^0_{\mathrm{lo}}$ with no $P_3$), the system
$\{n\in\mathbb Z^A,\ n\ge n_{\mathrm{lo}},\ \operatorname{div}(n)=b\}$ is
feasible when $m\ge2$.
*Proof.* By Theorem H (with $u\equiv+\infty$) it suffices to verify, for every
$S\subseteq V$ with $\delta^+(S)=\emptyset$ (otherwise
$u(\delta^+(S))=\infty$): $b(S)+n_{\mathrm{lo}}(\delta^-(S))\le0$ rewritten
as $n_{\mathrm{lo}}(\delta^-(S))\le-b(S)$.
*Case $s\in S$:* Lemma U gives $n_{\mathrm{lo}}\equiv0$ on $\delta^-(S)$ and
$b(S)=0$: condition holds with equality.
*Case $s\notin S$:* $-b(S)=q\mathbf 1[t_1\in S]+\mathbf 1[t_2\in S]=:R(S)$.
Atomic steps:
 1. $p_i(\delta^-(S))=\mathbf 1[t_i\in S]$ and $x_3(\delta^-(S))=
    e_3\mathbf 1[t_3\in S]$ — F2 for each commodity flow, using
    $\delta^+(S)=\emptyset$ and $s\notin S$.
 2. $\mathbf 1_{P_3}(\delta^-(S))=\mathbf 1[t_3\in S]$ — F3 with
    $\delta^+(S)=\emptyset$.
 3. Hence $\beta(\delta^-(S))=x'(\delta^-(S))-e_3\mathbf 1_{P_3}(\delta^-(S))
    =cR(S)$ — combine 1–2 with $x'=e_1p_1+e_2p_2+x_3$, $e_1=qc$, $e_2=c$.
 4. $\ell(\delta^-(S))\le\rho_2\,p_2(\delta^-(S))=\rho_2\mathbf 1[t_2\in S]$
    — AL.2 and step 1.
 5. Let $T:=\{a\in\delta^-(S):n_{\mathrm{lo}}(a)>0\}$. On $T$:
    $n_{\mathrm{lo}}(a)<(\beta_a+\ell_a)/c$ — as AL.6 with $\beta$ in place
    of $x'$ (same ceiling bound; positivity of the argument holds on $T$).
 6. $\beta(T)\le\beta(\delta^-(S))+e_3\mathbf 1[t_3\in S]$ — arcs of
    $\delta^-(S)\setminus T$ have $\beta\ge0$ except $P_3$-arcs where
    $\beta\ge x'-e_3\ge-e_3$ (AL: $x'\ge0$), and by step 2 there is at most
    one $P_3$-arc in $\delta^-(S)$, present only if $t_3\in S$.
 7. Summing 5 over $T$ and using 6, 4:
    $n_{\mathrm{lo}}(\delta^-(S))=n_{\mathrm{lo}}(T)
    <R(S)+\bigl(e_3\mathbf 1[t_3\in S]+\rho_2\mathbf 1[t_2\in S]\bigr)/c$
    if $T\neq\emptyset$; if $T=\emptyset$ the sum is $0\le R(S)$ directly.
 8. $(e_3+\rho_2)/c<2e_3/c\le1$ — $\rho_2<e_3$ (D0.5/Lemma R) and
    $c=me_3\ge2e_3$ ($m\ge2$). Hence
    $n_{\mathrm{lo}}(\delta^-(S))<R(S)+1$, and both sides being integers,
    $n_{\mathrm{lo}}(\delta^-(S))\le R(S)$. $\square$
**Dependencies:** H, U, F1–F3, AL. **Assumptions:** open regime, $m\ge2$,
DAG. **Unproved claims used:** none.
**Downstream:** construction ($m\ge2$); units-of-$n$; FINAL-CAP.
*(For the undiscounted variant drop step 2's discount; step 6 is then
unnecessary since $x'\ge0$, and step 7's bound improves.)*

**Theorem L1′ ($m=1$).** Let $m=1$ (so $e_3=e_2=c$),
$\tilde n_{\mathrm{lo}}:=n^0_{\mathrm{lo}}$. Then
(a) $\{\tilde n\ge\tilde n_{\mathrm{lo}},\ \operatorname{div}(\tilde n)=
\tilde b\}$ is integrally feasible; (b) every feasible $\tilde n$ decomposes
into $q{+}2$ unit $s$-paths of which exactly one, $\pi$, ends at $t_3$
(if $t_3 = t_1$ or $t_3 = t_2$, choose the decomposition first and designate
one unit ending there as $\pi$); and $n:=\tilde n-\mathbf 1_\pi\ge0$
satisfies $\operatorname{div}(n)=b$ and the **hard lower windows**
$c\,n_a+e_3\mathbf 1_\pi(a)\ge x'_a+\ell(a)-c$ on every arc.
*Proof.* (a) As L1: the $s\in S$ case is Lemma U ($\tilde b(S)=0$); for
$s\notin S$, $-\tilde b(S)=q\mathbf 1[t_1\in S]+\mathbf 1[t_2\in S]+\mathbf
1[t_3\in S]=:\tilde R(S)$, steps 1,4,5 as before (no discount, $x'\ge0$, so
step 6 is vacuous), $x'(\delta^-(S))=c\tilde R(S)$ (here $e_3=c$), and
step 7 gives $\tilde n_{\mathrm{lo}}(\delta^-(S))<\tilde R(S)+\rho_2/c
<\tilde R(S)+1$. (b) $\tilde n\ge\tilde n_{\mathrm{lo}}\ge0$ is a
nonnegative integral flow with $\operatorname{div}=\tilde b$; F1-style
decomposition (per terminal: value $q$ to $t_1$, $1$ to $t_2$, $1$ to $t_3$)
yields the units; subtracting the $t_3$-unit leaves
$\operatorname{div}(n)=b$ and $n\ge0$. The window: $c\,n_a+e_3\mathbf
1_\pi(a)=c\,\tilde n_a\ge c\,\tilde n_{\mathrm{lo}}(a)\ge x'_a+\ell(a)-c$ by
the ceiling definition. $\square$
**Dependencies:** H, U, F1–F3, AL. **Unproved claims used:** none.

---

## §4. Single-cap Hoffman analysis

**Setup.** Fix $P_3$ and a single arc $a^\ast$ with a cap
$\kappa\in\mathbb Z_{\ge0}$: the system
$\mathcal C(\kappa):=\{n\ge n_{\mathrm{lo}},\ n_{a^\ast}\le\kappa,\
\operatorname{div}(n)=b\}$. Call this cap **compatible** when
$n_{\mathrm{lo}}(a^\ast)\le\kappa$. Compatibility is mandatory whenever
infeasibility is converted into a Hoffman cut: without it, the lower/upper
box is invalid at $a^\ast$, and infeasibility may be only the local
contradiction $n_{\mathrm{lo}}(a^\ast)>\kappa$.

**Lemma M (master inequality $(\dagger)$).** Suppose $m\ge2$ (so L1 holds)
the cap is compatible, and $\mathcal C(\kappa)$ is infeasible. Then some
$S\subseteq V$ has
$\delta^+(S)=\{a^\ast\}$ and $b(S)+n_{\mathrm{lo}}(\delta^-(S))\ge\kappa+1$,
and every such $S$ satisfies
$$\beta_{a^\ast}\ \ge\ (\kappa+1)c\ -\ \varepsilon e_3\ -\
\rho_2\bigl(p_2(a^\ast)+\mathbf 1[t_2\in S]-\mathbf 1[s\in S]\bigr),
\tag{$\dagger$}$$
where $\varepsilon:=|P_3\cap\delta^-(S)|$ obeys
$\varepsilon\le\mathbf 1[a^\ast\in P_3]$ if $s\in S$ and
$\varepsilon\le\mathbf 1[a^\ast\in P_3]+\mathbf 1[t_3\in S]$ if $s\notin S$;
the inequality is strict when $n_{\mathrm{lo}}(\delta^-(S))>0$.
*Proof.* Compatibility makes the finite upper bound at $a^\ast$ at least
the lower bound there; all other upper bounds are $+\infty$, and the lower
bounds are nonnegative. Theorem H therefore applies. Infeasibility produces
$S$ with
$b(S)>u(\delta^+(S))-n_{\mathrm{lo}}(\delta^-(S))$; finiteness of
$u(\delta^+(S))$ forces $\delta^+(S)\subseteq\{a^\ast\}$; if
$\delta^+(S)=\emptyset$ the condition is L1's (which holds), so
$\delta^+(S)=\{a^\ast\}$ and (integers) $b(S)+n_{\mathrm{lo}}(\delta^-(S))
\ge\kappa+1$. Now:
 1. $\beta(\delta^-(S))=\beta_{a^\ast}-c\,b(S)$ — F2 for $\beta$
    ($\operatorname{div}(\beta)=c\,b$: check $\operatorname{div}(x')=
    (e_1{+}e_2{+}e_3)\mathbf 1_s-e_1\mathbf 1_{t_1}-e_2\mathbf 1_{t_2}
    -e_3\mathbf 1_{t_3}$ and $\operatorname{div}(e_3\mathbf 1_{P_3})
    =e_3(\mathbf 1_s-\mathbf 1_{t_3})$), with $\delta^+(S)=\{a^\ast\}$.
 2. $p_2(\delta^-(S))=p_2(a^\ast)+\mathbf 1[t_2\in S]-\mathbf 1[s\in S]$
    — F2 for $p_2$.
 3. $\ell(\delta^-(S))\le\rho_2\,p_2(\delta^-(S))$ — AL.2.
 4. On $T:=\operatorname{supp}(n_{\mathrm{lo}})\cap\delta^-(S)$:
    $n_{\mathrm{lo}}<(\beta+\ell)/c$ (as L1 step 5); off $T$ within
    $\delta^-(S)$: $\beta\ge-e_3\mathbf 1_{P_3}$, and the number of
    $P_3$-arcs in $\delta^-(S)$ is $\varepsilon$ with the stated bounds by
    F3(a),(b) applied with the single exit $a^\ast$.
 5. Chain: $\kappa+1\le b(S)+n_{\mathrm{lo}}(T)
    \le b(S)+\bigl(\beta(T)+\ell(T)\bigr)/c$ (strict if $T\ne\emptyset$)
    $\le b(S)+\bigl(\beta(\delta^-(S))+\varepsilon e_3
    +\ell(\delta^-(S))\bigr)/c$
    $\le b(S)+\bigl(\beta_{a^\ast}-c\,b(S)+\varepsilon e_3
    +\rho_2p_2(\delta^-(S))\bigr)/c$; the $b(S)$ cancels; multiply by $c$
    and rearrange to $(\dagger)$. If $T=\emptyset$,
    $\kappa+1\le b(S)$ and step 1 with $\beta(\delta^-(S))\ge
    -\varepsilon e_3$ gives $\beta_{a^\ast}\ge c(\kappa+1)-\varepsilon e_3$,
    which implies $(\dagger)$ since the $\rho_2$-term is
    $\rho_2\,p_2(\delta^-(S))\ge0$ by step 2. $\square$
**Dependencies:** H, L1, U, F2, F3, AL. **Unproved claims used:** none.

**Theorem TC (thin-cap, $m\ge2$).** Let $m\ge2$ and let $a^\ast$ be thin
($x_{a^\ast}<d_3$). Then $\mathcal C(1+\mathbf 1[a^\ast\in P_3])$ is
feasible; i.e. a thin arc is never forced above $1+\mathbf 1[a^\ast\in P_3]$
units.
*Proof.* Suppose $\mathcal C(\kappa)$ infeasible, $\kappa=1+j$,
$j:=\mathbf 1[a^\ast\in P_3]$. Thinness gives
$\beta_{a^\ast}\le x'_{a^\ast}\le x_{a^\ast}<e_3$ (AL.5), and AL8 gives
$n^0_{\mathrm{lo}}(a^\ast)=0$. Since
$0\le n_{\mathrm{lo}}(a^\ast)\le n^0_{\mathrm{lo}}(a^\ast)$, this cap is
compatible.
By Lemma M with the $\varepsilon$-bounds:
*Case $s\in S$:* $\varepsilon\le j$ and
$p_2(a^\ast)+\mathbf 1[t_2\in S]-1\le1$, so $(\dagger)$ gives
$e_3>\beta_{a^\ast}\ge(2+j)c-je_3-\rho_2$. With $c\ge2e_3$ and
$\rho_2<e_3$: $(2+j)c-je_3-\rho_2\ge 4e_3+2je_3-je_3-e_3\ge3e_3$,
contradiction ($e_3>3e_3$ is false — i.e. the assumed infeasibility is
impossible).
*Case $s\notin S$:* $\varepsilon\le j+1$ and
$p_2(a^\ast)+\mathbf 1[t_2\in S]\le2$, so
$e_3>(2+j)c-(j{+}1)e_3-2\rho_2\ge4e_3+2je_3-je_3-e_3-2e_3=e_3+je_3\ge e_3$
— contradiction. $\square$
**Dependencies:** M, AL. **Unproved claims used:** none.
**Scope note (superseded local route).** This single-cap computation proves
the $m=1$, $s\in S$ witness class but not the $s\notin S$ class. The later
CAP-M1 theorem proves simultaneous unit caps on all thin arcs by a different
absorbed-system Hoffman argument. The `t1dzig` counterexample concerns an
extra unit cap on a **mid** arc and does not refute the thin-cap statement;
see `Counterexamples.md` K05.

**Theorem SC (split-cap impossibility, $m\ge2$).** Define the discounted
upper count
$$n^{P_3}_{\mathrm{hi}}(a):=
\max\!\left\{\left\lfloor
\frac{\beta_a+c-w(a)}c\right\rfloor,0\right\}.$$
Let $m\ge2$, and let $a^\ast$ satisfy
$n^{P_3}_{\mathrm{hi}}(a^\ast)\le q$ (an "overflow-capped" arc). If
$\mathcal C(q)$ has a Hoffman witness $S\ni s$, then a contradiction
follows; hence every such witness has $s\notin S$.
*Proof.* In both the positive-floor and zero-truncation branches,
$$\beta_{a^\ast}<
c\,n^{P_3}_{\mathrm{hi}}(a^\ast)+w(a^\ast)
\le qc+w(a^\ast).$$
For the positive-floor branch this is
$z<\lfloor z\rfloor+1$ with
$z=(\beta+c-w)/c$; when the maximum truncates to zero,
$\lfloor z\rfloor\le0$ gives $z<1$ and hence $\beta<w$.

Apply Lemma M with $\kappa=q$, $s\in S$, and
$\varepsilon\le j:=\mathbf 1[a^\ast\in P_3]$. The bracket in
$(\dagger)$ is at most $p_2(a^\ast)$: it equals $p_2(a^\ast)$ when
$t_2\in S$ and equals $p_2(a^\ast)-1$ otherwise. Therefore
$$
\beta_{a^\ast}\ge
(q+1)c-je_3-\rho_2p_2(a^\ast).
$$
Combining the strict upper and weak lower bounds gives
$$
c<w(a^\ast)+\rho_2p_2(a^\ast)+je_3
\le \rho_2(1-p_2(a^\ast))+\rho_2p_2(a^\ast)+je_3
=\rho_2+je_3.
$$
Since $0\le j\le1$, $\rho_2<e_3$, and $2e_3\le c$, the right-hand side is
strictly below $2e_3\le c$, a contradiction. $\square$
**Dependencies:** M, AL. **Unproved claims used:** none.
**Scope correction.** No $m=1$ conclusion is asserted here. The historical
$m=1$, $a^\ast\notin P_3$ add-on invoked Lemma M outside its $m\ge2$
hypothesis and therefore had no valid proof. Any later $m=1$ use must cite
the absorbed cap theorem rather than SC.
**Interpretation.** In the $m\ge2$ regime, cap failures at discounted
overflow arcs force $s\notin S$ witnesses. The residual danger is part of
the open joint-selection problem, not silently discharged here.

**Corollary SC-A (arithmetic split lemma).** Let $n\in\mathbb Z^A$,
let $O'\subseteq A$ satisfy $n_a\le q$ for every $a\in O'$, and let
$R$ be an $s$--$t_2$ path. Put
$h_a:=c(n_a-\mathbf 1_R(a))$. For every $a\in O'\cap R$,
$h_a<e_1$. Consequently a rule of the form
$h_a=e_1\Rightarrow a\in Q$ cannot force $Q$ through an arc of
$O'\cap R$.
*Proof.* For $a\in O'\cap R$, $\mathbf 1_R(a)=1$ and $n_a\le q$, so
$$h_a=c(n_a-1)\le c(q-1)<cq=e_1,$$
where the strict inequality uses $c>0$. The final sentence is the
contrapositive of the displayed strict inequality. $\square$
**Dependencies:** D0.5 only. **Unproved claims used:** none.
**Scope.** This lemma assumes the cap $n_a\le q$ on $O'$; it does not prove
that a construction obtains those caps.

**Lemma B (single-exit bridge mass).** If $\delta^+(S)=\{a\}$ and $s\in S$
then $x_a\ge\sum_{t_i\notin S}d_i+x(\delta^-(S))\ge\sum_{t_i\notin S}d_i$;
consequently any routing in which $S(a)\subseteq\{i:t_i\notin S\}$ has
$y_a\le x_a$ (no upper damage at $a$), while every commodity with
$t_i\notin S$ necessarily has $a\in P_i$.
*Proof.* F2 per commodity: $x^i(\delta^+(S))-x^i(\delta^-(S))
=d_i\mathbf 1[t_i\notin S]$; sum and use $x^i(\delta^-(S))\ge0$;
$x_a=x(\delta^+(S))$. A path to $t_i\notin S$ exits $S$ (F3) through the
only exit $a$. The load bound: $y_a=\sum_{i\in S(a)}d_i\le
\sum_{t_i\notin S}d_i\le x_a$. $\square$
**Dependencies:** F2, F3. **Note.** The hypothesis
"$S(a)\subseteq\{i:t_i\notin S\}$" (no excursion through $a$) is NOT
established anywhere for general routings; where used it is an explicit
assumption (Part XVIII item 3).

---

## §5. Damage algebra and the sufficiency layer

**Lemma DA (exact damage characterization).** For any routing and arc:
$y_a-x_a\le d_1\iff x_a\ge\sum_{i\in S(a)}d_i-d_1$. In particular upper
final-goodness at $a$ is EQUIVALENT to: $x_a\ge d_2$ if $S(a)=\{1,2\}$;
$x_a\ge d_3$ if $S(a)=\{1,3\}$; $x_a\ge d_2+d_3-d_1$ if $S(a)=\{2,3\}$;
$x_a\ge d_2+d_3$ if $S(a)=\{1,2,3\}$; and no condition if $|S(a)|\le1$
(then $\sum_{S(a)}d_i\le d_1$). The lower side:
$x_a-y_a\le d_1\iff x_a\le d_1+\sum_{i\in S(a)}d_i$.
*Proof.* $y_a=\sum_{i\in S(a)}d_i$ by D0.4; rearrange. $\square$
**Dependencies:** none. *(This is C9; the "(iii) thresholds" below refer to
exactly these four conditions.)*

**Theorem LS (lower-side theorem, audited form).** Let $n\in\mathbb Z^A_{\ge0}$
with $\operatorname{div}(n)=b$, let $\pi$ be an $s$–$t_3$ path, and suppose
the **hard lower windows** hold:
$$c\,n_a+e_3\mathbf 1_\pi(a)\ \ge\ x'_a+\ell(a)-c\qquad\text{for every }a.
\tag{L}$$
Let $Q:s\to t_1$, $R:s\to t_2$ be paths with
$\mathbf 1_Q+\mathbf 1_R\le n$ arcwise. Then the routing $(Q,R,\pi)$ has no
lower damage: $y_a-x_a\ge-d_1$ for every arc.
*Proof.* By Theorem UN(3) below (whose proof is independent of this one),
$\mathbf 1_Q+\mathbf 1_R\le n$ already implies
(ii′) $n_a\le q+\mathbf 1_R(a)$ and (ii) $n_a-\mathbf 1_R(a)=q\Rightarrow
a\in Q$. Fix an arc $a$; write $\mathbf 1_Q,\mathbf 1_R,\mathbf 1_\pi$ for
the indicators at $a$. Atomic steps:
 1. $y_a-x_a=e_1\mathbf 1_Q+c\mathbf 1_R+e_3\mathbf 1_\pi-x'_a
    +\rho_1(\mathbf 1_Q-p_1)+\rho_2(\mathbf 1_R-p_2)$ — expand
    $y=\sum(e_i{+}\rho_i)\mathbf 1_{P_i}$, $x=\sum(e_i{+}\rho_i)p_i$
    ($\rho_3=0$, $x_3=e_3p_3$).
 2. Substituting (L) as a lower bound on $e_3\mathbf 1_\pi$
    ($e_3\mathbf 1_\pi\ge x'+\ell-c-c\,n_a$):
    $y_a-x_a\ge e_1\mathbf 1_Q+c\mathbf 1_R+\ell-c-c\,n_a
    +\rho_1(\mathbf 1_Q-p_1)+\rho_2(\mathbf 1_R-p_2)$.
 3. $\ell\ge\rho_2p_2-\rho_1(1-p_1)$ (unclipped bound):
    $y_a-x_a\ge e_1\mathbf 1_Q+c\mathbf 1_R-c-c\,n_a+\rho_1\mathbf 1_Q
    +\rho_2\mathbf 1_R-\rho_1$.
 4. The target $y_a-x_a\ge-d_1=-e_1-\rho_1$ therefore follows from
    $$c\,n_a\ \le\ e_1(\mathbf 1_Q+1)+\rho_1\mathbf 1_Q
    +(c+\rho_2)\mathbf 1_R-c. \tag{4}$$
 5. Case $a\in Q\cap R$: (ii′) gives $n_a\le q+1$;
    (4) reads $c(q{+}1)\le2e_1+\rho_1+\rho_2$, i.e.
    $c\le e_1+\rho_1+\rho_2$, true since $e_1=qc\ge c$.
 6. Case $a\in Q\setminus R$: (ii′) gives $n_a\le q$; (4) reads
    $cq\le 2e_1+\rho_1-c$, i.e. $c\le e_1+\rho_1$, true.
 7. Case $a\in R\setminus Q$: if $n_a=q+1$ then (ii′) forces
    $\mathbf 1_R=1$ ✓ but then $n_a-\mathbf 1_R=q$ and (ii) forces
    $a\in Q$ — contradiction; so $n_a\le q$ and (4) reads
    $cq\le e_1+\rho_2$, true ($e_1=qc$... $cq\le qc+\rho_2$ ✓).
 8. Case $a\notin Q\cup R$: if $n_a\ge q$ then — sub-case $n_a=q+1$:
    (ii′) forces $\mathbf 1_R=1$, contradiction; sub-case $n_a=q$: (ii)
    forces $a\in Q$, contradiction — so $n_a\le q-1$ and (4) reads
    $c(q{-}1)\le e_1-c$, an equality. $\square$
**Dependencies:** UN(3), AL, D0.5–D0.6. **Unproved claims used:** none.
**Audit note.** The pre-audit statement listed hypotheses (i)+(ii) only; the
case $a\in Q\setminus R$, $n_a=q{+}1$ breaks that version (audits/global/GAPS.md #G2). The
repair is (ii′), which Theorem UN(3) supplies for free.

**Theorem SUF (sufficiency).** If additionally the routing satisfies the
DA thresholds on every arc (upper side), then it is final-good.
*Proof.* DA (upper) + LS (lower). $\square$

**Lemma CI (consistency identities).** Let $(n,Q,R,\pi)$ satisfy
$\mathbf 1_Q+\mathbf 1_R\le n$ and the upper window
$\sigma_a:=c\,n_a+e_3\mathbf 1_\pi(a)-x'_a\le c-w(a)$ at an arc $a$. Then:
(a) $a\in Q\cap R\Rightarrow x_a\ge d_2$;
(b) $a\in Q\cap\pi$ or $a \in R\cap\pi\Rightarrow x_a\ge e_3+\rho_2\ge d_3$.
Hence the DA thresholds hold automatically at upper-window-satisfying arcs
for the patterns $\{1,2\},\{1,3\},\{2,3\}$ — the thresholds can bind only on
window-violating arcs. *(The triple threshold $x\ge d_2+d_3$ needs
$\sigma_a\le c-w$ AND $n_a\ge2$: then
$x'\ge c\cdot2+e_3-c+w=c+e_3+w$ and $x\ge c+e_3+\rho_2=d_2+d_3$ — same
computation as (b).)*
*Proof.* (a) $a\in Q\cap R$ gives $n_a\ge2$, so
$x'_a\ge c\,n_a+e_3\mathbf 1_\pi-c+w(a)\ge 2c-c+w=c+w$; by AL.3–AL.4,
$x_a=x'_a+\rho_1p_1+\rho_2p_2\ge c+w+\rho_1p_1+\rho_2p_2\ge c+\rho_2=d_2$.
(b) $a\in Q\cap\pi$ (or $R\cap\pi$) gives $n_a\ge1$ and
$\mathbf 1_\pi=1$: $x'_a\ge c+e_3-c+w=e_3+w$, so
$x_a\ge e_3+w+\rho_1p_1+\rho_2p_2\ge e_3+\rho_2\ge d_3$ (AL.4;
$d_3=e_3$). $\square$
**Dependencies:** AL. **Unproved claims used:** none.

---

## §6. Path-selection layer

**Theorem TP (two-path selection).** Let $n\in\mathbb Z^A_{\ge0}$,
$\operatorname{div}(n)=b$, and $O'\subseteq\{a:n_a\le q\}$. Then there are
paths $Q:s\to t_1$, $R:s\to t_2$ with $\mathbf 1_Q+\mathbf 1_R\le n$ and
$Q\cap R\cap O'=\emptyset$.
*Proof.* Auxiliary network: capacities $u_a:=\min(n_a,1)$ for $a\in O'$,
$u_a:=\min(n_a,2)$ for $a\notin O'$; add vertex $T$ and arcs
$t_1\to T$, $t_2\to T$ of capacity 1. Seek an integral $s$–$T$ flow of value
2. By max-flow–min-cut (integral capacities), it exists iff every
$W\ni s$, $T\notin W$ has $u(\delta^+(W))+|\{i\in\{1,2\}:t_i\in W\}|\ge2$.
Terminal-placement cases (Part VII discipline; note $u_a\ge1$ whenever
$n_a\ge1$, and $b(W)=q+1-q\mathbf 1[t_1\in W]-\mathbf 1[t_2\in W]$):
 - $t_1,t_2\in W$: the two $T$-arcs give capacity 2. ✓
 - $t_1\in W,\ t_2\notin W$: $T$-arc of $t_1$ gives 1; if graph capacity were
   0 then $n\equiv0$ on $\delta^+(W)$, but F2 gives
   $n(\delta^+(W))\ge b(W)=1$ — contradiction; so total $\ge2$. ✓
 - $t_2\in W,\ t_1\notin W$: symmetric computation, $b(W)=q\ge1$. ✓
   (Symmetry used: exchange the roles of $t_1,t_2$ and of the values
   $q,1$; the two computations are displayed, not elided.)
 - $t_1,t_2\notin W$: $b(W)=q+1\ge2$, so $n(\delta^+(W))\ge q+1$. If
   $u(\delta^+(W))\le1$, at most one arc of $\delta^+(W)$ has $n_a\ge1$
   (as $u\ge\min(n,1)$), and that arc carries $n_a\ge q+1$; if $a\in O'$
   this contradicts $n_a\le q$; if $a\notin O'$ then
   $u_a=\min(n_a,2)=2>1$ — contradiction. ✓
The integral value-2 flow decomposes (the auxiliary graph is a DAG: adding a
sink below terminals creates no cycle) into two unit $s$–$T$ paths; the unit
$T$-arc capacities force one through $t_1\to T$ (its graph part is $Q$) and
one through $t_2\to T$ ($R$). On any arc,
$\mathbf 1_Q+\mathbf 1_R\le f_a\le u_a\le n_a$; on $O'$, $u\le1$ forbids
sharing. $\square$
**Dependencies:** max-flow–min-cut (integral; classical), F1, F2.
**Unproved claims used:** none.

**Theorem UN (units-of-$n$).** Let $n\in\mathbb Z^A$, $n\ge\max(n_{\mathrm{lo}},0)$,
$\operatorname{div}(n)=b$, and let $Q:s\to t_1$, $R:s\to t_2$ be ANY paths
with $\mathbf 1_Q+\mathbf 1_R\le n$. Then:
 1. (tight sets) If $S$ is successor-closed, $s\notin S$, and
    $n_{\mathrm{lo}}(\delta^-(S))=R(S)$, then $n_a=n_{\mathrm{lo}}(a)$ for
    every $a\in\delta^-(S)$.
 2. For every successor-closed $S$ with $s\notin S$:
    $\sum_{\delta^-(S)}\max(n_{\mathrm{lo}},\mathbf 1_Q+\mathbf 1_R)\le R(S)$.
 3. $\{Q,R\}$ extends to a path decomposition of $n$; along ANY $(Q,R)$ with
    $\mathbf 1_Q+\mathbf 1_R\le n$:
    $n_a\le q+\mathbf 1_R(a)$ arcwise, and
    $n_a-\mathbf 1_R(a)=q\Rightarrow a\in Q$.
*Proof.*
 1. F2: $n(\delta^-(S))=R(S)$ ($\delta^+(S)=\emptyset$, $s\notin S$,
    $-b(S)=R(S)$). With $n\ge n_{\mathrm{lo}}$ arcwise and equal sums, each
    term is equal (finite family; if some $n_a>n_{\mathrm{lo}}(a)$ the sums
    would differ — the Layer-4 Lean lemma).
 2. Pointwise $\max(n_{\mathrm{lo}},\mathbf 1_Q+\mathbf 1_R)\le
    \max(n_{\mathrm{lo}},n)=n$; sum and apply F2 as in 1.
 3. $n':=n-\mathbf 1_Q-\mathbf 1_R\ge0$ has
    $\operatorname{div}(n')=b-(\mathbf 1_s-\mathbf 1_{t_1})
    -(\mathbf 1_s-\mathbf 1_{t_2})=(q{-}1)(\mathbf 1_s-\mathbf 1_{t_1})$,
    so by F1 it decomposes into $q{-}1$ unit $s$–$t_1$ paths; together with
    $Q,R$ this is a decomposition $\mathcal D$ of $n$ into $q{+}1$ units.
    (a) If $n_a=q{+}1$: the $q{+}1$ units of $\mathcal D$ cross $a$ with
    total multiplicity $n_a=q{+}1$, each at most once (simple paths), so
    every unit crosses $a$ — in particular $R$ and $Q$. Hence
    $n_a=q{+}1\Rightarrow\mathbf 1_R(a)=1$, i.e.
    $n_a\le q+\mathbf 1_R(a)$ always (for $n_a\le q$ it is trivial).
    (b) If $n_a-\mathbf 1_R(a)=q$: either $n_a=q{+}1$, $a\in R$ — then by
    (a) every unit, in particular $Q$, crosses $a$; or $n_a=q$, $a\notin R$
    — the $q$ units of $\mathcal D\setminus\{R\}$ cross $a$ with total
    multiplicity $q$, each at most once, so all of them, in particular $Q$,
    cross $a$. $\square$
**Dependencies:** F1, F2. **Unproved claims used:** none.
**Remark.** (3) holds for arbitrary $(Q,R)$ dominated by $n$ — the audit
verified that the decomposition-extension is automatic, which is what lets
Theorem LS drop the extra hypothesis.

*(Manuscript continues in §§7–11: witness theorem and the one-way reduction;
subtraction theorem; FINAL-CAP with full case tables; structural lemmas;
open obligations. See MANUSCRIPT part 2, appended below.)*

---

## §7. The T3 system, the fractional witness, and the one-way reduction

**D7.1 (native T3 system).** For a fixed instance, flow, and the fixed
commodity decomposition, the **T3 system** has variables: an integral
$n\ge0$ with $\operatorname{div}(n)=b$; unit integral $s$–$t_1$, $s$–$t_2$,
$s$–$t_3$ flows $Q,R,\pi$ (on a DAG these are exactly path indicators);
subject to, on every arc $a$:
- (L) $\ c\,n_a+e_3\pi_a\ \ge\ x'_a+\ell(a)-c$;
- (i) $\ Q_a+R_a\le n_a$;
- (ii-row) $\ n_a-Q_a-R_a\le q-1$;
- (iii) $\ Q_a+R_a\le1$ if $x_a<d_2$;\ \ $Q_a+\pi_a\le1$ if $x_a<d_3$;\ \
  $R_a+\pi_a\le1$ if $x_a<d_2+d_3-d_1$;\ \ $Q_a+R_a+\pi_a\le2$ if
  $x_a<d_2+d_3$.
Its **LP relaxation** replaces integrality by nonnegative fractional flows
(values 1 for $Q,R,\pi$).

**Theorem W (fractional witness).** The LP relaxation is feasible for every
open-regime instance and flow: the point
$(n,Q,R,\pi):=(qp_1+p_2,\ p_1,\ p_2,\ x_3/e_3)$ satisfies every row.
*Proof.* Divergences: $p_i$, $x_3/e_3$ are unit flows to their terminals;
$\operatorname{div}(qp_1+p_2)=b$. (L): $c(qp_1+p_2)+e_3(x_3/e_3)
=e_1p_1+e_2p_2+x_3=x'\ge x'+\ell-c$ iff $\ell\le c$, true by AL.2 and
$\rho_2<e_3\le c$. (i): $p_1+p_2\le qp_1+p_2$. (ii-row):
$(q{-}1)p_1\le q-1$. (iii), row by row, using AL.1:
if $x_a<d_2$: $p_1+p_2\le(d_1p_1+d_2p_2)/d_2\le x_a/d_2<1$;
if $x_a<d_3$: $p_1+x_3/e_3\le(d_1p_1+x_3)/d_3\le x_a/d_3<1$;
if $x_a<d_2+d_3-d_1\ (\le d_3)$: $p_2+x_3/e_3\le x_a/d_3<1$;
if $x_a<d_2+d_3$: suppose $p_1+p_2+x_3/e_3\ge2$ at $a$; the minimum of
$d_1p_1+d_2p_2+d_3(x_3/d_3)$ over the box $[0,1]^3$ with coordinate sum
$\ge2$ is attained loading the two cheapest coordinates fully
(the objective is linear with ordered coefficients $d_1\ge d_2\ge d_3$),
giving $x_a\ge d_2+d_3$ — contradiction. $\square$
**Dependencies:** F1 (for $p_i\le1$), AL. **Unproved claims used:** none.

**Theorem RED (one-way reduction).** If the T3 system (integral) is feasible
for a given flow, then a final-good routing exists for that flow. Hence: if
for every open-regime instance and flow the T3 system has no LP/IP gap
(equivalently, by Theorem W, is IP-feasible), then Conjecture 1 holds at
$k=3$.
*Proof.* Take an integral solution. $Q,R,\pi$ are unit integral flows on a
DAG: their supports contain paths $s\to t_i$; taking those paths only
shrinks the left sides of (i),(iii) — retain the names. (i) is hypothesis
$\mathbf 1_Q+\mathbf 1_R\le n$; (L) holds; Theorem LS gives the lower side.
The (iii) rows are exactly the DA thresholds; Theorem SUF finishes.
(The row (ii-row) is not needed for this direction — Theorem UN(3) supplies
the full-value discipline from (i) alone.) $\square$
**Dependencies:** W, LS, UN, SUF, DA. **Unproved claims used:** none.

**Status box (Part IV discipline).** RED is a ONE-WAY implication:
$$\text{native no-gap}\ \Longrightarrow\ \text{Conjecture 1 at }k=3.$$
The converse — that a final-good routing yields a T3-feasible
$(n,Q,R,\pi)$, i.e. that the reduction is an equivalence — is **Open**
(audits/global/GAPS.md #G6). Pre-audit claims of "$k=3\iff$ native no-gap" and of
"reformulation-invariance" of the open kernel are therefore withdrawn; the
no-gap property is one sufficient route. The empirical facts (native system
never gapped in 160 scans + 1,647 direct IP decisions; gaps exist at
inflated thresholds $\mu\ge3/2$) are **Computational evidence; not a
proof**, and the inflated-gap witnesses only constrain proof strategies for
the no-gap route.

---

## §8. The subtraction theorem (audited, simplified)

**Theorem SUB.** For every arc $a$ and $k\in\mathbb Z_{\ge1}$:
if $x'_a+\ell(a)>kc$ — in particular if $n_{\mathrm{lo}}(a)\ge k$, or
$n^0_{\mathrm{lo}}(a)\ge k$, or ($m=1$) $\tilde n_{\mathrm{lo}}(a)\ge k$ —
then $x_a>kc$. Consequently:
1. $k\ge1$: $x_a>c\ge e_3=d_3$ (so the $\{1,3\}$ and $\{2,3\}$ thresholds
   hold at $a$);
2. $k\ge2$: $x_a>2c\ge c+\rho_2=d_2$ (the $\{1,2\}$ threshold holds);
3. $k\ge2$ and $m\ge2$: $x_a>2c\ge c+e_3+\rho_2=d_2+d_3$ (triple
   threshold; uses $c\ge2e_3>e_3+\rho_2$);
4. $k\ge3$ (any $m$): $x_a>3c>c+e_3+\rho_2=d_2+d_3$.
*Proof.* AL.5: $x_a\ge x'_a+\ell(a)>kc$. Each numbered consequence is one
comparison, shown inline; all use $\rho_2<e_3\le c$ (D0.5, Lemma R).
For $n_{\mathrm{lo}}(a)\ge k$: the ceiling gives $\beta_a+\ell_a>kc$ and
$\beta_a\le x'_a$. $\square$
**Dependencies:** AL. **Unproved claims used:** none.
**Audit note.** The pre-audit proof ran an elaborate per-case cancellation;
the audit found the entire theorem is AL.5. The pre-audit slot-count
bookkeeping survives in the corollary below.

**Corollary SUB-T (tight-entry safety).** Let $S$ be successor-closed,
$s\notin S$, tight ($n_{\mathrm{lo}}(\delta^-(S))=R(S)$), and let $n$ be any
feasible flow of §3's system, $(Q,R)$ dominated by $n$, and (for $m=1$)
$\pi$ a unit of $\tilde n$. Then every co-location of two or three of
$\{Q,R,\pi\}$ on an arc of $\delta^-(S)$ satisfies its DA threshold.
*Proof.* By UN(1), $n=n_{\mathrm{lo}}$ on $\delta^-(S)$. Case
$\{Q,R\}$ at $a$: $2\le n_a=n_{\mathrm{lo}}(a)$, SUB.2. Case $\{Q,\pi\}$ or
$\{R,\pi\}$ at $a$: $Q$ (or $R$) gives $n_{\mathrm{lo}}(a)\ge1$; SUB.1
covers both thresholds ($d_3$ and $d_2+d_3-d_1\le d_3$). Case triple at
$a$: for $m\ge2$, $n_{\mathrm{lo}}(a)\ge2$ (from $Q,R$) and SUB.3; for
$m=1$, $\tilde n_a\ge3$ and tightness in the absorbed system gives
$\tilde n_{\mathrm{lo}}(a)\ge3$, SUB.4. $\square$
**Dependencies:** UN, SUB. **Scope.** Entering arcs of tight sets ONLY.
Discretionary co-location on non-tight arcs is Open (F4/F5); see §11.

---

## §9. FINAL-CAP

*The $m=1$ chains below were re-verified line-by-line by the audit (they
pre-date it); the $m\ge2$ proof is* `[AUDIT-NEW — pending external review]`
*and closes former frontier item F1. Falsify-first record: 1,110 flows,
exhaustive exact cut enumeration, zero violations, positive control fired
(`audits/2026-07-23/verification/fc_check.py`) —* **Computational evidence; not a proof** *(the
proof is below).*

**Theorem FC.** For every open-regime instance and flow:
- ($m\ge2$) $\ \{n\in\mathbb Z^A:\ n\ge n^0_{\mathrm{lo}},\ n_a\le1$ on thin
  arcs, $\operatorname{div}(n)=b\}$ is feasible.
- ($m=1$) $\ \{\tilde n\in\mathbb Z^A:\ \tilde n\ge\tilde n_{\mathrm{lo}},\
  \tilde n_a\le1$ on thin arcs, $\operatorname{div}(\tilde n)=\tilde b\}$
  is feasible.

*Proof.* Pointwise consistency of the bounds on thin arcs: AL8(b) ($m\ge2$:
$n^0_{\mathrm{lo}}=0\le1$), AL8(c) ($m=1$: $\tilde n_{\mathrm{lo}}\le1$).
By Theorem H it suffices to refute the existence of a violating set: an
$S\subseteq V$ with $b(S)+\mathrm{lo}(\delta^-(S))>u(\delta^+(S))$ (with
$\mathrm{lo}$ the relevant lower-bound vector). Finiteness of
$u(\delta^+(S))$ forces every exit arc thin; write $k:=|\delta^+(S)|$, so
$u(\delta^+(S))=k$ and the violation reads
$$b(S)+\mathrm{lo}(\delta^-(S))\ \ge\ k+1. \tag{V}$$
If $k=0$, (V) is the successor-closed condition refuted by Theorem
L1/L1′ (undiscounted variant for $m\ge2$). So $k\ge1$. Throughout, the
thin-exit mass bound is
$$x(\delta^+(S))<k\,d_3 \tag{TH}$$
(each exit arc has $x_a<d_3$; $k\ge1$ makes the sum strict).
We now enumerate the placements of $s$ (Part VII); within each, the
placements of $t_1,t_2,t_3$ are carried symbolically via indicators, which
is exact (no case is merged).

**Case $m=1$, $s\in S$.** Indicators $o_i:=\mathbf 1[t_i\notin S]$. Then
$\tilde b(S)=(q{+}2)-q(1{-}o_1)-(1{-}o_2)-(1{-}o_3)=q\,o_1+o_2+o_3=:B$, and
by F2 per commodity plus $d_1=qc+\rho_1$, $d_2=c+\rho_2$, $d_3=c$:
$$x(\delta^+(S))-x(\delta^-(S))=\textstyle\sum_{t_i\notin S}d_i
=cB+\rho_1o_1+\rho_2o_2\ \ge\ cB. \tag{M1}$$
Sub-case $\tilde n_{\mathrm{lo}}\equiv0$ on $\delta^-(S)$: (V) gives
$B\ge k+1$; but (TH)+(M1): $k c=k\,d_3>x(\delta^+(S))\ge cB\ge c(k{+}1)$ —
contradiction. Sub-case otherwise: AL.6 summed over
$\delta^-(S)$ (terms off the support are dropped;
$x-\rho_1p_1\ge0$ by AL.7):
$\tilde n_{\mathrm{lo}}(\delta^-(S))<x(\delta^-(S))/c$, strictly. Then
$$k+1\ \overset{(V)}{\le}\ B+\tilde n_{\mathrm{lo}}(\delta^-(S))
\ <\ B+\frac{x(\delta^-(S))}{c}
\ \overset{(M1)}{\le}\ B+\frac{x(\delta^+(S))-cB}{c}
\ =\ \frac{x(\delta^+(S))}{c}\ \overset{(TH)}{<}\ k,$$
a contradiction ($k+1<k$).

**Case $m=1$, $s\notin S$.** Indicators $i_j:=\mathbf 1[t_j\in S]$;
$\tilde b(S)=-(q\,i_1+i_2+i_3)=:-B'$. F2:
$x(\delta^-(S))-x(\delta^+(S))=\sum_{t_j\in S}d_j
=cB'+\rho_1i_1+\rho_2i_2$, so with (TH):
$$x(\delta^-(S))<k\,c+cB'+\rho_1i_1+\rho_2i_2. \tag{M2}$$
If $\tilde n_{\mathrm{lo}}\equiv0$ on $\delta^-(S)$: (V) reads
$-B'\ge k+1$, impossible ($B'\ge0$, $k\ge1$). Otherwise, the sharpened AL.6
($\tilde n_{\mathrm{lo}}<(x-\rho_1p_1)/c$ pointwise on the support;
$x-\rho_1p_1\ge0$ everywhere by AL.7) and F2 for $p_1$
($p_1(\delta^-(S))\ge i_1$, as $s\notin S$):
$$\tilde n_{\mathrm{lo}}(\delta^-(S))
<\frac{x(\delta^-(S))-\rho_1i_1}{c}
\overset{(M2)}{<}\ k+B'+\frac{\rho_2 i_2}{c}.$$
Then (V): $k+1\le-B'+\tilde n_{\mathrm{lo}}(\delta^-(S))
<k+\rho_2i_2/c\le k+\rho_2/c<k+1$ (as $\rho_2<e_3=c$) — contradiction.

**Case $m\ge2$, $s\in S$.** $o_i$ as above; now $b$ has no $t_3$ entry:
$b(S)=(q{+}1)-q(1{-}o_1)-(1{-}o_2)=q\,o_1+o_2=:B_2$, and
$$x(\delta^+(S))-x(\delta^-(S))=\sum_{t_i\notin S}d_i
=cB_2+\rho_1o_1+\rho_2o_2+d_3o_3\ \ge\ cB_2. \tag{M3}$$
Sub-case $n^0_{\mathrm{lo}}\equiv0$ on $\delta^-(S)$: (V): $B_2\ge k+1$;
(TH)+(M3): $k\,d_3>x(\delta^+(S))\ge cB_2\ge c(k{+}1)>d_3(k{+}1)$
(using $c\ge d_3$) — contradiction. Otherwise (AL.6 summed):
$$k+1\ \le\ B_2+n^0_{\mathrm{lo}}(\delta^-(S))
\ <\ B_2+\frac{x(\delta^-(S))}{c}
\ \overset{(M3)}{\le}\ B_2+\frac{x(\delta^+(S))-cB_2}{c}
\ =\ \frac{x(\delta^+(S))}{c}
\ \overset{(TH)}{<}\ \frac{k\,d_3}{c}=\frac{k}{m}\ \le\ k,$$
contradiction.

**Case $m\ge2$, $s\notin S$.** $i_j$ as above; $b(S)=-(q\,i_1+i_2)=:-B_3$.
F2: $x(\delta^-(S))=x(\delta^+(S))+qc\,i_1+\rho_1i_1+c\,i_2+\rho_2i_2
+d_3i_3<k\,d_3+c(B_3)+\rho_1i_1+\rho_2i_2+d_3i_3$ by (TH). If
$n^0_{\mathrm{lo}}\equiv0$ on $\delta^-(S)$: (V) reads $-B_3\ge k+1$,
impossible. Otherwise, sharpened AL.6 with $p_1(\delta^-(S))\ge i_1$:
$$n^0_{\mathrm{lo}}(\delta^-(S))
<\frac{x(\delta^-(S))-\rho_1 i_1}{c}
<\frac{k\,d_3}{c}+B_3+\frac{\rho_2i_2+d_3i_3}{c}
\le\frac{k}{m}+B_3+\frac{1}{m}+\frac{1}{m}$$
(using $\rho_2<d_3=c/m$ and $i_2,i_3\le1$). Then (V):
$k+1<-B_3+B_3+ (k+2)/m=(k{+}2)/m\le(k{+}2)/2\le k+1$ for every $k\ge0$
— contradiction (the last comparison: $k+2\le2k+2$). $\square$

**Formal verification.** `FinalCap.lean` defines the optional upper bound
$u_a=1$ on thin arcs and $u_a=+\infty$ otherwise, proves bound
compatibility, and verifies the extended Hoffman condition for every
finite vertex set.  It formalizes separately: an infinite-cap exit; no
exit (L1/L1′); nonempty all-thin exit sets; zero/nonzero incoming lower
support; $s\in S$/$s\notin S$; and all terminal indicators.  The resulting
declarations `finalCap_m_ge_two` and `finalCap_m_eq_one` compile without
`sorry`.  The formal argument in fact never uses the open-regime
inequality $\rho_2>0$ (only $\rho_2<d_3$), so it proves the explicitly
recorded slightly stronger scope.

**Dependencies:** H, L1, L1′, U, F1, F2, AL, AL8. **Assumptions:** open
regime; DAG; fixed decomposition. **Unproved claims used:** none.
**Downstream if false:** thin-cap construction, §10's assembly state; NOT
the $k=2$ layer.

**Corollary FC-C (thin co-location control).**
($m=1$) Choose $\tilde n$ as in FC.  Regard $\tilde n$ as the nonnegative
integral multiflow with $q$ units ending at $t_1$, one at $t_2$, and one at
$t_3$.  Integral path extraction in the DAG gives a $t_3$-path $\pi$ whose
arcs all have positive $\tilde n$-flow.  Hence
$n:=\tilde n-\mathbf 1_\pi\ge0$, and divergence subtraction gives
$\operatorname{div}(n)=b$.  Apply TP to this exact residual carrier to
obtain labelled $Q,R$ with
$\mathbf 1_Q+\mathbf 1_R\le n$.  Therefore, arcwise,
$$
\mathbf 1_Q+\mathbf 1_R+\mathbf 1_\pi
\le n+\mathbf 1_\pi=\tilde n.
$$
On a thin arc FC gives $\tilde n_a\le1$, so the total multiplicity of
$Q,R,\pi$ is at most one.  In particular no pair among them shares a thin
arc.

($m\ge2$) Choose the ordinary carrier $n$ from FC and apply TP to obtain
labelled $Q,R$ dominated by it.  On every thin arc,
$\mathbf 1_Q+\mathbf 1_R\le n_a\le1$, so $Q,R$ cannot share that arc.
The separately chosen $\pi$ is not dominated by this ordinary carrier and
is therefore not controlled in this regime; that is the distinct open
$\pi$-avoidance obligation. $\square$

**Formal verification.** `FinalCap.lean` proves the full optional-upper
Hoffman cut condition and constructs both capped carriers.
`ThinCoLocation.lean` performs the labelled selection above, including the
$m=1$ unit extraction and residual-divergence calculation, and proves the
three pairwise non-sharing conclusions without `sorry`.

---

## §10. Structural lemmas (audited survivors)

**Lemma ASH (acyclicity shield — all-terminals-outside form ONLY).** Let
$S\ni s$, $\delta^+(S)=\{a\}$, and $t_1,t_2,t_3\notin S$. Then $x\equiv0$,
$x'\equiv0$, $\ell\equiv0$, $\beta\equiv0$, $n_{\mathrm{lo}}\equiv0$ on
$\delta^-(S)$, and $x_a=d_1+d_2+d_3$.
*Proof.* Suppose $x^i_{a'}>0$ for some $a'=(u,v)\in\delta^-(S)$. By F1 a
commodity path $W$ ($s\to t_i$) uses $a'$. $W$ starts in $S$ and visits
$u\notin S$, so it exits $S$ before $u$; every exit uses the unique exit
arc $a$. After $v\in S$, $W$ must reach $t_i\notin S$: it exits again
through $a$. A simple path cannot use $a$ twice — contradiction. Hence
$x\equiv0$ on $\delta^-(S)$, and the window/bound quantities vanish as in
Lemma U ($P_3$ likewise cannot re-enter: it would need $a$ twice by F3(a)).
Finally $x_a=x(\delta^+(S))=\sum_id_i+x(\delta^-(S))=\sum_id_i$ by F2.
$\square$
`AcyclicityShield.lean` formalizes the pathwise crossing-count argument,
its transfer through the explicit F02 decompositions, every asserted
derived zero, and the exact exit load.
**Dependencies:** F1, F2, F3. **Unproved claims used:** none.
**Warning (Part XVIII.3).** With any terminal INSIDE $S$ the conclusion is
FALSE (counterexample $s\to u\to t_2$, $S=\{s,t_2\}$); no argument below may
cite this lemma without checking all three terminals are outside. The
ranked graph, simple path, cut equalities, and positive re-entry are encoded
exactly in `AcyclicityShield.lean` and written out in
`Counterexamples.md` (K23).

**Lemma DC (distinct thin exits).** Let $S\ni s$ have all exit arcs thin.
If $t_1,t_2,t_3\notin S$ then $|\delta^+(S)|\ge4$. If exactly two terminals
are outside $S$ then $|\delta^+(S)|\ge3$; explicitly, each pair gives
crossing demand $d_1+d_2$, $d_1+d_3$, $d_2+d_3$, and each exceeds $2d_3$
(using $d_1\ge d_2>d_3$, the open regime). If exactly one terminal is
outside, $|\delta^+(S)|\ge2$ when that terminal is $t_1$ or $t_2$
($d_1\ge d_2>d_3$).
*Proof.* F2: $x(\delta^+(S))\ge\sum_{t_i\notin S}d_i$; thinness:
$x(\delta^+(S))<|\delta^+(S)|\,d_3$; compare. $\square$
`DistinctThinExits.lean` formalizes the general mass inequality and all
three stated placement clauses.  In particular, the open-regime premise is
used explicitly to derive $d_2>d_3$ rather than being hidden in “compare.”

**Lemma CH (chain lemma, core).** Let $F=\mathbf 1_{W_1}+\mathbf 1_{W_2}+
\mathbf 1_{W_3}$ be a sum of three directed paths in $D$. Then
$Y:=\{a:F_a=2\}$ is totally ordered by the relation
$a\prec b:\iff\operatorname{head}(a)$ reaches $\operatorname{tail}(b)$ or
$\operatorname{head}(a)=\operatorname{tail}(b)$ (equivalently: some
directed walk traverses $a$ then $b$).
*Proof.* (Comparability) $a,b\in Y$: the paths through $a$ (two of three)
and through $b$ (two of three) intersect. More explicitly, if their two
index sets were disjoint, their union would contain four distinct elements
of $\{1,2,3\}$, which is impossible. Thus a common simple directed path
contains both distinct arcs; its list order puts one before the other and
the intervening subpath proves the corresponding reachability.
(Irreflexivity) $a\prec a$ would join the head of $a$ back to its tail;
appending $a$ gives a directed closed walk, contradicting the topological
rank of the DAG. Consequently $a\prec b$ and $b\prec a$ cannot both hold,
because transitivity would give $a\prec a$. (Transitivity)
$a\prec b\prec c$: concatenate
$\operatorname{head}(a)\rightsquigarrow\operatorname{tail}(b)$, the arc
$b$, and $\operatorname{head}(b)\rightsquigarrow\operatorname{tail}(c)$.
$\square$
`ChainLemma.lean` verifies the path-list comparability argument, the exact
three-path support pigeonhole statement by exhaustive zero/one path-flow
cases, rank-based irreflexivity, transitivity, and the resulting strict
total order on the load-two arcs.
**Note.** Only this core is proved. The pre-audit application ("$\pi$ rides
the whole chain compatibly with all other constraints") is not a theorem
and is not used below. CH does supply support-internal segments between
successive load-two arcs. It does not supply a support-internal final
segment from the last such arc to $t_3$, nor does it show that the spliced
path can be designated as the $t_3$ unit while preserving the carrier caps
and every labelled sharing restriction. That exact application is K26/G14
and remains open; its later covering formulation is Q2-09.

**Lemma ZS (Z-forcing, single-crossing, $s\in S$ scope).** Let
$Z^0\subseteq A$ consist of thin arcs, and let $S$ satisfy
$\delta^+(S)\subseteq Z^0$, $|\delta^+(S)|=1$, $s\in S$. Then
$b(S)+n_{\mathrm{lo}}(\delta^-(S))\le0<1$: $S$ does not certify
infeasibility of capping $n\equiv0$ on $Z^0$.
*Proof.* If some $t_i\notin S$: Lemma B gives $x_a\ge d_i\ge d_3$ at the
single exit arc $a$ — contradicting thinness of $a\in Z^0$. So all
terminals lie in $S$, whence $b(S)=0$. If an entering arc $a'$ had
$n^0_{\mathrm{lo},a'}\ne0$, nonnegativity and integrality would give
$n^0_{\mathrm{lo},a'}\ge1$. AL.6 gives
$c\,n^0_{\mathrm{lo},a'}<x_{a'}$, hence $x_{a'}>c$. On the other hand F2,
with the source and every terminal inside, gives
\[
 \sum_{\delta^-(S)}x=\sum_{\delta^+(S)}x=x_a<d_3\le c.
\]
Every entering load is nonnegative, so $x_{a'}\le
\sum_{\delta^-(S)}x\le c$, a contradiction. Thus every entering lower
count is zero and the displayed Hoffman left side is exactly zero.
$\square$
`ZForcing.lean` verifies the demand-placement step, unique-exit mass
identity, pointwise vanishing of every entering lower count, exact supply
sum, and the resulting equality and strict non-violation forms.
**Dependencies:** B, F2, AL.6. **Scope.** $s\in S$ ONLY; the
$s\notin S$ case is **Open** (audits/global/GAPS.md #G5). Not on the critical path.

**Lemma X3M (third-commodity exit mass; narrow unblockability form).**
Let $s\in S$ and $t_3\notin S$, and suppose every arc of
$\delta^+(S)$ is thin. Then at least two distinct arcs of
$\delta^+(S)$ carry positive $x^3$-flow.
*Proof.* Apply F2 to commodity three alone:
\[
 \sum_{a\in\delta^+(S)}x^3_a-
 \sum_{a\in\delta^-(S)}x^3_a=d_3.
\]
The entering sum is nonnegative, so the outgoing $x^3$-mass is at least
$d_3$. Delete the zero $x^3$-summands. If no positive exit remained, the
sum would be zero. If exactly one positive exit $a$ remained, then
\[
 \sum_{\delta^+(S)}x^3=x^3_a\le x_a<d_3,
\]
where the weak inequality uses nonnegativity of the other commodity loads
and the strict inequality is thinness. Both alternatives contradict the
lower bound $d_3$. $\square$
`UnblockabilityMass.lean` verifies the single-commodity cut identity, the
zero-support reduction, and the exact cardinality bound on positive
third-commodity exits.
**Scope warning.** This lemma counts positive $x^3$ exits only. It says
nothing about which exits are occupied by selected paths, whether a slot is
label-compatible, or whether one path can cover several cuts.

---

## §11. The honest assembly state, and what remains

**What the proved layer yields today.** For every open-regime instance and
flow: FC provides a thin-capped carrier ($\tilde n$ or $n$); L1/L1′ provide
(L); LS+SUF reduce final-goodness of any candidate $(Q,R,\pi)$ dominated
appropriately to the four DA thresholds; FC-C kills every thin co-location
for $m=1$ and every $Q$/$R$ thin co-location for $m\ge2$; CI kills every
threshold on upper-window-satisfying arcs; SUB-T kills every threshold at
tight-set entries; TP arranges $Q\cap R$ avoidance on any prescribed
$O'\subseteq\{n\le q\}$.

**What is NOT proved (the complete list; see research/K3/JointSelection.md for the formal
statement and audits/global/GAPS.md for details).**
- **(F2/π-thin)** $m\ge2$: existence of $\pi$ avoiding thin arcs used by
  $Q$ or $R$ (equivalently, threshold rows involving $\pi$ on thin arcs).
- **(F4/forced-full)** arcs with $x_a<d_2$ where EVERY feasible $n$ has
  $n_a=q+1$: Theorem TP cannot exclude $Q\cap R$ there ($O'$ must be
  $\subseteq\{n\le q\}$), and the claim $x_a\ge d_2$ at such arcs is
  unproved (the old cycle argument is FALSE, Lemma ASH's warning).
- **(F5/T4)** discretionary triples: arcs with $n_a\ge2$,
  $n_{\mathrm{lo}}(a)\le1$ (resp. $\tilde n_a\ge3$,
  $\tilde n_{\mathrm{lo}}(a)\le2$), $x_a<d_2+d_3$: the exact
  joint-reselection closure is now K45 in `OpenFaces.md`; it remains open.
- **(historical F3/excursion mechanism)** a bound on backward
  ($\delta^-$-directed) usage of thin exits was asserted but never given
  definitions or quantifiers. K46 retires it as unformulated rather than
  treating it as a theorem. A future precise bound would be a new item and
  only one possible route toward exact K43/F2.
- The **joint** nature of the above: a simultaneous choice of
  $(n,Q,R,\pi)$ meeting all constraints at once (Part X: flow feasibility
  does not deliver labelled simultaneous paths). This is Deliverable G's
  central open theorem; per Part XI it may contain the full difficulty of
  $k=3$.

**Claim discipline.** $k=3$ is NOT proved. The $m=1$ case is NOT proved
(F4, F5 apply to it too — the pre-audit "$m=1$ COMPLETE" depended on the
false forced-full corollary). No statement in this section is a proof
obligation discharge; it is a map.

---

## §12. Session addendum (2026-07-23, post-audit): the capped-carrier dichotomy

*Results produced after the audit proper; each falsify-first tested.
Review status per item. Notation as §0; "mid" means $d_3\le x_a<d_2$.*

**Review record for Theorem FC ($m\ge2$).** Two independent adversarial
reviews (fresh-context, packet `REVIEW-PACKET-FC.md`) returned SOUND:
one reconstructed the proof independently and confirmed the
$\rho_1i_1$ refinement is necessary (the unrefined route fails at
$k=1$); the other re-derived every identity and ran an independent
1.3M-cut exact falsifier with live controls, zero violations. Both
correctly note the $k=0$ delegation to Theorem L1 (undiscounted), which
is proved in §3 with Lemma U. Status of FC upgraded:
**Proved on paper (audited; survived two independent adversarial
reviews).** The user's external review channel remains available as an
additional gate before publication-grade claims.

**Theorem V1Q2 (simultaneous mid caps, $m\ge2$, $q\ge2$).** For $m\ge2$
and $q\ge2$ the system
$$\{n\in\mathbb Z^A:\ n\ge n^0_{\mathrm{lo}},\ n_a\le1\text{ on thin},\
n_a\le q\text{ on mid},\ \operatorname{div}(n)=b\}$$
is feasible.

*Proof.* Give thin arcs upper bound $1$, mid arcs upper bound $q$, and
all arcs of load at least $d_2$ upper bound $+\infty$. Bounds are
pointwise compatible: AL8 gives $n^0_{\rm lo}=0$ on thin arcs; on a mid
arc, AL.5 and AL.6 give
\[
 n^0_{\rm lo}<x/c<d_2/c<2
\]
when the lower count is nonzero, hence its integral value is at most
$1\le q$.

It remains to check Hoffman. A cut with an infinite-capacity exit is
automatic. For a finite nonempty cut, let $k_t,k_m$ count its thin and
mid exits, put
\[
 B=b(S),\qquad L=n^0_{\rm lo}(\delta^-(S)),\qquad K=k_t+qk_m.
\]
Every exit has a strict load bound, so
\[
 x(\delta^+(S))<k_td_3+k_md_2. \tag{12.1}
\]
Suppose Hoffman fails. Integrality gives
\[
 K+1\le B+L. \tag{12.2}
\]
When $L>0$, sharpened AL.6 gives
\[
 cL<x(\delta^-(S))-\rho_1p_1(\delta^-(S)). \tag{12.3}
\]

If $s\in S$, the aggregate cut identity gives
$cB\le x(\delta^+)-x(\delta^-)$. Combining this with (12.3), or using
$L=0$ directly, yields
\[
 c(K+1)<k_td_3+k_md_2. \tag{12.4}
\]
Here $d_3\le c$, $d_2=c+\rho_2$, $\rho_2<c$, and $q\ge2$. Replacing
$q$ by $2$ only decreases the left side, but even then the left side
minus the right side is
\[
 k_t(c-d_3)+k_m(c-\rho_2)+c>0,
\]
contradicting (12.4).

If $s\notin S$, then $B=-qi_1-i_2$ for the terminal-inside indicators
$i_j$. If $L=0$, (12.2) contradicts $B\le0$. Otherwise the exact cut
identity and $p_1(\delta^-)\ge i_1$ cancel the $\rho_1i_1$ term in
(12.3), giving
\[
 c(K+1)
 <k_td_3+k_md_2+\rho_2i_2+d_3i_3
 \le k_td_3+k_md_2+\rho_2+d_3. \tag{12.5}
\]
Since $m\ge2$, $2d_3\le c$, while $\rho_2<d_3$. After again replacing
$q$ by $2$, the left side of (12.5) minus its final right side is
\[
 k_t(c-d_3)+k_m(c-\rho_2)+(c-\rho_2-d_3)>0,
\]
a contradiction. A cut with no exit is successor-closed and is covered
by L1's already proved cut inequality. Thus every Hoffman inequality
holds, and integral feasibility follows. $\blacksquare$
`SimultaneousCaps.lean` verifies the finite/infinite exit partition,
pointwise compatibility, strict mass bound, both source placements with
all terminal indicators, the successor-closed case, and the final
integral carrier theorem `v1q2`.

**Theorem CAP-M1 (absorbed caps, $m=1$).** For $m=1$ the system
$$\{\tilde n\ge\tilde n_{\mathrm{lo}},\ \tilde n\le1\text{ on thin},\
\tilde n\le q{+}1\text{ on mid},\ \operatorname{div}(\tilde n)=\tilde b\}$$
is feasible.

*Proof.* Use the same optional upper-bound construction as V1Q2, with
mid cap $q+1$ and absorbed supply $\tilde b$. Pointwise compatibility is
identical. For a finite nonempty cut write
\[
 \tilde B=\tilde b(S),\quad L=\tilde n_{\rm lo}(\delta^-(S)),\quad
 K=k_t+(q+1)k_m.
\]
Now $m=1$ gives $d_3=c$, so (12.1) becomes
\[
 x(\delta^+)<k_tc+k_m(c+\rho_2). \tag{12.6}
\]
A violation again gives $K+1\le\tilde B+L$.

For $s\in S$, the absorbed cut identity and (12.3) yield
$c(K+1)<k_tc+k_m(c+\rho_2)$ (with the same direct argument when
$L=0$). Since $q\ge1$, replacing $q+1$ by $2$ only weakens the left
side, whose excess over the right side is
$k_m(c-\rho_2)+c>0$.

For $s\notin S$, $\tilde B=-qi_1-i_2-i_3$, so $L=0$ is impossible.
The absorbed aggregate identity contains only residual terms
$\rho_1i_1+\rho_2i_2$; (12.3) and
$p_1(\delta^-)\ge i_1$ cancel the first. Hence
\[
 c(K+1)<k_tc+k_m(c+\rho_2)+\rho_2.
\]
After replacing $q+1$ by $2$, the left side exceeds the right by
$k_m(c-\rho_2)+(c-\rho_2)>0$. The zero-exit case is the absorbed L1′
successor-closed inequality. Hoffman therefore supplies the desired
integral carrier. $\blacksquare$
`SimultaneousCaps.lean` verifies the complete cut theorem `capM1_cut`
and the resulting graph-level carrier theorem `capM1`.

**Theorem NEG-V1 (refutation of the simultaneous caps at $q=1$,
$m\ge2$).** The $q=1$ case of V1Q2's system is INFEASIBLE in general:
for each of the demand triples $(5,5,2)$, $(7,7,3)$, $(11,11,4)$,
$(13,13,5)$ there is an explicit DAG ("zigzag", `t1zig.build_zig(K)`,
$K=11,15,8,9$) and an exact rational flow such that the cut
$S=\{$spine$\}\cup\{$terminals$\}$ has $b(S)=0$, all $K$ exits mid, and
entering $n^0_{\mathrm{lo}}$-mass $K{+}1$ — violating Hoffman by one
unit. Verified in exact arithmetic (`audits/2026-07-23/verification/t1zig.py`; certificates
`experiments/legacy/results/t1zig-cert-full.jsonl`). **Status: False (exact certificates).**
Structure of the witnesses: all terminals INSIDE $S$; the flow makes
$K{+}1$ excursions out of $S$ re-entering on arcs with
$x'+\ell>c$ while exiting through mid arcs just under $d_2$ — a
distributed obstruction: no single arc is forced above $q$
(per-arc probes: 0 failures in 588 flows), only the SIMULTANEOUS
capping fails. Consequence: for $m\ge2,q=1$ the $Q\cap R$ face cannot
be closed by "one capped carrier + Theorem TP"; the joint statement V3
(carrier and two-path flow chosen together) is the correct target and
remains open — empirically feasible on the zigzag witnesses and all
corpora (t3direct's 1,647-flow record subsumes it on random corpora).

A smaller self-contained certificate is now canonical. After clearing a
common denominator it has demands
$(346800,346800,122400)$, hence
$m=2$, $c=244800$, $q=1$, and
$\rho_1=\rho_2=102000$. Its violated cut has seven mid exits, eight
entering arcs with $n^0_{\rm lo}=1$, and $b(S)=0$, so the exact Hoffman
comparison is $8>7$. The complete 27-vertex, 41-arc flow table and formal
derivation are in `Counterexamples.md`; `CapCounterexamples.lean` verifies
the ranked DAG, all commodity balances, every window and cap calculation,
and the literal nonexistence theorem `negV1_infeasible`. The refutation
therefore no longer depends on trusting an optimization trace.

**The $\rho_2>c/2$ corner, unified (m=1).** The audit's forced-pairing
analysis shows: a mid arc $a$ can have $Q\cap R$ forced through it (cap
$\tilde n_a\le1$... precisely, the per-arc capped system infeasible)
only via witnesses with $s\notin S$, $t_2\in S$, and
$c<\rho_2(1+i_2)-\rho_1p_1(a)$ — requiring $\rho_2>c/2$. This is the
SAME corner as gap G3 (thin-cap, $m=1$, $s\notin S$) and as the
fat-capped triple count. For $\rho_2\le c/2$ ($d_2<\tfrac32d_3$
excluded... i.e. $d_2\le\tfrac32 d_3$ band): per-arc forcing is
impossible at every placement (Verified algebraically, both cases);
the m=1 obstruction concentrates entirely in
$d_2\in(\tfrac32d_3,2d_3)$. In all cases the $s\in S$ placement is
safe: a single-entry tight $t_3$-unreachable region forces
$x_a\ge d_1+d_2$ (Lemma B applied to $\delta^-(U_3)$ with
$\delta^+(U_3)=\emptyset$ — successor-closure of the
$t_3$-unreachable region is structural: no arc leaves it).

**S2X and the m=1 endgame (state at session close).** Define S2X ($m=1$):
caps $\tilde n\le1$ on thin, $\tilde n\le2$ on $d_3\le x<d_2+d_3$,
$\operatorname{div}=\tilde b$. If S2X is feasible then no triple
co-location can occur below the $d_2{+}d_3$ threshold (any triple needs
$\tilde n\ge3$), so the T4/F5 face VANISHES for $m=1$, and the entire
$m=1$ joint selection reduces to $\pi$-coverage of the $\tilde n{=}2$
mid chain. Status:
- q=1 main placements: proof chains derived (the $z$-telescope: waste
  $\ge\rho_2(t_ac-z_a)/c$ pointwise using $\rho_1\ge\rho_2$ and
  $p_1{+}p_2\le2$, against the commodity-3 exit budget
  $Z\le c\cdot\#$exits) — the $s\notin S$, $\ell>0$ branch remains to
  be written carefully. **Partially proved.**
- Falsification: fat-exit zigzag attack (`audits/2026-07-23/verification/t1fat.py`) found
  NO violation for $m=1$ at any $q$ — including the configurations the
  audit's own preliminary analysis predicted attackable at $q\ge2$,
  $\rho_1<\rho_2$; that prediction was WRONG (the commodity-1 crossing
  budget, neglected in the estimate, blocks it — for $m=1$,
  $d_1<d_2+d_3$ makes every commodity budget-binding). Recorded per
  policy rule 1: a falsified attack prediction is information.
  **Computational evidence; not a proof.**
- $\pi$-coverage progress (proved fragments): the $\tilde n{=}2$ arcs
  form a chain with supp($\tilde n$)-internal connectivity between
  consecutive members (CH + pigeonhole on 3 units); at the boundary of
  the $t_3$-unreachable region $U_3$ ($\delta^+(U_3)=\emptyset$
  structurally; $x^3\equiv0$ inside), a shared double entry has
  $\tilde n_{\mathrm{lo}}\ge2$, hence $x>2c\ge d_2$ (SUB) — boundary
  pairings are SAFE; the residual danger lives strictly inside $U_3$,
  which carries a pure 2-commodity flow — the $m=1$ endgame is
  therefore a $k=2$-type selection statement inside $U_3$. **Open**,
  precisely stated; candidate bridge to the proved $k=2$ machinery.

**Session-3 late results (s∉S adversary, `t1dzig.py`; certificates
`experiments/legacy/results/t1dzig-cert.jsonl`).**
- **S2X REFUTED for $m=1$, $q\ge2$** (killing regime): downstream
  zigzag cuts ($s\notin S$, $t_2\in S$ only, $b(S)=-1$) violate the
  2-capped system exactly for $(16,15,8)$ and $(12,11,6)$ — e.g.
  $\mathrm{lo_{in}}=12$ vs cap $8$. The Item-3 claim of
  REVIEW-PACKET-2 is therefore correctly scoped: **S2X survives (so
  far) only at $q=1$**, where all attack shapes to date (fat-exit
  $s\in S$ AND downstream $s\notin S$) produced zero violations.
  Consequence: for $m=1$, $q\ge2$ the T4/triples face CANNOT be closed
  by caps; it is genuinely a selection problem there.
  The canonical self-contained certificate now uses the smaller
  $(12,11,6)$, $K=2$, $E=2$ witness, scaled by $150$ to integral demands
  $(1800,1650,900)$ and integral commodity loads. Its cut has
  $\widetilde b(S)=-1$, entering lower counts $1,2,1,2$, and two
  S2X-capped exits, giving the literal Hoffman violation
  $-1+6>4$. `Counterexamples.md` gives the complete 15-vertex,
  19-arc table; `CapCounterexamples.lean` proves
  `s2x_m1_q_ge_two_claim_is_false`.
- **The $\rho_2>c/2$ corner is REALIZED as cap-infeasibility**
  (system PAIR1, $(12,11,6)$, $K=1$): mid arcs with FORCED
  $\tilde n=2$ via $s\notin S$ witnesses exist. Precisely, the extra
  **mid-arc** unit cap is false in the killing regime; this certificate
  does not concern thin arcs, whose simultaneous unit caps are supplied by
  CAP-M1. Per-arc
  pairing-safety at such arcs must come from $\pi$-coverage /
  $t_3$-reachability (in the realized witnesses $head(a^\ast)$ DOES
  reach $t_3$, so no forced pairing follows yet — whether forced
  $\tilde n=2$ can coexist with $t_3$-unreachability is now THE
  decisive open question for $m=1$; the U₃-boundary analysis (SUB at
  shared tight entries) says no at tight boundaries, and the general
  case is open).
- CAP-M1 (system A): zero violations across all downstream shapes —
  consistent with its proof.

**External review round (GPT-5.5, via user; REVIEW-PACKET-2) — verdicts
and corrections.**
- **Theorem V1Q2: no error found — Proved on paper (audited + external
  review).** Review gate complete (modulo the shared k=0/L1 dependency,
  proved in §3).
- **Theorem CAP-M1: no error found — Proved on paper (audited +
  external review).** Same dependency note.
- **S2X ($q{=}1$) STATUS CORRECTION — the two "closed" $s\in S$ cases
  are NOT proved as written.** The reviewer exhibited a scalar
  counterexample to the unrestricted per-arc telescope $(*)$
  ($x_a\ge ct+\rho_2(tc-z)/c$): at $c{=}1$, $\rho_1{=}\rho_2{=}0.4$,
  $p_1{=}p_2{=}0.9$, $z{=}0$: $t=2$, actual $x=2.52<2.8$ required.
  Verified by this audit: CORRECT. The $\ell>0$ branch loses
  $\ell_a(1+\rho_2/c)$ per arc, and the loss is only auto-recovered
  when $t-z/c\le1$ (in particular $t=1$). The audit's earlier text
  wrongly summed the $\ell=0$ estimate over ALL entering support arcs.
  **S2X reverts to Open in all cases** (local per-arc chains remain
  Verified algebraically; feasibility remains Computationally
  supported — zero violations at $q=1$ across all attack shapes).
  Repair direction (unproven): only $t\ge2$, $\ell>0$ arcs carry a
  deficit ($\le2\rho_2-\rho_1$ each); such arcs have $p_1+p_2$ near
  saturation and their count per cut is limited by the commodity-1/2
  crossing budgets — a charging argument against
  $p_1(\delta^-)\le p_1(\delta^+)+\mathbf 1[t_1\in S]$-type bounds is
  the designated route. Falsify-first before proving (the deficit
  arcs are realizable: the reviewer's scalars are flow-realizable
  a priori — build the gadget).

**S2X-q=1 repair: proved fragments and the designated proof plan
(post-external-review; labeled per policy — the plan is NOT a proof).**
Setting $m=1$, $q=1$ (so $\rho_1\ge\rho_2$; $D=3c+\rho_1+\rho_2$).
New PROVED per-arc facts (complete derivations; to enter §12 formally
after review):
1. (t-range) An entering-support arc has $t=\tilde n_{\mathrm{lo}}\le3$:
   $x'+\ell\le 2c+z+\rho_2\le3c+\rho_2<4c$.
2. (cost function) With $z:=x^3_a\le c$:
   $x_a>tc+\min\!\bigl(\rho_1,\ \rho_2(tc-z)/c\bigr)$ in ALL branches
   (the $\ell$-route waste is exactly $\rho_1$; the $\ell=0$ route
   $\rho_2(tc-z)/c$; both audited and reviewer-consistent). Moreover
   the $\ell$-route at $t=3$ forces $z>c-\rho_2$.
3. (deficit-arc $p_2$ bound — new, sharper) If $\ell_a>0$ and
   $t_a\ge2$ then $(c+\rho_1)p_1+(c+\rho_2)p_2>t_ac-z+\rho_1-c\cdot
   (t_a-2)\ldots$ in the two cases: $t=2$: $p_2>(c-z)/(c+\rho_2)$;
   $t=3$: $p_2>(2c-z)/(c+\rho_2)$. Consequently the dual multiplier
   $\mu=\rho_2/c$ on the $p_2$-crossing budget exactly covers the
   $\ell$-route deficit whenever $\rho_1\ge\rho_2$ (one-line check:
   $\mu(c-z)+\rho_2z/c=\rho_2\ge2\rho_2-\rho_1$; and $2\rho_2\ge
   3\rho_2-\rho_1$).
**Status of the count:** the multiplier assembly
$(\lambda_m,\lambda_z,\mu)=(1/(c{+}\rho_2),\ \rho_2/(c(c{+}\rho_2)),\
\rho_2/c)$ closes all thin/mid-exit configurations but LEAKS
$\rho_2/c$ per fat-low exit; fat-heavy configurations are excluded in
every concrete instantiation only by integer packing (unit counts
always fall exactly 1 short — e.g. $(7,7,5)$, $k_f=6$: max 12 units
vs required 13, in both $A_2$- and $A_3$-technology mixes).
**Designated proof plan (one page, next session):** (i) the
achievable-set lemma — the exact region of per-arc
$(t,\text{mass},z)$ triples, from fact 2 with the
$\sigma\le2$/$z\le c$ constraints; (ii) LP duality over that finite
technology polytope against the four cut budgets (mass, $z$,
$p_2$-crossing, cap-count) with the terminal-placement case table;
(iii) the fat-exit leak closed by the integrality of unit counts
(FC-style: derive $\Sigma t<\text{caps}+1$ over the reals where
possible, else exhibit the packing bound). Falsification status:
deficit-steered and fat-exit adversaries both empty at $q=1$
(`t1dzig.py` deficit mode, `t1fat.py`) — **Computational evidence;
not a proof.**

**PC1 — historical partial proof (superseded for K40 by the audited
replacement immediately below; retained as proof-development history).**
Setting $m=1$; PC1 concerns $q=1$ (statements (a),(b) below
hold for all $q\ge1$ where noted). Let $a^\ast$ be a mid arc
($c\le x_{a^\ast}<d_2$) and suppose the CAP-M1 system plus the extra
cap $\tilde n_{a^\ast}\le1$ is infeasible, with Hoffman witness $W$
(so $a^\ast\in\delta^+(W)$, all other exits thin/mid, violation
$\tilde b(W)+\Sigma_{\delta^-(W)}n^0_{\mathrm{lo}}\ge k_t+(q{+}1)k_m+2$).
Preliminaries: if $\tilde n_{a^\ast}=2$ is forced then both crossing
units terminate in $U_3$ (they enter the successor-closed
$t_3$-unreachable region through $a^\ast$ and cannot leave), so
$t_1,t_2\in U_3$; and $x^3\equiv0$ on every arc with head in $U_3$.

*(a) $s\in W$ witnesses are impossible (all $q\ge1$, $m=1$; no
$U_3$-hypothesis needed).* Zero-support sub-case: $B\ge k_t+(q{+}1)k_m+2$
with $cB\le x(\delta^+)<k_tc+(k_m{+}1)(c{+}\rho_2)$ forces
$c(qk_m+1)\le\rho_2(k_m+1)-\rho_2 q k_m\ldots$ — explicitly
$c(k_t+(q{+}1)k_m+2)<k_tc+(k_m{+}1)(c{+}\rho_2)$ gives
$c(qk_m{+}1)<\rho_2(k_m{+}1)$, impossible since $\rho_2<c$ and
$qk_m+1\ge k_m+1$... [for $q\ge1$: $c(qk_m+1)\ge c(k_m+1)>
\rho_2(k_m+1)$]. Main sub-case: the (KEY) sum and conservation give
$k_t+(q{+}1)k_m+2\le B+\Sigma<x(\delta^+)/c<k_t+k_m+1+(k_m{+}1)\rho_2/c$,
i.e. $qk_m+1<(k_m{+}1)\rho_2/c<k_m+1$ — impossible for $q\ge1$.
$\blacksquare$

*(b) Witnesses $W\supseteq U_3$ are impossible (trivial).*
$\mathrm{head}(a^\ast)\in U_3\subseteq W$ means $a^\ast$ is not an
exit of $W$; the capped and uncapped systems agree on $W$, and CAP-M1
holds. $\blacksquare$

*(c) Witnesses $W\subseteq U_3$ are impossible ($q=1$; the z-free
packing argument).* Every entering arc of $W$ has head in $U_3$, so
$x^3=0$ there; the per-arc cost function at $z=0$ gives, on each
entering-support arc with $t:=n^0_{\mathrm{lo}}\ge1$:
$x_a>tc+\min(\rho_1,t\rho_2)$. Define
$E(T):=\min\{\sum_i\min(\rho_1,t_i\rho_2):\ \sum t_i=T,\ 1\le t_i\le3\}$
(nondecreasing in $T$; per-arc $t\le3$ since
$x'+\ell\le2c+z+\rho_2\le3c+\rho_2$ and $z=0$ tightens further). Since
$s\notin W$ (by (a)) and $t_3\notin U_3$ ($i_3=0$), conservation and
the exit bounds give, for a violation with $T\ge k_t+2k_m+2+i_1+i_2$:
$$E(T)\ <\ \rho_1i_1+\rho_2i_2-(c-\rho_2)(k_m+1).$$
Case table (worst case $k_t=k_m=0$; $E$ monotone): $(i_1,i_2)=(1,1)$:
$T\ge4$ and $E(4)\ge\min(\rho_1{+}\rho_2,\,4\rho_2)$; both exceed
$\rho_1+2\rho_2-c$ (using $c>\rho_2$ resp. $\rho_1<c$) — contradiction.
$(1,0)$: $T\ge3$, $E(3)=\min(\rho_1,3\rho_2)>\rho_1-(c-\rho_2)$
(both branches: $c>\rho_2$; $\rho_1<c+2\rho_2$). $(0,1)$: $T\ge3$,
$E(3)\ge\rho_2>2\rho_2-c$. $(0,0)$: RHS $\le-(c-\rho_2)<0\le E$.
All impossible. $\blacksquare$

*(d) OPEN: crossing witnesses* ($W\cap U_3\ne\emptyset$,
$W\not\subseteq U_3$, $U_3\not\subseteq W$, $s\notin W$). The exact
decomposition $v(W)=v(W_{\mathrm{in}})+v(W_{\mathrm{out}})
+u(\mathrm{int})-n^0_{\mathrm{lo}}(\mathrm{int})$ holds, where
$W_{\mathrm{in}}=W\cap U_3$, $W_{\mathrm{out}}=W\setminus U_3$, int
$=$ arcs $W_{\mathrm{out}}\to W_{\mathrm{in}}$ (there are no arcs
$W_{\mathrm{in}}\to W_{\mathrm{out}}$: they would leave $U_3$), and
$v(W_{\mathrm{in}})\le0$ by (c), $v(W_{\mathrm{out}})\le0$ by CAP-M1
when $a^\ast\notin\delta^+(W_{\mathrm{out}})$. A violation therefore
requires coupling capacity $u(\mathrm{int})>n^0_{\mathrm{lo}}
(\mathrm{int})$ feeding the inside part — standard uncrossing fails
(mixed sub/supermodularity), and this is exactly where the
$z$-economy of $W_{\mathrm{out}}$ (commodity-3 mass entering cheaply
outside $U_3$) could power the inside violation through capped
internal arcs (which are $z$-free, head in $U_3$). NEXT: a crossing-
targeted falsifier (pockets straddling $U_3$ with $z$-rich
$W_{\mathrm{out}}$ entries), then either the boundary-corrected
packing count or a counterexample. *(Note: `fq1.py` variant 1's
designated cuts are crossing-shaped and produced no violation —
weak evidence pending the targeted attack.)*

### K40 audited replacement — the three preliminary PC1 witness classes

This is the formal note corresponding exactly to
`K3/Core/PC1Preliminary.lean`.  It replaces the compressed \(E(T)\)
argument above.  It does **not** include the residual crossing class.

Fix \(m=1\), a decomposed fractional flow \(x\), and a mid arc
\(a^\ast\).  Thus \(c=d_3\) and
\(d_2=c+\rho _2\).  Starting from the CAP-M1 upper bound, reduce only
the cap at \(a^\ast\) from \(q+1\) to \(1\):
\[
 u^\ast(a)=
 \begin{cases}
 1,&a=a^\ast,\\
 1,&a\ne a^\ast\text{ and }x_a<d_3,\\
 q+1,&a\ne a^\ast\text{ and }d_3\le x_a<d_2,\\
 +\infty,&\text{otherwise}.
 \end{cases}
\]
A **PC1 cut witness** is a set \(W\subseteq V\) such that every exit
has finite \(u^\ast\), \(a^\ast\in\delta^+(W)\), and the strict
integer Hoffman inequality holds:
\[
 \sum_{a\in\delta^+(W)}u^\ast(a)+1
 \le B(W)+L(W),                                      \tag{K40.1}
\]
where
\[
 B(W)=\sum_{v\in W}\widetilde b(v),\qquad
 L(W)=\sum_{a\in\delta^-(W)}n^0_{\rm lo}(a).
\]
Let \(k_t\) and \(k_m\) be the numbers of thin and mid exits,
respectively, with the designated exit included in \(k_m\).  Finiteness
of the cut says precisely that every exit is thin or mid.  Since
\(a^\ast\) is a mid exit, \(k_m\ge1\), and direct summation gives
\[
 \sum_{\delta^+(W)}u^\ast
   =k_t+(q+1)k_m-q.                                  \tag{K40.2}
\]
This is the exact count convention used in every calculation below.

**Theorem K40(a) (source-inside witnesses do not exist).**  For
\(m=1\) and every \(q\ge1\), a PC1 cut witness satisfies \(s\notin W\).

*Proof.*  Write
\[
 O=x(\delta^+(W)),\qquad I=x(\delta^-(W)).
\]
Every thin exit has mass \(<c\), every mid exit has mass
\(<c+\rho _2\), and \(k_m\ge1\); hence
\[
 O<k_tc+k_m(c+\rho _2).                              \tag{K40.3}
\]
Suppose \(s\in W\).  Absorbed-carrier conservation gives
\[
 cB(W)\le O-I.                                       \tag{K40.4}
\]
If \(L(W)>0\), the sharp lower-window estimate gives
\[
 cL(W)<I-\rho _1\sum_{\delta^-(W)}p_1\le I.
\]
If \(L(W)=0\), the weaker \(cL(W)=0\le I\) suffices.  In either case,
(K40.4) yields \(c(B+L)\le O\).  Multiplying (K40.1) by \(c>0\), then
using (K40.2)--(K40.3), gives
\[
 c\bigl(k_t+(q+1)k_m-q+1\bigr)
   <k_tc+k_m(c+\rho _2).
\]
After cancellation,
\[
 c\bigl(q(k_m-1)+1\bigr)<k_m\rho _2.                 \tag{K40.5}
\]
But \(q\ge1\) and \(k_m\ge1\) imply
\[
 q(k_m-1)+1\ge k_m,
\]
whereas \(\rho _2<c\).  Thus the left side of (K40.5) is at least
\(k_mc\), strictly larger than its right side, a contradiction.
\(\square\)

**Theorem K40(b) (\(U_3\)-superset witnesses do not exist).**  Let
\[
 U_3=\{v:v\not\rightsquigarrow t_3\}.
\]
If \(\operatorname{head}(a^\ast)\in U_3\), then a PC1 cut witness
cannot satisfy \(U_3\subseteq W\).

*Proof.*  Membership \(a^\ast\in\delta^+(W)\) requires
\(\operatorname{head}(a^\ast)\notin W\).  The two displayed
inclusions would put the same head in \(W\).  \(\square\)

For the remaining class we use the following exact entry lemma.

**Lemma K40-E (zero-third-flow entry cost).**  Assume \(m=q=1\).  On
an arc \(a\) with \(x^3_a=0\), put
\(t=n^0_{\rm lo}(a)\).  If \(t>0\), then
\[
 t\le2,\qquad
 \left(c+\frac{\rho _2}{2}\right)t<x_a.              \tag{K40.6}
\]

*Proof.*  Put \(p_i=x^i_a/d_i\).  Here
\[
 x'_a=c(p_1+p_2),\quad
 x_a=(c+\rho _1)p_1+(c+\rho _2)p_2,\quad
 \ell_a=\max\{0,\rho _2p_2-\rho _1(1-p_1)\}.
\]
The lower-count ceiling gives
\[
 t<\frac{x'_a+\ell_a}{c}.
\]
Since \(0\le p_1,p_2\le1\) and \(0\le\ell_a\le\rho _2<c\), the
right-hand side is \(<3\); hence the positive integer \(t\) is at most
two.

If \(\ell_a=0\), then \(t<p_1+p_2\le2\), so \(t=1\).
If \(\rho _2=0\), already \(x_a\ge c(p_1+p_2)>c\).  If
\(\rho _2>0\), demand order at \(m=q=1\) gives
\(\rho _2\le\rho _1\), and therefore
\[
 x_a\ge(c+\rho _2)(p_1+p_2)>c+\rho _2
       >c+\rho _2/2.
\]
If \(\ell_a>0\), substitution of its positive branch into the ceiling
inequality gives
\[
 ct<x_a-\rho _1.
\]
Because \(t\le2\) and \(\rho _2\le\rho _1\),
\(\rho _2t/2\le\rho _1\); (K40.6) follows.  These two branches exhaust
the maximum defining \(\ell_a\).  \(\square\)

**Theorem K40(c) (\(U_3\)-subset witnesses do not exist).**  If
\(m=q=1\), then no PC1 cut witness satisfies \(W\subseteq U_3\).

*Proof.*  Suppose \(W\subseteq U_3\).  Theorem K40(a) gives
\(s\notin W\), while \(t_3\notin U_3\) gives \(t_3\notin W\).  Let
\[
 i_1=\mathbf1[t_1\in W],\qquad i_2=\mathbf1[t_2\in W].
\]
Then
\[
 B(W)=-(i_1+i_2).                                    \tag{K40.7}
\]
Since \(U_3\) is successor-closed and commodity 3 cannot enter it,
\(x^3_a=0\) on every \(a\in\delta^-(W)\).  At \(q=1\), (K40.1)--(K40.2)
become
\[
 k_t+2k_m\le B(W)+L(W).                              \tag{K40.8}
\]
The left side is at least two and \(B(W)\le0\), so \(L(W)>0\).
Summing Lemma K40-E over the entering arcs, with nonnegativity on
zero-count arcs and strictness on at least one positive-count arc,
gives
\[
 \left(c+\frac{\rho _2}{2}\right)L(W)<I.             \tag{K40.9}
\]
Exact aggregate-flow conservation for \(s\notin W\), together with
(K40.7), is
\[
 I=O+c(i_1+i_2)+\rho _1i_1+\rho _2i_2.              \tag{K40.10}
\]
Equations (K40.7)--(K40.8) also give
\[
 L(W)\ge k_t+2k_m+i_1+i_2.                           \tag{K40.11}
\]
Combining (K40.3) and (K40.9)--(K40.11) would require
\[
 \left(c+\frac{\rho _2}{2}\right)
   (k_t+2k_m+i_1+i_2)
 <
 k_tc+k_m(c+\rho _2)+c(i_1+i_2)
   +\rho _1i_1+\rho _2i_2.                           \tag{K40.12}
\]
The left side minus the right side of (K40.12) is
\[
 \Delta(i_1,i_2)=
 \frac{\rho _2}{2}k_t+ck_m+
 i_1\!\left(\frac{\rho _2}{2}-\rho _1\right)
 i_2\!\left(-\frac{\rho _2}{2}\right).
\]
All four terminal placements give a strictly positive lower bound:
\[
\begin{array}{c|c}
(i_1,i_2)&\text{lower bound for }\Delta(i_1,i_2)\\ \hline
(0,0)&c\\
(1,0)&c+\rho _2/2-\rho _1>0\\
(0,1)&c-\rho _2/2>0\\
(1,1)&c-\rho _1>0.
\end{array}
\]
Here \(k_t\ge0\), \(k_m\ge1\), \(\rho _2<c\), and \(\rho _1<c\).
Thus (K40.12) is impossible in every placement.  \(\square\)

**Consolidated K40 conclusion.**  Under \(m=q=1\),
\(\operatorname{head}(a^\ast)\in U_3\), and the explicit path
decompositions used above, every PC1 witness has
\[
 s\notin W,\qquad U_3\nsubseteq W,\qquad W\nsubseteq U_3.
\]
Hence only the residual crossing class remains.  In Lean these are,
respectively, `PC1CutWitness.source_not_mem`,
`PC1CutWitness.not_unreachableRegion_subset`,
`PC1CutWitness.not_subset_unreachableRegion`, and the bundled theorem
`pc1_preliminary_witness_classes`.  The later Q1/PC1D argument, not
K40, is responsible for excluding the residual crossing class.

**Internal review round on REVIEW-PACKET-2 (fresh-context agent;
concordant with the external review, independently).** V1Q2 and CAP-M1:
SOUND — with two improvements adopted: (i) the $k=0$ (successor-closed)
cuts self-resolve inside the same machinery (the external L1 citation
is unnecessary — every zero-cap case closes by the packet's own
sub-case analysis); (ii) **AL8(c) sharpened: thin arcs have
$n^0_{\mathrm{lo}}=0$ for $m=1$ as well** ($x'+\ell\le x<d_3=c$ by
AL.5), not merely $\le1$.
S2X: INCOMPLETE, with the gap LARGER than the post-external-review
record stated: (a) the internal reviewer found the same per-arc
telescope error independently (witness $d=(5,5,3)$, $p_1=1$,
$p_2=7/10$, $z=0$: $t=2$, $x=17/2$ vs claimed $10$); (b) the
$B\in\{1,2\}$ (mixed-terminal, $s\in S$) cases were never addressed at
all; (c) decisive strategic finding: in the graph-free relaxation the
packet's aggregate inequalities admit $+1$-surplus violating shapes
($s\notin S$, all terminals inside, 2–3 fat-low exits,
$\ell{>}0$/$t{\ge}2$ entries) — so NO assembly of the current per-arc
bounds can prove S2X; yet 280,000 ordered-sequence LPs (DAG prefix
constraints: units must exit before re-entering, fresh supply
$\le d_i$) are ALL infeasible. **The proposed missing S2X ingredient was
an ordering/backward-mass lemma** (prefix-mass accounting along the
topological order), and the reviewer's $+1$-surplus near-miss
configurations are the sharpest test cases for it. This converged with
the historical F3 excursion idea. K46 now records that F3 never became a
quantified proposition and is retired; any replacement ordering lemma
must be stated as a new item. This paragraph is also superseded by the
later session-6 S2X proof. At this historical point S2X was open and its
designated route was re-aimed at an ordering lemma; the packing-plus-multiplier plan of
the previous entry is WITHDRAWN as a complete route (it cannot close
the abstract $+1$ shapes).
**PC1 partial proof unaffected:** its case (c) uses the branch-safe
bound $x>tc+\min(\rho_1,t\rho_2)$ (valid in BOTH $\ell$-branches:
$\min\le\rho_1$ covers $\ell>0$), not the false telescope — re-checked
after the review.

---

## §13. The ordering framework (Lemma OM): proved substrate, stated target

*The round-4 review established that no aggregate of the per-arc bounds
can prove S2X-q1; ordering information is necessary. This section makes
the ordered model a legitimate proof vehicle by proving its substrate,
and states the open kernel. Notation as §0; $m=1$, $q=1$ unless noted.*

**D13.1 (arc order).** Fix a topological order of $V$; order $A$ by the
position of the tail (ties arbitrary). Every directed path traverses
arcs in strictly increasing order (Theorem E's linearization).

**Lemma PRE (prefix crossing inequalities) — Proved.** Let $f$ be a
nonnegative conservative $s$–$t$ flow of value $F$ on the DAG, and
$S\subseteq V$. For a position $\tau$, write $\mathrm{In}(\tau)$/
$\mathrm{Out}(\tau)$ for the $f$-mass on entering/exiting arcs of $S$
with order $\le\tau$, and $\mathrm{Out}(\tau^-)$, $\mathrm{In}(\tau^-)$
for strict predecessors. Then:
(i) if $s\notin S$: for every $\tau$,
$\mathrm{In}(\tau)\le F+\mathrm{Out}(\tau^-)$ and
$\mathrm{Out}(\tau)\le\mathrm{In}(\tau^-)$;
(ii) if $s\in S$: $\mathrm{In}(\tau)\le\mathrm{Out}(\tau^-)$ and
$\mathrm{Out}(\tau)\le F+\mathrm{In}(\tau^-)$.
*Proof.* Decompose $f$ into paths (F1). Along a path from outside $S$
(case i), crossings of $S$ alternate entry, exit, entry, … and occur in
increasing arc order; hence among its crossings of order $\le\tau$,
entries exceed exits by at most one (the path contributes $\le w_p$
extra), and every exit is preceded by an entry of strictly smaller
order. Sum over paths with weights; entries preceded strictly gives the
$\tau^-$ forms. In case (ii), each path starts inside \(S\), so its
crossings alternate exit, entry, exit, … . Every entry is preceded by
an exit of strictly smaller order, giving
\(\mathrm{In}(\tau)\le\mathrm{Out}(\tau^-)\); exits exceed entries by
at most the path's weight, giving
\(\mathrm{Out}(\tau)\le F+\mathrm{In}(\tau^-)\) after summing the path
weights. $\blacksquare$

**Lemma Z-REGION — Proved.** $x^3\equiv0$ on every arc with head in
$U_3=\{v:v\not\rightsquigarrow t_3\}$ (F1: a commodity-3 path entering
$U_3$ cannot reach $t_3$). $U_3$ is successor-closed.

**Lemma REL (the preliminary S2X ordered model relaxes every graph
cut) — Proved.** Let $S$ violate the Hoffman condition of the S2X cap
system. Then the sequence of crossing arcs of $S$ in the arc order —
with their exact per-commodity masses, their $n^0_{\mathrm{lo}}$
values on entering-support slots, and class caps on exits — satisfies
every constraint of the preliminary S2X ordered model (with weak
inequalities): the per-slot class-mass bounds and
branch dichotomies are definitional; the prefix rows are Lemma PRE
applied per commodity; conservation is F2; the violation count
$\sum t\ge\sum u+1-\tilde b(S)$ is the Hoffman violation. Hence:
**if the exact ordered model is infeasible for every shape, the cap
system is feasible for every instance and flow.** $\blacksquare$
*(Falsifier caveat: the computational adversary adds an
$\varepsilon$-margin to strict inequalities, so its "infeasible"
verdicts are evidence with an $\varepsilon$-boundary blind spot; the
PROOF target below is the exact system.)*

**Historical session-3 formulation of Lemma OM (then OPEN;
superseded by §§16–18).** For
$m=1$, $q=1$, the exact ordered model with the S2X cap profile admits
no feasible configuration, for any slot counts, any interleaving, any
terminal placement, and any branch/z pattern, with
$\sum t\ge\sum u+1-\tilde b$. At this stage the text also conjectured
an analogous PC1d statement; that conflation was later withdrawn
because PC1d needs the distinct designated-exit model in §18.
*Consequences: S2X-q1 via the S2X REL, and PC1(d) via the separate
§18 correspondence; hence—with PC2—the complete $m=1,q=1$ case.*
Designated proof architecture: Liu–Reis
telescoping (archive/failed-proof-attempts/PROOF-K3.md Appendix B): at a hypothetical feasible
configuration, telescope the per-commodity prefix inequalities over
the interval structure defined by the exits; the binding quantities
are the commodity-1/2 masses of heavy entries ($\ge tc+\text{waste}$
each, waste per §12's cost function) against fresh supply
$d_1+d_2$ plus per-exit recycling $<$ class mass, with the
second prefix family (exits funded by prior entries) closing the
bootstrap. Falsification status: 280k ordered LPs (round-4 reviewer)
+ the ferry-extended, thin-exit-extended, z-flagged sweep
(`om2.py`, both profiles, in progress) — all infeasible so far.
**Computational evidence; not a proof.**

**Lemma OM falsification ledger (running total).** (a) Round-4
reviewer: 280k ordered LPs, ≤3 exits at cap 2, ≤6 entries, no
ferries — all infeasible. (b) `om2.py` s∉S sweeps, ferry-extended
(≤2 ferries), thin exits included, both cap profiles (S2X and PC1d
with z-region flags), 5 demand tuples: COMPLETE — 605,610 S2X LPs +
2,493,960 PC1d LPs, ZERO feasible.
(c) s∈S sweep with the exit-first restriction LIFTED (a soundness gap
in the inherited enumeration, found and fixed in this session): all
EIGHT terminal placements, 910,320 LPs — zero feasible.
All: **Computational evidence; not a proof** (and subject to the
ε-margin caveat of Lemma REL).

**Lemma OM-M (pump bounds; general, Proved).** In every feasible
configuration of the exact ordered model ($m=1$, $q=1$, either
profile), for every position $\tau$, with $B_r$ the class-mass bound
of exit $e_r$ ($B_r=c$ for $u{=}1$, $2c+\rho_2$ for S2X-$u{=}2$,
$c+\rho_2$ for PC1d-mid) and $D_{12}:=d_1+d_2$:
1. (joint pump) $\ \mathrm{In}(\tau)\ \le\ (D_{12}+c)\cdot\mathbf
   1[s\notin S]\ +\ \sum_{e_r<\tau}B_r$, where $\mathrm{In}(\tau)$ is
   the total entering mass through position $\tau$;
2. (c3 cascade) $\ \mathrm{In}_3(\tau)\ \le\ c\,\bigl(1+\#\{e_r<\tau\}
   \bigr)$ for $s\notin S$ — by induction on exits: writing $O_r$ for
   the cumulative $X^3$-mass of the first $r$ exits,
   $O_r\le\mathrm{In}_3(<e_r)\le c+O_{r-1}$ (prefix-out then
   prefix-in), so $O_r\le rc$, and one more prefix-in step bounds
   $\mathrm{In}_3(\tau)$;
3. (exit service split) each exit serves both pumps within one class
   budget: $X^3(e_r)+X^{12}(e_r)<B_r$ — so cumulative c3-recycling
   and c12-recycling COMPETE for $\sum B_r$; this is the collision
   that killed every near-miss shape (e.g. the round-4 $+1$-surplus
   configuration on $(5,5,3)$: the required per-gap service
   $(X^3,X^{12})=(3,6)$ exceeds $B=8$ on a single exit, while
   splitting across more exits raises the violation threshold
   $\Sigma t\ge\Sigma u+1-\tilde b$ faster than it adds service —
   verified by hand across the order space for that shape, and by
   1.2M+ LPs across all enumerated shapes).
*Proof of 1–2:* sum the per-group prefix inequalities (Lemma PRE per
commodity, grouped) with the class bounds; the cascade is the
displayed induction. $\blacksquare$ *(3 is definitional.)*

**Historical status of Lemma OM after session 3 (superseded by
§§17.5–18).** The archetype
placement ($s\notin S$, all terminals inside — the only placement
where aggregate bounds provably fail) is where the assembly must
combine OM-M(1), OM-M(2), the per-slot branch costs, and the
threshold coupling $T\ge\Sigma u+4$. Hand-verification on the
sharpest known shapes shows the mechanism closes them; the general
assembly (a uniform Farkas-certificate recipe over all slot
multisets, interleavings, and branch patterns) was WRITTEN-IN-PART and
remained **Open at that time**: Lemma OM was *Partially proved*
(substrate + pump bounds general; assembly open). No claim of S2X-q1
or PC1(d) closure stood at that stage.

**OM assembly, continued (s∈S side; audit derivations, pending
review).** For the S2X profile, $s\in S$, all $B=o_1+o_2+o_3$
placements, the ordered model yields three new chains (each from
Lemma PRE + class bounds + conservation, with the demand identity
kept EXACT — the round-4 lesson):
- (S∈S-MASTER) a violation forces
  $c+\Sigma\mathrm{waste}<\kappa_2\rho_2-\rho_1o_1-\rho_2o_2$;
- (S∈S-CORE) with the $z$-telescope and $Z\le\kappa c$ (c3 cascade):
  $c<\#A\,(3\rho_2-\rho_1)$ — violations need many branch-A slots
  and $\rho_1<3\rho_2$; in particular the $s\in S$ side is CLOSED
  outright for $\rho_1\ge3\rho_2$ (all $B$, all exits);
- (S∈S-C12) the c12-prefix against per-exit budgets gives
  $\rho_1\#A<\kappa_2\rho_2$, i.e. $\#A<\kappa_2$ (using
  $\rho_1\ge\rho_2$);
- (corner kill) at $\rho_1=\rho_2$ the extremal tight configurations
  ($t{=}2$ branch-A slots with full $z$, one $u_2$ exit each) die on
  the exact demand-outflow term $cB+\rho_1o_1+\rho_2o_2$ (their
  masses saturate the class budget with nothing left for the
  crossing demands).
Residual open cases at that point of the OM assembly: $s\in S$ with
$\rho_2\le\rho_1<3\rho_2$, $\#A\ge\max(1,c/(3\rho_2-\rho_1))$, and
$\kappa_2>\#A$ — a bounded-parameter family needing one further
inequality tying $\kappa_2$ to the cascade; and the $s\notin S$
mixed-branch band as previously recorded. All within the falsified
region (4.2M LPs, zero feasible). **Historical session-3 label:
Lemma OM partially proved; not then closed.  Current status is in
§§17.5–18.**

**OM assembly, final additions of session 3:** (i) the $s\in S$
all-branch-B case is CLOSED for every $B$, every exit profile
((S∈S-CORE) with $\#A=0$ gives $c<0$); (ii) $t{=}1$ branch-A slots
are useless to any violator (coefficient $\rho_2-\rho_1\le0$ in the
final chain) — violating configurations need $t\ge2$ branch-A slots
in the exact family $c+\rho_2<n_2(2\rho_2-\rho_1)+
n_3(2\rho_2-\rho_1+\rho_2^2/c)$; (iii) the joint constraint
(C12-2): $n_2(c+\rho_1)+n_3(3c+\rho_1-\rho_2)<\kappa_1c+
\kappa_2(2c+\rho_2)$, with $t{=}3$-A slots each consuming
$z>c-\rho_2$ of the cascade budget. The residual family is now
three-parameter $(n_2,n_3,\kappa_2)$ with all listed constraints
simultaneously satisfiable in the band $\rho_2\le\rho_1<3\rho_2$ —
the one further inequality (ordered cascade vs $\kappa_2$) remains
the open content, PLUS the $s\notin S$ band, PLUS PC2. Historical
session-3 label: **Lemma OM partially proved.** Sections 17.5–18
supersede this label for Q1; PC2/Q2 remains open.

---

## §14. The OM proof mechanism: buffers, gap-telescope, 2D-service collision

*Derived under session-4 goal pressure; falsify-first record below;
UNREVIEWED until packet-3 clears (the queue's own gate). $m=1$, $q=1$.*

**Lemma BUF (buffer caps) — Proved.** Define per commodity the
in-transit buffer $\beta_i(\tau):=s^0_i+\mathrm{Out}_i(\tau)-
\mathrm{In}_i(\tau)$ with $s^0_i=d_i\mathbf 1[s\notin S]$. By Lemma
PRE, $0\le\beta_i(\tau)\le d_i$ for every $\tau$, in BOTH placements
(for $s\in S$ the cap follows from $\mathrm{Out}_i(\tau)\le d_i+
\mathrm{In}_i(\tau^-)$; for $s\notin S$ from
$\mathrm{Out}_i(\tau)\le\mathrm{In}_i(\tau^-)$). Hence the total
in-transit mass never exceeds $D:=d_1+d_2+d_3=3c+\rho_1+\rho_2$, and
the c3 buffer never exceeds $c$. $\blacksquare$

**Lemma GAP (gap-telescope) — Proved.** Let $j,j'$ be consecutive
support entries (any slots between them that are entries only drain
the buffer further). Then the exits strictly between them must carry
total mass $\ge M_j+\Sigma_{\text{entries between}}M+M_{j'}-D$, and
the exits before the first entry must carry $\ge M_1-D\mathbf
1[s\notin S]\cdot 0\ldots$ precisely $\ge M_1$ for $s\in S$ (buffers
start empty) and $\ge(M_1-D)^+$ for $s\notin S$ (buffers start full).
*Proof:* the buffer before an entry must hold its mass; buffers are
$D$-capped (BUF); telescope. $\blacksquare$ The same holds PER
COMMODITY GROUP with $D_{12}$ resp. $c$ — the c3-version is the sharp
one: consecutive entries pulling $z_j,z_{j'}$ need intervening exit
$X^3$-mass $\ge z_j+z_{j'}-c$, and per-exit $X^3\le c$.

**The 2D-service collision (the missing mechanism).** An exit serves
both refill demands within one class budget:
$X^{12}(e)+X^3(e)<B_e$. Families verified killed by exact counting:
- the abstract $(n_3,\kappa_2)$ family (the aggregates' surviving
  candidate, e.g. $(5,7)$ at $(5,5,3)$): single-exit gaps are
  impossible ($X^3\ge c$ and $X^{12}\ge 2c+\rho_1-\rho_2$ exceed
  $B=2c+\rho_2$ for $\rho_1\ge\rho_2$... at the corner: $3+8>8$), and
  two-exit gaps force $\kappa_2\ge2n_3$, which contradicts (V)
  ($T=3n_3\ge2\kappa_2+1$). CONFIRMED by 12k+ ordered LPs at sizes
  $(4,6)$–$(8,11)$: all infeasible — the aggregate candidates do not
  survive ordering.
- $t{=}2$ branch-A $z$-full chains: die on the demand-outflow term
  ($cB<N(\rho_2-\rho_1)\le0$).
- $t{=}2$ branch-B $z$-full chains: die on the c3 return count
  ($Nc$ of $z$ through $\le N-1$ exits with $X^3\le c$).

**Honest status.** The mechanism (BUF + GAP + c3-split + (V)-coupling)
now kills every identified extremal family, including the ones beyond
the enumerated falsifier sizes. The GENERAL assembly — a charging
argument over arbitrary mixed entry multisets using the per-group GAP
inequalities — is structured but NOT yet written to audit standard:
scalar-mass telescoping is provably too weak (checked); the
(c12,c3)-vector accounting is required throughout. **Lemma OM:
Partially proved (mechanism established; general assembly open).**

---

## §15. PC2: the (ν,π) reformulation and relief calculus

*Session-4 derivations; the exact reformulation and session-5
counterexample record survived round-7 review. $m=1$, $q=1$.*

**2026-07-25 supersession note.** Q2-01--Q2-04 have now been re-derived
in a standalone rigorous note and fully graph-level Lean-verified in
`proofs/Msverify/K3/Q2/Proof.md` and `Foundation.lean`. Those files
supersede this compressed section. In particular, fixed-path feasibility
quantifies **every finite-cap cut**; “bad cut” below refers only to a
positive-baseline auxiliary discussion and is not a proved license to
discard baseline-nonpositive cuts. Q2-03 proves a lower-positive entry,
not that the eventual common path can use it.

**Reformulation (exact).** Substituting $\nu:=\tilde n-\mathbf 1_\pi$,
the PC2 joint system becomes: find an $s\to t_3$ path $\pi$ and an
integral $\nu\ge0$ with $\operatorname{div}(\nu)=b$
($2@s,-1@t_1,-1@t_2$), caps $\nu\le1-\mathbf 1_\pi$ on thin arcs,
$\nu\le1$ on mid arcs (the $\pi$-dependence VANISHES from the mid
caps), $\infty$ above, and lower bounds
$\nu\ge(\tilde n_{\mathrm{lo}}-\mathbf 1_\pi)^+$. Fixing $\pi$, Hoffman
applies; with $v_0(S):=b(S)+\tilde n_{\mathrm{lo}}(\delta^-(S))-k_t-k_m$
the baseline deficit, feasibility for a given $\pi$ requires exactly
$$v_0(S)\ \le\ \#\{a\in\delta^-(S)\cap\pi:\tilde n_{\mathrm{lo}}(a)\ge1\}
\ -\ \#\{a\in\delta^+(S)\cap\pi:\ \text{thin}(a)\}$$
for every **finite-cap** $S$ (one having no fat exit). A cut with a fat
exit has infinite upper capacity and imposes no Hoffman inequality.
Thus the RELIEF CALCULUS says that $\pi$ relieves a bad finite-cap cut
only by entering through lower-bound-carrying arcs, and pays for thin
exits it uses. PC2 $\iff$ some $\pi$ relieves every bad finite-cap cut.

**Proved fragments (new):**
1. *(no-relief cuts are impossible)* A bad cut with NO entering
   $\tilde n_{\mathrm{lo}}$-arc has $\Sigma_{\delta^-}=0$, so
   $b(S)>k_t+k_m\ge$ #exits; for $s\in S$ with $b(S)=2$ this forces a
   single capped exit carrying $x_a\ge d_1+d_2$ (Lemma B) — fat,
   contradiction; $b(S)=1$ single-exit or exitless cases die on
   terminal reachability (Lemma U reasoning); $s\notin S$ cases have
   $b(S)\le0<v_0$ forcing entering lower bounds. Hence EVERY bad cut
   can in principle be relieved. $\blacksquare$
2. *(finite-cap deficit bound)* For every finite-cap cut,
   $v_0(S)\le k_m+\mathbf 1[t_3\in S]-\mathbf 1[s\in S]$, from
   CAP-M1's feasibility (proved) applied to the same cut. The
   finite-cap qualifier is essential: `nu3-ferry` has a cut with one
   fat exit, $v_0=3$, and zero right-hand side. See
   `proofs/Msverify/K3/Q2/DeficitBounds.md` §3--§4.3.

**Empirics (evidence, not proof):** exhaustive cut enumeration on 102
fresh $m{=}1$ flows (9 demand tuples incl. killing regime): max
deficit $=1$; bad-cut pairs 44 nested/disjoint vs 4 crossing (NOT
laminar in general — the covering induction must handle crossings).

**Historical session-4 open list (superseded below):** (i) deficit
$\le1$ at proof level (or the induction handles $d\ge2$ via multiple
entries); (ii) the covering induction itself:
one path relieving all bad cuts simultaneously (deficit-1 + relief
calculus + near-laminarity are the ingredients). **PC2: Partially
proved (reformulation + relief calculus + no-relief-impossibility);
covering induction Open.**

**Session-5 addendum: the deficit-1 hope is FALSE (exact refutation).**
The falsify-first gate for Open (i) fired. The ordered $\nu$-model
adversary (`research/K3/Q2/verification/nu2.py`, 2.3M LPs) found 1,653 deficit-2
configurations; one was certified exactly
(`nu2_cert.py`, `research/K3/Q2/certificates/nu2-deficit2-cert.jsonl`) and then REALIZED
as a genuine flow (`nu3.py`, `research/K3/Q2/certificates/nu3-deficit2-flow.jsonl`):
demands $(9,8,5)$ ($c{=}5,\rho_1{=}4,\rho_2{=}3$, $m{=}q{=}1$),
instance `nu3-ferry`, cut $S=\{v_0,v_2,v_4,v_6,t_3\}$
($s,t_1,t_2\notin S$, $t_3\in S$, $b(S)=0$). Mechanism: a **ferry** —
commodity 3 rides one $s\to t_3$ path weaving across $S$ four times;
the trunk entry $(8,\tfrac{13}2,5)$ has $x'{=}\tfrac{1945}{144}$,
$\ell{=}\tfrac{287}{144}$, $\tilde n_{\mathrm{lo}}{=}3$; three
re-entries $(0,\tfrac12,5)$ carry $\tilde n_{\mathrm{lo}}{=}1$ each;
all four exits are mid (masses $\tfrac{63}8,\tfrac{63}8,\tfrac{63}8,
\tfrac{59}8$), so $v_0(S)=0+6-4=2$. Verified with the audited
primitives (`window_data`, `nlo_vec`) by exhaustive exact enumeration
of all $2^{14}{-}2$ cuts (max $v_0=2$; positive control passed). The
102-flow "max deficit 1" record was a random-sweep artifact
(engineered beats random — the NEG-V1 lesson again). Consistency: the
proved bound gives $v_0\le k_m+\mathbf 1[t_3\in S]-\mathbf 1[s\in S]
=5$ here; nothing proved is contradicted, and **PC2 itself is not
refuted** — the same weaving $\pi$ enters the bad cut through four
$\tilde n_{\mathrm{lo}}\ge1$ arcs and pays for no thin exits, so the
relief calculus grants relief up to 4 $\ge v_0=2$ (multi-relief).
Decided exactly (`nu3b.py`): of the instance's 4 $s\to t_3$ paths, 3
(incl. the ferry path) clear every cut of the per-$\pi$ $\nu$-system
— PC2 HOLDS on `nu3-ferry`.
Consequences: Open (i) is settled NEGATIVELY; the covering induction
(Open (ii)) must be built on **multi-relief** — a weaving path can
relieve one cut several times — and on a deficit bound $\ge2$.

**2026-07-24 exact deficit audit.** The 4.76M floating-point LP hunt in
`nu3b.py` found 26 ordered-model deficit-three candidates at
$(9,9,5)$ with all terminals inside. Those hits were discovery
evidence only. One candidate has now been rationalized, checked against
every strict ordered constraint, and realized as an exact
three-commodity flow on a 21-vertex two-track DAG. Its finite-cap cut
has entering lower counts $(3,3,2,1)$, four mid exits,
$b(S)=-2$, and hence
$$v_0(S)=-2+9-4=3.$$
The full graph/flow table, paper refutation, Lean certificate, and
independent exact gate are in
`proofs/Msverify/K3/Q2/DeficitBounds.md`,
`proofs/Msverify/K3/Q2/DeficitBounds.lean`, and
`research/K3/Q2/verification/deficit_cluster_exact.py`. Therefore the
uniform deficit-two lemma is false.

This single finite example does **not** prove that deficits are
unbounded. The precise absolute-constant question—whether one
$C\in\mathbb N$, independent of the DAG, demands, flow, and cut, bounds
every finite-cap $v_0(S)$ in the $m=q=1$ regime—is open in both
directions. The live replacement target for PC2 is the per-cut
structural inequality
$v_0(S)\le\#(\pi\text{-usable entries of }S)$: deficit and relief
capacity must be controlled together.

**Round-5 external review of §13–§14 (GPT-5.5; verified and adopted).**
Verdicts: PRE/BUF/GAP/MASTER/CORE/C12/corner-kill/B1–B3 SOUND. Status
changes and adoptions (each spot-verified by this audit before entry):
1. **GAP strengthened** to the coordinatewise positive-part form
   (GAP+): $Y_i(e,f)\ge(X_e^i+X_f^i-d_i)^+$ summed per commodity; the
   INTERVAL form over consecutive blocks; and the $s\in S$ PREFIX form
   $Y_i(<e_1)\ge X_{e_1}^i$ (which the B1 kill silently used — now
   explicit).
2. **CORE+ / CORE++ (adopted, verified):**
   $c+\rho_2<\sum_{e\in A}(t_e\rho_2-\rho_1)+(\rho_2-\rho_1)o_1
   \le N_A(3\rho_2-\rho_1)$. Consequence: for $\rho_1\ge2\rho_2$ ONLY
   $t{=}3$-A entries contribute positively — the violator family
   narrows again.
3. **C12+ (adopted):** $c+\rho_1N_A<\kappa_2\rho_2-\rho_1o_1-\rho_2o_2$.
4. **CORRECTION (phrasing overreach withdrawn):** "$t{=}1$-A slots are
   useless/eliminated" holds ONLY as the coefficient fact in
   CORE+ — a $t{=}1$-A slot may still appear in a minimal violator
   (separating heavies, draining buffers, reshaping gaps). No deletion
   theorem is proved. §14's earlier wording is superseded by this.
5. **B1 strengthened:** the pure $t3$-A family dies even with thin
   exits admitted ($U\ge3n_3+1$ vs $T=3n_3\ge U+1$).
6. **REL: externally UNREVIEWED** — the packet omitted the
   Hoffman-witness→ordered-configuration correspondence (target/cap
   formulas, discarded-arc conventions, the violation-count
   derivation). REL's proof exists in §13 but a self-contained
   supplement is required before REL counts as reviewed.
7. **Two exact certificates adopted as canonical test objects:**
   (i) the 14-slot near-miss ($c{=}1$, $\rho_1{=}\rho_2{=}2/5$:
   $4A+3B=7Y$ exactly, $T=U+1$, all global algebra satisfied, killed
   only by the ordered refill count $8>7$) — re-verified here in
   exact arithmetic; (ii) the scalar-vs-classwise separation
   certificate: scalar telescoping is now PROVABLY insufficient
   (7 units of $z$ through 3 exits).
8. **DUAL-CHARGE (adopted as the designated assembly tool):** the
   composition-sensitive buffer dual — per-gap weights
   $\lambda_j\in\mathbb R^3_{\ge0}$, fractional-knapsack support
   functions $h_u(\lambda)$ per exit class, telescoped against
   entry requirements with the variation penalty
   $\sum_i d_i\min\{0,\lambda_{j,i}-\lambda_{j+1,i}\}$. Verified
   rigorous; strictly contains every prior GAP form; explains both
   the killed families and the near-miss. Designated route: CORE+ and
   C12+ restrict the violator multisets; finite $\lambda$-sets per
   A/B-transition type; DUAL-CHARGE lower-bounds $U$ against
   $U\le T+B-1$.
9. **Falsifier hygiene (adopted):** future ordered-LP campaigns
   maximize a common margin (or produce exact rational certificates)
   instead of fixed $\varepsilon$.

**Round-6 internal review of §13–§14 (~3.7M LPs; adopted with
verification).** Beyond concordance with round 5:
1. **REL correction:** the ordered model's statement must include
   (i) t=0 entering slots (ñlo=0 entering-support arcs of real cuts —
   the falsifier `om2.py` already modeled these as ferries; §13's
   statement now formally includes them) and (ii) per-exit commodity
   caps $X^3(e)\le c$ (a proved graph fact CORE relies on). With
   these, REL's statement is complete; its full witness-
   correspondence write-up remains the reviewable artifact to
   produce. The t0-removal reduction is partially proved (open case:
   matching exit mass entirely before the t0 slot); 607k t0-added
   LPs: never helps a violator.
2. **New impossibilities (proved):** t3-branch-B entries and t≥4
   entries cannot exist ($x'\le2c+z$; $x'+\ell\le D-\rho_1=3c+\rho_2$)
   — so $T_A\le3N_A$ is legitimate, and entry targets are exactly
   $t\in\{1,2,3\}$ with t3 ⟹ branch-A ⟹ $z>c-\rho_2$.
3. **s∉S chains (proved): MASTER′** $c+W<\kappa_2\rho_2+\rho_1
   \mathbf 1[t_1{\in}S]+\rho_2\mathbf 1[t_2{\in}S]$ **and CORE′**
   $c<N_A(3\rho_2-\rho_1)+(\rho_1-2\rho_2)$: all-branch-B and
   $\rho_1\ge3\rho_2$ are now dead on BOTH placements.
4. **Write-up trap recorded:** in the family-1 single-exit-gap kill,
   the $z$-cancellation must be kept symbolic; substituting $z\le c$
   before summing breaks the bound exactly at $\rho_1=\rho_2$.
5. **Structural theorem (adopted; the strategic headline):** the
   extremal family E3A [X2 E1B E1B]^g X2 E3A has exact margin
   $-6/(29g+18)\to0^-$ (verified to $g=40$; 123-slot instances) —
   every configuration infeasible, margins vanishing. Hence **no
   assembly proof with a uniform per-slot or per-window slack can
   exist**; combined with the round-5/6 scalar-insufficiency
   certificates (two independent exact ones) and the bounded-slack
   strengthening: the assembly proof MUST be an exactly-telescoping
   potential argument. This explains a posteriori why every
   ε-leaving chain of sessions 3–4 stalled.
6. **The two-ledger group system** ($m_{12},m_3$ per slot;
   concave-envelope branch cuts; exit $m_3\le c$; group prefix/BUF/
   GAP/conservation): every row is a proved graph fact; kills both
   scalar certificates; NEVER separated from the full model in 450k
   paired comparisons (identical margins at $\rho_1=\rho_2$,
   including the extremal family at every $g$). Adopted as the
   candidate exact frame; its general sufficiency is CONJECTURE
   (LP-verified ≤14 slots general, ≤123 structured). To be
   reconciled with round-5's DUAL-CHARGE (the two-ledger system is
   the $\lambda\in\{(1,1,0),(0,0,1)\}$-generated sub-frame with
   envelope cuts; DUAL-CHARGE's variation penalty generalizes it).
**Historical Lemma OM status after rounds 5–6 (superseded by
§§17.5–18): Partially proved** — substrate and
all chains validated by two independent channels; violator families
dead on both placements for all-B, ρ₁≥3ρ₂, pure-t3A, t2A-z-full,
t2B-z-full; targets confined to t∈{1,2,3} with the CORE++ coefficient
structure; the open content is EXACTLY: an exactly-telescoping
potential (candidate: two-ledger/DUAL-CHARGE) closing the mixed
assembly whose extremal boundary is now explicitly known.

*(Round-6 fine print, for the record: the corner-kill's own
"demand-outflow" derivation step was not auditable from the packet —
the reviewer validated its CONCLUSION independently from MASTER +
the waste bound (F6+F7), which is also the cleaner proof; adopt that
derivation in the final write-up. Negative LP results remain
float-evidence; all positive certificates are exact rationals.)*

---

## §16. REL, written out (the witness ⟷ ordered-model correspondence)

*Q1.2 of the queue; self-contained; supersedes §13's REL sketch. This
is the artifact rounds 5–6 requested. $m=1$, $q=1$; the ordered model
is stated in full FOR THE S2X PROFILE, including the round-6 repairs
(t0 slots; exit commodity caps). The PC1d variant (designated arc
$a^\ast$ with cap 1 and mass $<d_2$, mid mass bound $d_2$, per-slot
$z$-free flags from Lemma Z-REGION) is NOT expressible in D16.1 and
was not then written — round-7 correction.  It is now supplied
separately in §18; see Status.*

**D16.1 (the exact ordered model, final form).** A *shape* is: a
placement pair ($\mathbf 1[s\in S]$; $(i_1,i_2,i_3)\in\{0,1\}^3$); a
finite sequence of slots, each an ENTRY with target
$t\in\{0,1,2,3\}$ and branch label $A$/$B$ (branch labels only for
$t\ge1$), or an EXIT with class $u\in\{1,2\}$. A *configuration*
assigns each slot a vector $(X^1,X^2,X^3)\in\mathbb R^3_{\ge0}$ with
$X^i\le d_i$, subject to:
(i) entries with $t\ge1$: branch-A: $\ell^{\mathrm{expr}}:=
\rho_2X^2/d_2-\rho_1(1-X^1/d_1)\ge0$ and $X^1+X^2+X^3>tc+\rho_1$
(equivalently $x'+\ell^{\mathrm{expr}}>tc$ via the identity
$x'+\ell^{\mathrm{expr}}=X^1+X^2+X^3-\rho_1$); branch-B:
$x':=c(X^1/d_1+X^2/d_2)+X^3>tc$ (the union over branches equals the
exact nonconvex region $x'+\max(0,\ell^{\mathrm{expr}})>tc$ — round-6
F-verified); entries with $t=0$: no constraint beyond the box;
(ii) exits: $X^1+X^2+X^3<c$ ($u=1$) resp. $<2c+\rho_2$ ($u=2$), and
$X^3\le c$ (subsumed by the box since $d_3=c$; stated for emphasis —
it is the cap CORE uses);
(iii) per-commodity prefix rows (Lemma PRE), placement-dependent;
(iv) per-commodity conservation:
$\mathrm{In}_i-\mathrm{Out}_i=d_i(\mathbf 1[t_i\in S]-\mathbf
1[s\in S])$;
(v) the violation count $\sum t\ge\sum u+1-\tilde b(S)$,
$\tilde b(S)=3\cdot\mathbf 1[s\in S]-(i_1+i_2+i_3)$.

**Theorem REL (final form; round-7 corrected statement).** *Let
$S\subseteq V$ witness Hoffman infeasibility of the S2X system (caps:
thin $\le1$, cap $2$ on the class $c\le x<2c+\rho_2$ (mid∪fat-low),
$\infty$ otherwise; lower bounds $n^0_{\mathrm{lo}}$; divergence
$\tilde b$) — that is,
$\tilde b(S)+n^0_{\mathrm{lo}}(\delta^-(S))>u(\delta^+(S))$ with
every exit arc thin or mid∪fat-low ($x<2c+\rho_2$). Then the
following induced data is a feasible configuration of D16.1:*
[Round-7 note: the original statement named the CAP-M1 system, which
is PROVED FEASIBLE (§12) — as literally stated the theorem was
vacuous. The intended system is S2X, which is what D16.1's $u=2$
mass bound $2c+\rho_2$ encodes; the proof below carries verbatim
(reviewer re-checked each step).]
- *slots: one per crossing arc of $S$, ordered by D13.1's arc order;
  entering arcs become ENTRY slots with target
  $t_a:=n^0_{\mathrm{lo}}(a)\in\{0,1,2,3\}$ and branch label $A$ if
  $\ell(a)>0$, else $B$ (labels for $t_a\ge1$); exiting arcs become
  EXIT slots with $u_a:=1$ if thin, $2$ if mid∪fat-low;*
- *vectors: the arc's exact commodity masses
  $(x^1_a,x^2_a,x^3_a)$.*

*Proof.* Each model constraint is a proved graph fact for these data:
1. (targets, range) $t_a=n^0_{\mathrm{lo}}(a)\le3$: round-6 F8
   ($x'+\ell\le D-\rho_1=3c+\rho_2<4c$); $t_a\ge0$ trivially; the
   $t=0$ alphabet ensures EVERY entering arc is represented (the
   round-6 repair — no entering mass is dropped from conservation or
   prefix rows).
2. (entry inequality) $t_a\ge1$ means
   $\lceil(x'_a+\ell_a-c)/c\rceil\ge t_a$, i.e.
   $x'_a+\ell_a>t_ac$ STRICTLY (ceiling). If $\ell_a>0$ the identity
   $x'+\ell=X^1+X^2+X^3-\rho_1$ (expand; $d_i=$ chain values) gives
   the branch-A row with $\ell^{\mathrm{expr}}=\ell_a\ge0$; if
   $\ell_a=0$ then $x'_a>t_ac$ is the branch-B row. (Branch labels
   match by construction; the model's union equals the exact
   region.)
3. (exit rows) thin/mid class masses are the definitions;
   $x^3_a\le d_3=c$ is the per-arc commodity bound (F1).
4. (prefix, conservation) Lemma PRE per commodity; F2 per commodity —
   both placements, exactly the stated placement-dependence.
5. (count) the Hoffman violation, with
   $u(\delta^+(S))=k_t+2k_m=\sum u$ and
   $n^0_{\mathrm{lo}}(\delta^-(S))=\sum t$ (now including the $t=0$
   terms, which contribute $0$): integrality upgrades $>$ to
   $\ge\ldots+1$. $\blacksquare$

**Corollary (the reduction — S2X only).** If the exact model of
D16.1 is infeasible for every shape, the S2X system (thin $\le1$,
mid∪fat-low $\le2$ with mass bound $2c+\rho_2$) is feasible for
every instance, flow, and decomposition. *Proof:* contrapositive of
REL. $\blacksquare$ [Round-7 correction: the former parenthetical
"PC1d: as in §13" is WITHDRAWN from this corollary — D16.1 cannot
express the PC1d profile (designated $a^\ast$, $d_2$ mid bound,
$z$-free flags); the PC1d correspondence requires a separate
write-up, now supplied in §18.]

**Status.** REL for the S2X profile is fully written; its
ingredients (F1, F2, PRE, F8's range facts, the ceiling strictness)
are each proved above and review-validated. The t0-removal reduction
is MOOT for the proof route (t0 slots are carried in the alphabet;
the telescoping argument must and can treat them — they only consume
buffers). Falsification coverage of the t0-extended model: 607k LPs
(round 6) + the ferry-slot sweeps of `om2.py`. REL (S2X):
**Proved on paper (round-7 reviewed; statement corrected from the
vacuous CAP-M1 form to S2X — proof unchanged)**. Historical
round-7 status of REL (PC1d): **not yet written**.  The separate
correspondence is now proved in §18.

---

## §17. The dual certificate Ansatz (Q1.1, step 1 — session 5)

**Computation (`proofs/Msverify/K3/Q1/verification/dual_extract.py`; maximized-margin LPs per
round-5/6 hygiene).** On the extremal family
E3A [X2 E1B E1B]$^g$ X2 E3A ($s\notin S$, all terminals inside):
1. The two-ledger system's maximized margin REPRODUCES the round-6
   law $\varepsilon^*(g)=-6/(29g+18)$ to six digits at every
   $g\in\{1,\dots,6\}$ — independent confirmation of the law and of
   the frame's exact tightness.
2. **The optimal dual certificate is g-uniform and closed-form.** Up
   to one common normalization (which cancels), the nonzero
   multipliers are, across ALL tested parameter points
   ($(c,\rho_1,\rho_2)=(12,11,11),(12,11,6),(5,4,2)$; $g=1,2$):
   - weight $c$ on every branch-A entry row and every exit class cap
     (and on the terminal-position prefix rows of both groups);
   - weight $d_2=c+\rho_2$ on every branch-B $d_2$-envelope cut
     (the $c\,m_{12}/d_2+m_3>tc$ row; the $d_1$-cut is never used);
   - weight $\rho_2$ on a SELECTED set of group-3 prefix rows (first
     exit's out-prefix; specific mid-word in-prefixes) and
     occasionally on an exit $m_3\le c$ box.
   The position rule for the $\rho_2$-weighted prefix rows is the
   remaining combinatorial content (they mark the c3-refill
   bottlenecks of the word).
**Consequence.** The exact-telescoping potential exists in explicit
form on the extremal boundary; the general assembly proof is now a
CONSTRUCTION-AND-VERIFICATION task: define the $\{c,d_2,\rho_2\}$-
weighted certificate for arbitrary shapes (the prefix-position rule)
and verify the weighted row-sum contradicts the violation count.
**Status: the Ansatz is Computational evidence; the general
certificate is Open.** This is the queue's next deep-work item, now
with its explicit form in hand.

### §17.1 The prefix-position rule, decoded and exactly verified (session 5, same day)

**The rule** (dual weights for the two-ledger system of a word;
`proofs/Msverify/K3/Q1/verification/dual_verify.py`). For a word with branch-A entries,
branch-B ferry entries, and exits:
- *Skeleton (always):* weight $c$ on every branch-A entry row, every
  exit class cap, and the LAST entry slot's in-prefix rows of both
  groups ($P^{12}$ and $P^3$).
- *Envelope:* weight $d_2$ on every branch-B $d_2$-envelope row when
  the thread is on; weight $c$ when it is off. The $d_1$-envelope is
  never used.
- *The $\rho_2$-thread* (on iff some exit is mid; off if all exits
  are thin): weight $\rho_2$ on (i) the FIRST exit's out-prefix row
  $P^3_o$, (ii) the $m_3\le c$ box of every exit lying strictly
  between the first and last ferry entries, (iii) the in-prefix row
  $P^3_i$ at the LAST ferry entry. The thread is the dual image of
  the c3-refill GAP telescope: one $\rho_2$ charge flowing
  first-exit $\to$ interior boxes $\to$ last refill.

**Verification (exact, no LP).** The rule assignment was checked as a
Farkas certificate — $\lambda\ge0$, $\lambda^TA\ge0$ columnwise,
$\lambda^Tb<0$, all in `Fraction` arithmetic — on 1,144
word/parameter combinations (286 admissible-violating anchored words
$\times$ 4 parameter points incl. the extremal $(12,11,11)$):
**1,144/1,144 valid certificates.** Each pass is a self-contained
exact infeasibility PROOF for that word (Farkas certificates are
self-validating). Controls: removing the thread on the baseline
extremal word breaks the certificate (as the no-uniform-slack theorem
requires); on genuinely feasible words (LP $\varepsilon^*>0$) the
rule correctly fails to certify. Observations: LP-optimal duals
sometimes localize to a suffix window, but the FULL-WORD rule
certificate is valid there too (a valid certificate need not be the
optimal one); infeasible-but-non-violating words (e.g. double-E2A
anchors) are also certified — harmless, only violating words matter.
**Status: rule + exact verification = Computational evidence at
certificate grade on the enumerated family.**

**Scope limits (round-7 corrections — the honest remaining-work
statement).** (a) The rule is decoded and verified ONLY for the
$s\notin S$ / all-terminals-inside placement — `rows_exact` hardcodes
those prefix/conservation supplies; no $s\in S$ word has ever been
certified, and the $s\in S$ residual band (§13) is untouched by this
rule. (b) Whether the two-ledger relaxation can certify EVERY
violating word is exactly the round-6 CONJECTURE (§14 item 6, "its
general sufficiency is CONJECTURE"); the enumerated family is short
anchored E1B-ferry words. If the frame fails on an unenumerated
word, new certificate structure — i.e. search — is required.
(c) "The thread is necessary" is an extremal-regime fact
($\rho_1=\rho_2$; verified): at $\rho_1>\rho_2$ points a threadless
EB2$:=c$ variant also certifies. Historical remaining work for the
$s\notin S$ branch of Lemma OM was to prove the rule certifies every
violating word of
that placement, CONTINGENT on the two-ledger frame's conjectured
sufficiency; the $s\in S$ placements and the PC1d transcription were
additional open items. Sections 17.5–18 supersede this status.

### §17.2 The T1 validity theorem, and the rule's incompleteness (session 5, general-position analysis)

Notation for a word: $E$ = entry slots, $X$ = exit slots,
$L=\max E$; $F\subseteq E$ = branch-B (ferry) entries,
$f^-=\min F$, $f^+=\max F$; $e_1=\min X$; $N_A=|E\setminus F|$,
$T_A=\sum_{E\setminus F}t$, $T_F=\sum_F t$; $k_t,k_m$ = thin/mid
exit counts, $\Sigma u=k_t+2k_m$, $T=T_A+T_F$;
$I=\#\{e\in X: f^-<e<f^+\}$ (interior exits). "T1" = the threaded
rule of §17.1.

**Proposition T1 (round-8 corrected; proved on paper, internally
audited).** For the
$s\notin S$ / all-terminals-inside placement, the T1 assignment is a
valid exact Farkas certificate of two-ledger infeasibility for a
violating word, in the active-thread/nonempty-ferry scope, **iff** the
following hold:
- (C1) no ferry precedes the first exit; (C2) every branch-A entry
  before $e_1$ satisfies $j\le f^+$;
- (C3) no exit lies strictly between the first exit and the first
  ferry: there is no $e\in X$ with $e_1<e<f^-$;
- (★) $\rho_2\,(k_m+I+2-T_F)\ <\ c+\rho_1(N_A-1)+c\,(T-\Sigma u-4)$.

If the thread is off, or if there is no ferry, the assignment reduces
to the T0 skeleton and T0's RHS criterion below applies instead.

*Derivation.* Columnwise: every entry's $m_{12}$-column sums to
$-c+c=0$ (branch-A directly; branch-B via $d_2\cdot(-c/d_2)=-c$ —
the reason EB2 carries $d_2$); exit $m_{12}$-columns give $0$
(before $L$) or $+c$; entry $m_3$-columns give
$\rho_2(\mathbf 1[j\le f^+]-\mathbf 1[j<e_1])$ for branch-A and
$-\rho_2\mathbf 1[j<e_1]$ for branch-B (whence C1, C2).  For exits,
an $e$ with $e_1<e<f^-$ receives $-\rho_2$ from
$P^3_i@f^+$ and neither the $P^3_o@e_1$ interface nor an interior
$B_3$ box — whence C3.  The first exit receives $+\rho_2$ from
$P^3_o$ cancelling $-\rho_2$ from $P^3_i@f^+$; exits
$f^-<e<f^+$ receive the $B_3$ repair; exits past $f^+$ receive
neither thread term.
RHS: $\lambda^Tb/c=-cT_A-\rho_1N_A-d_2T_F+c\Sigma u+\rho_2k_m
+D_{12}+c+\rho_2(I+1)$, which is $<0$ iff (★) after substituting
$D_{12}=2c+\rho_1+\rho_2$ and the violation $T\ge\Sigma u+4$.
Validated: the formula reproduces the machine $\lambda^Tb$ exactly
(e.g. $-132$ baseline at $(12,11,6)$; $+120$ on the failure word
below) and predicted PASS/FAIL correctly at 4/4 parameter points
before the tests were run.

**Consequences (proved).** (i) For $N_A\le1$, (★) holds for EVERY
violating word satisfying C1–C3 ($I\le k_t+k_m-1$ then forces the
LHS $\le0<c$). (ii) In the $q=1$ regime $\rho_1\ge\rho_2$ always
(from $d_1\ge d_2$), so for the extremal-family shape class
($k_m+I+2-T_F=2$) (★) reads $2\rho_2<c+\rho_1$ — true
unconditionally; the extremal family sits exactly one unit inside
the boundary, matching its $\to0^-$ margin.

**Round-8 falsification record for the former iff.** The word
E3A X2 X2 E2B E3A at $(c,\rho_1,\rho_2)=(12,11,6)$ satisfies the
formerly printed C1, C2, and (★) ($12<23$), but its second exit has
exact group-3 coefficient $-\rho_2=-6$.  Its weighted RHS is
$-132$, so the failure is purely columnwise.  C3 is necessary and
repairs the proposition.  The old generated family placed only one
exit before each ferry group and therefore did not exercise this
case.  Exact exhaustive review through length 5 found mismatches for
the former criterion and zero for C1–C3+(★)
(`audits/2026-07-23/verification/review_s17.py`; computational evidence supporting the
paper derivation).

**The rule is INCOMPLETE (counterexample, machine-verified).** The
word E3A X2 E1B X2 E1B E3A (a trailing ferry group closing directly
onto the terminal anchor — a shape absent from the §17.1 enumeration,
which always closes groups with an exit) violates (★) at
$\rho_1=\rho_2$ points: at $(12,11,11)$ the T1 sum is
$\lambda^Tb=+120$ (invalid) while the LP remains INFEASIBLE
($\varepsilon^*=-0.5$) — **Lemma OM survives; only the T1 template
is insufficient**. The optimal dual there is a SECOND template
("T2", suffix-window): restart out-prefix rows $P^{12}_o,P^3_o$ at
the last exit, trailing-ferry envelopes at weight $c$ (not $d_2$),
the terminal anchor's $m_{12}\le D_{12}$ BOX (a row type T1 never
uses), and the terminal prefix rows. Mixed shapes use T1 on the
closed groups and drop trailing ferries to weight $c$.

**Template T2, decoded and proved valid (same session,
`dual_verify2.py`).** For a word whose tail after the last exit
$e^\ast$ consists of branch-B entries only, closing in a branch-A
anchor at $L$ (targets: $t_L$; trailing sum $T_{tr}$), assign
($d_2$-normalized): weight $d_2$ on the terminal EA row, every
trailing-ferry EB2 row, $P^3_o@e^\ast$, and $P^3_i@L$; weight
$\rho_2$ on the terminal $m_{12}\le D_{12}$ box; weight $c$ on
$P^{12}_o@e^\ast$ and $P^{12}_i@L$. *Column algebra (proved, all
in-regime parameters — no $\rho_1{=}\rho_2$ restriction):* trailing
ferry $m_{12}$: $-d_2(c/d_2)+c=0$; terminal $m_{12}$:
$-d_2+\rho_2+c=0$; all $m_3$ columns telescope to $0$; earlier
slots cancel between the paired $o/i$ prefix rows. *RHS (proved):*
$\lambda^Tb=d_2\,(3c+\rho_2-c\,(t_L+T_{tr}))<0\iff t_L+T_{tr}\ge4$.
Machine-confirmed exactly on all trailing shapes at 8 parameter
points including the killing band $\rho_2>c/2$, $\rho_1>\rho_2$
(where T1 fails and the old $\rho_1{=}\rho_2$-only hand form of T2
was insufficient); validity matched the $t_L+T_{tr}\ge4$ criterion
in every case.

**Coverage (computational, exact).** T1-or-T2 certifies
**2,352/2,352** violating word/parameter combinations (the §17.1
family + trailing shapes $\times$ 8 parameter points), zero
uncovered. T1 alone: 2,288; T2 alone: 18 (exactly the trailing
shapes at T1's (★)-failure parameters); both: 46.

**Template T0 (unthreaded skeleton — proved).** Weight $c$ on every
entry row (EA and EB2 alike), every exit cap, and both terminal
prefix rows; no thread, $\mu=0$. Columns: unconditionally
nonnegative (ferry $m_{12}$: $c\rho_2/d_2>0$ — C1/C2 NOT needed).
RHS $<0\iff\rho_2(k_m+1)<c+\rho_1(N_A-1)+c(T-\Sigma u-4)$. T0 covers
the C1-violating and exit-less anchored words that break T1's
columnwise conditions.

**The exhaustive dichotomy gate (`dichotomy_gate.py`).** ALL words
over the full alphabet (incl. $t{=}0$ slots, E2B, thin exits) up to
length 6 — 179,729 violating words $\times$ 4 parameter points
(extremal, killing band, generic): T0-or-T1-or-T2 covers all but
15,520 word/params (T0+T1+T2 vs 131,968 uncovered for T1+T2 alone).
Every uncovered case is LP-INFEASIBLE (Lemma OM survives; zero
feasible violating words — further sufficiency evidence for the
frame). The uncovered classes and their decoded dual structure:
- *pure-B words* (no anchors, no exits): **SOLVED — Template T3
  (proved, three lines).** $\lambda=1$ on every EB2 row, $\mu_3=1$
  on $C^3$, $\mu_{12}=c/d_2$ on $C^{12}$: columns cancel exactly;
  RHS $=c(1+D_{12}/d_2-T)<0$ since $D_{12}/d_2<3$ always
  ($\rho_1<c$) and $T\ge4$. First conservation-augmented template.
  Machine-confirmed 1,240/1,240 exact certificates over all pure-B
  words to length 7 at 5 parameter points incl. $\rho$-extremes
  $(12,11,1)$, $(12,1,1)$;
- *ferry-runs before the first exit* at $\rho_2>c/2$: mixed
  EA/EB2 + terminal-prefix certificates with $B_3$ boxes;
- *tails ending in a bare ferry after the last exit* (e.g.
  E3A E1B X2 E2B, $\varepsilon^*=-0.5$): T2-like with the
  FIRST anchor's $B_{12}$ box.

**The residual classes fell to WINDOWED templates (same session).**
All remaining certificate structure unified into window forms
(`dichotomy_gate.py`; each column identity hand-proved):
- **T2′** (generalized suffix window; subsumes T2): tail after the
  last exit may contain anchors at ANY position — each tail anchor
  takes EA $=d_2$ plus its $B_{12}$ box at $\rho_2$ (column
  $-d_2+\rho_2+c=0$ position-independently).
- **T4 / T4′** (prefix window before the first exit): T4 = EA $c$ /
  EB2 $d_2$ / terminal $P^{12}_i{=}c,P^3_i{=}d_2$; T4′ raises EA to
  $d_2$ with $\rho_2$-boxes. Validity conditions exact (e.g. T4′ at
  $W{=}4$, $N_A{=}1$ reduces to $c^2>\rho_2^2$ — always true).
- **T5** (grand unified window $[a,b]$, $b$ an entry, $a{=}0$ or
  restart rows at the exit $a{-}1$): ferries $d_2$; anchors $d_2$ +
  $\rho_2$-box OR uniform $c$ (per-anchor mode choice — both
  column-valid); exits INSIDE the window via the exit-box identity
  XC $c$ + $B_3$ box $\rho_2$ (exit $m_3$ column $c+\rho_2-d_2=0$);
  terminal $P^{12}_i{=}c$, $P^3_i{=}d_2$. KEY ARITHMETIC: a thin
  exit costs exactly $cd_2$ (= one target unit) and a mid exit
  $2cd_2$, so the anchor-free validity condition is
  $W-\Sigma u(\text{win})>D_{12}/d_2+1$, and $D_{12}/d_2<3$ always
  $\Rightarrow$ **the full window certifies every anchor-free
  violating word outright** ($W-\Sigma u\ge4$); each anchor perturbs
  the threshold by $<1$ in $d_2$-mode or earns $\rho_1$-credit in
  $c$-mode.
- **Windowed T0** (uniform $c$ on a window, $P^3_i{=}c$): covers the
  extremal-point multi-anchor shapes (validity for the two-anchor
  window: $2\rho_2<c+\rho_1$ — always in-regime).

**Gate progression** (exhaustive, all words to length 6, full
alphabet, 179,729 violating words $\times$ 4 parameter points =
718,916 pairs): T1+T2 alone left 131,968 uncovered $\to$ +T0:
15,520 $\to$ +T4/T4′/T2′: 3,182 $\to$ +T5: 126 $\to$ +windowed T0:
24 $\to$ +per-anchor mixed modes: (final count in gate log). The
same-session log reported every intermediate uncovered pair
LP-infeasible.  Round 8 could reproduce the final exact coverage
count, but the checked-in program does not preserve every historical
intermediate set or its LP decisions; the intermediate LP sentence is
therefore retained only as **computational evidence, not independently
reproduced by round 8**.

**Historical status after round-8 adversarial review (superseded by
§§17.5–18): T0, corrected Proposition
T1, T2′, T3, T4/T4′, T5, windowed-T0 = proved on paper (internally
audited; pending external review). Remaining for the $s\notin S$
branch of Lemma OM —
the COVERAGE THEOREM: prove the by-shape case split — every
violating word admits a valid window/template choice (each
template's validity condition is exact and proved; the split is
purely combinatorial; the exhaustive gate is its standing
falsifier). Then: $s\in S$ placements; PC1d model extension; the
frame's general-sufficiency conjecture (round 6) still underlies
everything.**

### §17.3 The box-compensated window frame; COMPLETE gate coverage (session 5, final block)

**Definition (the single-window certificate family).** A *certificate
choice* for a word is: a window $[a,b]$ ($b$ an entry with $t\ge1$;
$a=0$, or $a{-}1$ an exit carrying restart rows
$P^{12}_o@{a{-}1}=c$, $P^3_o@{a{-}1}=\delta$); a *frame*
$\delta\in\{c,d_2\}$ (the weight of $P^3_i@b$; $P^{12}_i@b=c$
always); and a per-entry weight $w_j\in\{c,d_2\}$ on each in-window
entry row ($t\ge1$; $t{=}0$ slots carry nothing), with exits at
$\mathrm{XC}=c$. Column deficits are repaired mechanically by the
slot's own boxes: entries take $\beta_{12}=(w_j-c)^+$ on
$m_{12}\le D_{12}$ (anchors only; ferries have $m_{12}$-slack) and
$\beta_3=(w_j-\delta)^+$ on $m_3\le c$; exits take
$\beta_3=(\delta-c)^+$. Every column then cancels or is positive BY
CONSTRUCTION (the six identities: anchor $-w+c+\beta_{12}$ /
$-w+\delta+\beta_3$; ferry $-w c/d_2+c\ge0$ / $-w+\delta+\beta_3$;
exit $c-c$ / $c+\beta_3-\delta$; plus the restart/terminal pairing
for out-of-window slots) — so **validity is purely the sign of the
weighted RHS**, an explicit linear formula in the window data.
Writing $B_j=c$ for a thin exit and $B_j=2c+\rho_2$ for a mid
exit, that formula is
$$\begin{aligned}
R={}&cD_{12}+\delta c\\
&+\sum_{j\in A}\!\left[-w_j(t_jc+\rho_1)
 +(w_j-c)^+D_{12}+(w_j-\delta)^+c\right]\\
&+\sum_{j\in F}\!\left[-w_jt_jc+(w_j-\delta)^+c\right]
 +\sum_{j\in X}\!\left[cB_j+(\delta-c)^+c\right].
\end{aligned}$$
T0, T2′, T4/T4′, T5, and windowed-T0 are named choices in this
family.  Threaded T1 is a $c$-frame base plus an incremental
$\rho_2$ block (made explicit in §17.4), and T3 uses conservation
equalities; the former claim that literally every template was one
single-window extreme point is withdrawn.  The last-discovered
single-window mode is a
$c$-frame ferry upgrade $w=d_2+B_3$-box, with RHS gain
$\rho_2c(t-1)$ per $t\ge2$ ferry.

**Gate result (exhaustive, exact; round-8 reproduced).** With the family
enumerated economically, the falsify-first gate covers
**718,916/718,916** violating word/parameter pairs (ALL words to
length 6 over the complete alphabet — targets $t\in\{0,1,2,3\}$,
both branches, both exit classes — at 4 parameter points incl. the
extremal and killing regimes): **zero uncovered**, every
certificate exact and self-validating in `Fraction` arithmetic.
Progression: 131,968 (T1+T2 only) $\to$ 15,520 $\to$ 3,182 $\to$
126 $\to$ 24 $\to$ 6 $\to$ **0**. Zero feasible violating words
were found at any stage (frame-sufficiency evidence).

**Round-8 length-7 correction and rerun.** The pre-review checked-in
gate had omitted the master-span template (M), despite the prose
counting it, and therefore left four pairs uncovered at
$(c,\rho_1,\rho_2)=(12,11,11)$.  All four have exact (M)
certificates, with RHS values $-12,-12,-12,-144$.  After implementing
`master_weights_all`, the full exact rerun checked 1,582,030 violating
words through length seven, each at four parameter points, with zero
uncovered.  This is finite computational evidence at certificate
grade, not a proof of the all-length Coverage Theorem.

**Historical coverage state after round 8 (superseded by §17.5).**
Anchor-free words: PROVED covered (full-window
$d_2$-frame; violation alone gives RHS $\le d_2(D_{12}/d_2+1-4)<0$).
All-$d_2$-mode words: proved covered whenever
$\rho_1\ge2\rho_2+\rho_2^2/c$, or $n_d<(c+2\rho_2-\rho_1)/A_d$ with
$A_d=2\rho_2+\rho_2^2/c-\rho_1$. The remaining general statement —
**Coverage Theorem: for every violating word some choice has
negative RHS** (all lengths, all in-regime parameters) — is a
finite min-cost case analysis over the family, with the exhaustive
gate as its standing falsifier. **Status: all column identities and
RHS formulas proved; coverage = Computational evidence at
certificate grade (exhaustive to length 7 at four parameter points);
the general Coverage
Theorem is the single remaining obligation of the $s\notin S$
branch.**

### §17.4 The Coverage case analysis (session 5, final push): what is proved, and the one remaining statement

*Setting: $s\notin S$, all terminals inside; $q=1$ so
$\rho_2\le\rho_1<c$.  Round-8 adversarial review found and repaired
three false local statements in the former version of this section;
the full record and exact counterexamples are in
`audits/2026-07-23/reviews/REVIEW-S17-ROUND8.md`.*

**Position Lemma P4 (round-8 audited).** Any violating word whose
pre-first-exit target mass is $\ge4$ is T4-covered.  Put
$a=\rho_1/c$, $b=\rho_2/c$, so $0<b\le a<1$.  Under T4 the minimum
normalized credits for target sizes $1,2,3$ are
$$g_1=1+b,\qquad g_2=2+\min(a,2b),\qquad g_3=3+a,$$
against fixed cost $3+a+2b$.  The inclusion-minimal target
compositions of mass at least four are
$1111,211,22,31,32,33$.  Their credit surpluses are
$$1+2b-a,\quad1+\min(a,2b)-a,\quad
1+2\min(a,2b)-a-2b,\quad1-b,\quad
2-2b+\min(a,2b),\quad3+a-2b,$$
all strictly positive (for the third, split at $a=2b$).
Additional entries add positive credit. $\blacksquare$

**Position Lemma S4 (round-8 corrected and audited).** Any violating
word whose post-last-exit target mass is $\ge4$ is covered by a
best-mode $d_2$-frame suffix window: target-1/2 anchors use
$c$-mode; target-3 anchors use $d_2$-mode with their $B_{12}$ box;
ferries use $d_2$-mode.  The former claim that the all-$d_2$ T2′
assignment always works is FALSE: at $(12,11,11)$,
E3A E3A X2 E1A E1A E1A E1A has tail mass $4$ but T2′ RHS
$736>0$; the corrected window has RHS $-276$.

For the corrected window, replace P4's $g_3$ by
$g_3=3+a+b-b^2$.  On the same six minimal compositions, only the
last three surpluses change, to
$$1-b^2,\qquad2-b-b^2+\min(a,2b),\qquad3+a-2b^2,$$
again strictly positive. $\blacksquare$

**Consequence.** A hard word has pre-first-exit and post-last-exit
target mass at most three.  This permits one target-3 anchor on EACH
boundary; it does not imply $N_3^{\rm in}\ge N_3-1$.

**The explicit master-span certificate (M) (round-8 audited).**
Start with the full-word T0 certificate.  Choose a block $J=[a,b]$
with $a=0$ or $a-1$ an exit, $b$ a positive entry, and every ferry
inside $J$.  Add weight $\rho_2$ to: every enclosed EB2 row; every
enclosed target-3 EA row and its $B_{12}$ box; every enclosed exit's
$B_3$ box; $P^3_i@b$; and, if $a>0$, $P^3_o@{a-1}$.

The paired prefix rows give $+\rho_2$ on entries and $-\rho_2$ on
exits in $J$.  Ferry upgrades consume exactly T0's
$c\rho_2/d_2$ group-12 slack; target-3 $B_{12}$ boxes repair their
group-12 upgrades; exit $B_3$ boxes repair the group-3 deficits.
All other columns cancel or remain positive.  If $I_J$ is the number
of exits in $J$ and $N_{3,J}$ the number of target-3 anchors in $J$,
the assignment is a valid certificate iff
$$\rho_2(k_m+I_J+2)<c+cs+\rho_1(N_A-1)+\rho_2T_F
+N_{3,J}\rho_2(c-\rho_2)/c.$$
This is an exact all-parameter column/RHS identity.  Choosing the
interface immediately before the first ferry and ending at the last
ferry reproduces the extremal criterion $2\rho_2<c+\rho_1$ and
removes T1's C1–C3 restrictions.

**The boundary coincidence (round-8 audited).** If the word has at
least one ferry and every all-ferry master span fails, drop the
nonnegative target-3 credit and use
$I_J\le k_t+k_m$:
$$\rho_2(k_m+k_t+k_m+2)\ge
c+cs+\rho_1(N_A-1)+\rho_2T_F.$$
Substitute
$T_A+T_F=k_t+2k_m+4+s$, cancel $\rho_2T_F$, and obtain
$$\rho_2T_A\ge c+2\rho_2-\rho_1+\rho_1N_A+s(c+\rho_2).$$
Since $T_A\le3N_A$,
$$N_A(3\rho_2-\rho_1)\ge c+2\rho_2-\rho_1.$$
CORE′ kills the complementary weak inequality.  This exact boundary
implication is sound; the further claim that the residue must contain
many in-span target-3 anchors is NOT proved.

**Multi-thread split lemma (round-8 correction; proved).** In one
incremental block, split between consecutive upgraded entries whose
gap contains $g\ge1$ exits.  The split removes $g$ $B_3$ boxes
(saving $gc\rho_2$), adds one $P^3_i$ interface (cost
$c\rho_2$), and adds a zero-RHS $P^3_o$ interface.  Hence
$$R_{\rm split}-R_{\rm one}=c\rho_2(1-g).$$
The split is neutral for $g=1$ and strictly better for $g\ge2$.
The former iff $\rho_2g>3c+\rho_1+2\rho_2$ is FALSE for the
master-span thread: at $(5,3,3)$ the word
X2 E1B X2 X2 E2B E1A E3A E3A has one-span RHS $+5$ but two-thread
RHS $-10$, although $6<24$.  For disjoint incremental blocks, every
new prefix-out row is paired with the next prefix-in row, so the
interface columns cancel; entry and exit repairs are supported inside
their own blocks.  Summing the block multipliers therefore leaves
every column nonnegative and makes the displayed RHS changes additive.

**THE REMAINING STATEMENT AT THE END OF SESSION 5 (then open;
superseded by §17.5).** For every violating word with boundary target
mass at most three, CORE′ surviving, and V3/V6/all master-span and
multi-thread choices failing, prove that some box-compensated
window/thread certificate has negative RHS, or find a feasible
two-ledger word.  The earlier statistics hunt used the false bound
$N_3^{\rm in}\ge N_3-1$; `coverage_hunt2.py` now conservatively uses
zero target-3 span credit.  Therefore “the residue is the
many-in-span-$t3$ side” is a heuristic, not a reduction.

**Historical round-8 status (superseded by §17.5).** Coverage
Theorem = Partially proved (P4, corrected S4,
explicit (M), boundary implication, and multi-thread column/split
identities proved on paper and internally audited; general coverage
Open).  The exact gate is a standing finite falsifier only.

**Decision procedure after round 8.** Compute the exact RHS of
arbitrary disjoint incremental blocks, retaining both boundary
target-3 possibilities; test engineered length 10–16 interleavings.
If the best block/window family remains neutral, extract optimal LP
duals.  A feasible two-ledger word refutes that relaxation route,
not Lemma OM or Conjecture 1; otherwise any proposed all-length
coverage argument still requires a paper proof and review.

### §17.5 The all-length enhanced-run proof (session 6; supersedes §17.4's open status)

Put \(a=\rho_1/c\), \(b=\rho_2/c\), and
\(C=3+a+b\).  In an entry-run \(R\), let \(T_R,A_R,B_{2,R},F_R,N_{3,R}\)
denote respectively target total, positive A entries, target-2 B
entries, positive B entries, and target-3 A entries.  Define
\[
 q_R=T_R+aA_R+bB_{2,R}
     +b\bigl(F_R+(1-b)N_{3,R}-1\bigr)^+.
\tag{17.5.1}
\]
A thin exit costs \(1\), and an S2X-mid exit costs \(2+b\).

**Enhanced-run certificate.** For any aligned interval of consecutive
positive runs, the \(c\)-frame may be augmented as follows: upgrade
every target-2 B entry locally; and, in each profitable run, add a
\(\rho_2\) group-3 prefix block and upgrade every B and target-3 A
entry.  The exact normalized score is the sum of (17.5.1) minus the
adjusted exit costs.  Every column is nonnegative, and the four
boundary costs are
\[
\begin{array}{c|c}
\text{prefix}&C(1-\sigma)\\
\text{internal}&C\\
\text{suffix}&h\\
\text{global}&h-\sigma C,
\end{array}
\qquad
h=i_1(1+a)+i_2(1+b)+i_3,
\tag{17.5.2}
\]
where \(\sigma=\mathbf1[s\in S]\).  Suffix/global frames use grouped
conservation.  Their weighted RHS is exactly \(-c^2\) times
score-minus-boundary-cost.  The full column calculation, including
the position-zero \(s\in S\) repair, is `proofs/Msverify/K3/Q1/S2X.md` §§2–3.

If a one-run score is at most \(C\), complete enumeration of the
integer partitions of \(T_R\) gives
\[
\begin{array}{c|ccc}
T_R&1&2&3\\ \hline
\min q_R&1&2+b&3+\min(a,2b),
\end{array}
\tag{17.5.3}
\]
and \(T_R\le3\); every target-four partition has score strictly
larger than \(C\).

Define
\[
\Phi(L)=
\begin{cases}
0&L<1,\\
1&1\le L<2,\\
2&2\le L<3+b,\\
3&3+b\le L.
\end{cases}
\tag{17.5.4}
\]
Let \(L\) be the maximum adjusted score of a prefix term shifted by
\(\sigma C\), or an internal interval ending at the current run, and
let \(V\) be raw target-minus-exit balance shifted by \(3\sigma\).
Initialize \(L_0=\sigma C,V_0=3\sigma\).  For a gap of raw/adjusted
cost \(U,E\) and next run \(t,q\),
\[
L'=\max(q,L-E+q),\qquad V'=V-U+t.
\tag{17.5.5}
\]
Under \(L'\le C\), the implication
\[
V\le\Phi(L)\quad\Longrightarrow\quad V'\le\Phi(L')
\tag{17.5.6}
\]
has only three nontrivial cases:
\((\Phi(L),U)=(2,1),(3,1),(3,2)\).  For \(U=2\), both two-thin
\((E=2)\) and one-mid \((E=2+b)\) are checked.  Substitution of
(17.5.3) gives the next potential or forces \(L'>C\); the complete
case table is `proofs/Msverify/K3/Q1/S2X.md` §5.  The same three cases prove the
trailing-exit transition.

At word end, absence of a suffix/global certificate gives \(L\le h\).
Directly,
\[
\Phi(h)=i_1+i_2+i_3=:I.
\]
But an S2X Hoffman violation gives
\[
V_{\rm end}=3\sigma+T-U\ge1+I,
\]
contradicting (17.5.6).  This includes leading/trailing exits,
target-zero slots, the no-positive-run case, both source placements,
and all terminal placements.  Hence D16.1 is infeasible for every
violating shape, and Theorem REL proves S2X-q1.

**Status:** **Proved on paper (internally audited; pending external
specialist review).**  Full proof: `proofs/Msverify/K3/Q1/S2X.md`; independent audit:
`proofs/Msverify/K3/Q1/reviews/InternalAudit.md`.  Exact finite gates are evidence only.
**Dependencies:** PRE, the corrected S2X REL (§16), grouped ordered
rows, and the target-range facts.  **Unproved claims used:** none.

---

## §18. The PC1(d) model extension and terminal-thread proof (session 6)

The residual PC1 witness class has \(s\notin W\), crosses \(U_3\),
and has a designated exit \(a^\ast\) with count cap one,
\(x_{a^\ast}<d_2\), and \(X^3(a^\ast)=0\).  Ordinary thin exits have
unit/mass \((1,<c)\), ordinary mid exits \((2,<d_2)\), and the
designated exit \((1,<d_2)\).  Every terminal placement is retained,
and the violation is \(T-U\ge1+I\).

**Theorem REL-PC1D.** Every residual PC1 Hoffman witness induces this
ordered configuration.  The cap differs from CAP-M1 only on
\(a^\ast\), so any violating witness must have
\(a^\ast\in\delta^+(W)\).  Z-REGION supplies \(X^3(a^\ast)=0\);
PRE, conservation, the entry ceiling, and the integral Hoffman
violation supply the remaining rows.  This is a separate
correspondence, not the withdrawn D16.1 parenthetical.

For a run, put
\[
b_R=T_R+aA_R+bB_{2,R},\quad
w_R=F_R+(1-b)N_{3,R},\quad
q_R=b_R+b(w_R-1)^+,\quad r_R=b_R+bw_R.
\tag{18.1}
\]
The ordinary exit costs are \(1\) for thin and \(1+b\) for mid or
designated.  The ordinary state \(L\) uses \(q_R\).  The second state
\(R\) opens an extra \(\rho_2\) group-3 conservation thread, repairs
every later exit with a \(B_3\) box, and uses \(r_R\).  Its extra exit
cost is \(b\) at every non-designated exit and zero at \(a^\ast\);
its terminal cost is \(h+b i_3\).  The exact multiplier construction
and column/RHS calculation are `proofs/Msverify/K3/Q1/PC1D.md` §§2–3.

Across a gap of ordinary/open costs \(g,G\),
\[
L'=\max(q,L-g+q),\qquad
R'=\max(r,L-g+r,R-G+r).
\tag{18.2}
\]
With \(\mu=\min(a,2b)\), no ordinary certificate implies target at
most three and the run minima
\[
\min q=(1,2+b,3+\mu),\qquad
\min r=(1+b,2+\mu,>3+b).
\tag{18.3}
\]
Before the designated exit, raw levels \(V=1,2,3\) force
\[
(L,R)\ge(1,1+b),\ (2+b,2+\mu),\ (3+b,3+b),
\]
with
\[
L\ge3+\mu\ \lor\ R\ge3+\mu+b
\quad(V=3).
\]
After it, the \(L\)-thresholds become \(1,2,3\), the \(R\)-thresholds
stay \(1+b,2+\mu,3+b\), and the last disjunction becomes
\[
L\ge3+\mu-b\ \lor\ R\ge3+\mu+b.
\]
The only gaps requiring work have raw cost one or two:
thin, mid, two thin, designated, and designated-plus-thin.  The
complete transition table in `proofs/Msverify/K3/Q1/PC1D.md` §4 proves these invariants
and \(V\le3\); no gap type or branch of either disjunction is omitted.

The terminal table then closes every \(I=0,1,2,3\) placement.  The
only no-tail case requiring \(R\) is \(I=2,V=3\); each of its three
terminal-thread costs is strictly below \(3+b\).  With trailing
exits, \(V\le3\) leaves only raw tail totals one or two, whose thin,
mid, two-thin, designated, and designated-plus-thin cases are listed
separately in `proofs/Msverify/K3/Q1/PC1D.md` §5.  Therefore every violating PC1D shape
has an exact negative-RHS certificate.  REL-PC1D rules out the
residual crossing witness; combined with the three PC1 witness
classes already proved impossible in §12, PC1 follows.

**Status:** **Proved on paper (internally audited; pending external
specialist review).**  Full proof and correspondence:
`proofs/Msverify/K3/Q1/PC1D.md`; independent audit: `proofs/Msverify/K3/Q1/reviews/InternalAudit.md`.
**Dependencies:** CAP-M1, PRE, Z-REGION, the three previously closed
PC1 witness classes, and the entry range/branch facts.
**Unproved claims used:** none.

**Q1 status.** S2X-q1 and PC1(d) are proved on paper and internally
audited.  Queue item Q1 is closed at paper level.  Q2 remains open;
no \(m=1,q=1\), \(k=3\), or general-conjecture resolution follows
without it.
