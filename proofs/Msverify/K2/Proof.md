# The Morell–Skutella Conjecture for Two Commodities

*A formal, self-contained proof document. Status: rigorous, modulo one
published theorem (Theorem 3.1 below), cited with its exact published
statement. Companion machine verification: §8. Source collection:
`proofs/Msverify/EstablishedBounds/Proof.md` (unchanged); audit trail:
`audits/global/INVENTORY-2.md` (items T-L1, T-L2, T-A).*

---

## 1. Definitions

**Definition 1.1 (digraph, paths).** A *finite directed graph*
$D=(V,A)$ consists of finite sets $V$ (vertices) and $A$ (arcs) with
maps $\operatorname{tail},\operatorname{head}\colon A\to V$ (parallel
arcs are permitted). A *directed path* from $u$ to $v$ is a sequence of
arcs $a_1,\dots,a_r$ with $\operatorname{tail}(a_1)=u$,
$\operatorname{head}(a_r)=v$,
$\operatorname{head}(a_j)=\operatorname{tail}(a_{j+1})$ for $1\le j<r$,
and pairwise distinct visited vertices. $D$ is *acyclic* (a DAG) if it
contains no directed cycle. For a path $P$ we write
$\mathbf 1_P\in\{0,1\}^A$ for its arc-indicator and $a\in P$ for
$\mathbf 1_P(a)=1$.

**Definition 1.2 (flows).** For $f\in\mathbb R^A$ and $v\in V$, the
*divergence* is
$\operatorname{div}(f)(v):=\sum_{a:\,\operatorname{tail}(a)=v}f_a-
\sum_{a:\,\operatorname{head}(a)=v}f_a$. Given $s,t\in V$ and
$d\in\mathbb R_{\ge0}$, an *$s$–$t$ flow of value $d$* is $f\ge0$ with
$\operatorname{div}(f)=d(\mathbf 1_s-\mathbf 1_t)$ (as functions on
$V$; $\mathbf 1_v$ is the vertex indicator).

**Definition 1.3 (instance; fractional flow).** An *instance* consists
of a finite DAG $D$, a source $s\in V$, terminals
$t_1,\dots,t_k\in V\setminus\{s\}$, and demands
$d_1\ge d_2\ge\cdots\ge d_k>0$ (reals, indexed in non-increasing
order); $d_{\max}:=d_1$. A *fractional flow* is a vector
$x\in\mathbb R^A_{\ge0}$ **together with** a commodity decomposition
$x=\sum_{i=1}^k x^i$ in which each $x^i$ is an $s$–$t_i$ flow of value
$d_i$. (The decomposition is part of the data; this matches the
problem statement, §2.)

**Definition 1.4 (unsplittable flow).** An *unsplittable flow* (or
*routing*) selects one directed $s$–$t_i$ path $P_i$ for each
commodity; its load is $y:=\sum_{i=1}^k d_i\mathbf 1_{P_i}$.

**Conjecture 1 (Morell–Skutella).** For every instance and every
fractional flow $x$ there exists an unsplittable flow $y$ with
$$x_a-d_{\max}\ \le\ y_a\ \le\ x_a+d_{\max}\qquad\text{for every }a\in A.$$

**Theorem (main result of this document).** Conjecture 1 holds for
$k=2$.

---

## 2. Preliminaries

**Lemma 2.1 (path decomposition; arc-load bound).** *Let $D$ be a
finite DAG and $f$ an $s$–$t$ flow of value $d\ge0$ with $t\ne s$. Then
there exist directed $s$–$t$ paths $Q_1,\dots,Q_r$ ($r\ge0$) and
weights $w_1,\dots,w_r>0$ with $f=\sum_{j=1}^r w_j\mathbf 1_{Q_j}$ and
$\sum_{j=1}^r w_j=d$. Consequently $0\le f_a\le d$ for every arc $a$.*

*Proof.* Induction on $|\operatorname{supp}(f)|$.

*Base.* If $f=0$: evaluating the divergence identity at $s$ gives
$d=0$, and the empty decomposition ($r=0$) works.

*Step.* Let $f\ne0$. First, $D$ carries no nonzero circulation: a
maximal walk along support arcs of a circulation can neither terminate
(every visited vertex with an entering support arc has a leaving one,
by conservation) nor revisit a vertex (acyclicity) — contradicting
finiteness. Hence $\operatorname{div}(f)\ne0$, so $d>0$ and some
support arc leaves $s$. Construct a walk from $s$ along support arcs:
at any reached vertex $v\notin\{s,t\}$, conservation
$\operatorname{div}(f)(v)=0$ together with a positive entering arc
provides a positive leaving arc; at $s$, re-entry is impossible
(acyclicity: the walk would close a cycle); vertices cannot repeat
(acyclicity); finiteness forces termination, possible only at $t$.
This yields an $s$–$t$ path $Q$ with
$f_a>0$ on all $a\in Q$.

Next, no support arc of $f$ enters $s$: from such an arc, walk
BACKWARD along support arcs; at every vertex other than $s$ (where
$\operatorname{div}(f)=0$ or $=-d\le 0$ at $t$), a positive entering
arc exists whenever a positive leaving arc does (conservation at
internal vertices; at $t$ the divergence $-d\le0$ likewise forces an
entering arc); vertices cannot repeat (acyclicity), so by finiteness
the backward walk terminates — which is possible only at a vertex
whose divergence is strictly positive, i.e. at $s$; but reaching $s$
backward from an arc entering $s$ closes a directed cycle,
contradicting acyclicity. Hence
$\sum_{a:\operatorname{head}(a)=s}f_a=0$, so with $a_1$ the first arc
of $Q$: $f_{a_1}\le\sum_{a:\operatorname{tail}(a)=s}f_a=
\operatorname{div}(f)(s)=d$.

Let $w:=\min_{a\in Q}f_a>0$ and $g:=f-w\mathbf 1_Q$. Then: $g\ge0$
(choice of $w$); $\operatorname{div}(g)=(d-w)(\mathbf 1_s-\mathbf
1_t)$ (linearity and $\operatorname{div}(\mathbf 1_Q)=\mathbf 1_s-
\mathbf 1_t$); and $d-w\ge0$ because $w\le f_{a_1}\le d$ as just
shown. $g$ has strictly smaller support ($g$ vanishes on the
bottleneck arc of $Q$); induct, and append $(Q,w)$.

*Load bound.* $f_a=\sum_{j:\,a\in Q_j}w_j\le\sum_{j=1}^r w_j=d$ since
each path uses $a$ at most once and all weights are positive;
$f_a\ge0$ by Definition 1.2. $\square$

**Lemma 2.2 (scaling and sums).** *If $f$ is an $s$–$t$ flow of value
$d$ and $\alpha\ge0$, then $\alpha f$ is an $s$–$t$ flow of value
$\alpha d$. If $f_i$ is an $s$–$t_i$ flow of value $d_i$ for
$i=1,\dots,k$, then $f:=\sum_i f_i\ge0$ and
$\operatorname{div}(f)=(\sum_i d_i)\mathbf 1_s-\sum_i d_i\mathbf
1_{t_i}$; in particular $(f_1,\dots,f_k)$ is a commodity decomposition
witnessing $f$ as a fractional flow for demands $(d_1,\dots,d_k)$ when
the $d_i$ are non-increasing and positive.*

*Proof.* $\operatorname{div}$ is linear; nonnegativity is preserved
under nonnegative scaling and addition; the divergence expressions
follow termwise. $\square$

---

## 3. The imported theorem

**Theorem 3.1 (Morell & Skutella, *Mathematical Programming* 192
(2022), Theorem 4; preliminary version IPCO 2020).** Exact published
statement (extracted verbatim from the paper's PDF and verified against
it): *"If the demand values are integer multiples of each other, i.e.,
$d_k \mid d_{k-1} \mid \dots \mid d_1$, then any flow $x$ can be
written as a convex combination of unsplittable flows such that each
such unsplittable flow $y$ satisfies
$x_a - d_{\max} \le y_a \le x_a + d_{\max}$ for all $a \in A$."*
Divisibility is over the reals: $a\mid b\iff b=ca$ for some
$c\in\mathbb Z$. The setting is that of Definition 1.3 (single-source
DAG; every fractional flow; weak inequalities).

**Corollary 3.2 (existence form).** *For demands
$e_k\mid e_{k-1}\mid\cdots\mid e_1$ (non-increasing, positive) and
every fractional flow $x'$ for these demands, there exists at least one
unsplittable flow $y'$, given by paths $P_1,\dots,P_k$, with
$|y'_a-x'_a|\le e_{\max}:=\max_ie_i$ for every arc $a$.*

*Proof.* A convex combination is over a nonempty family; any member is
such a $y'$. $\square$

*(Theorem 3.1 is the sole external mathematical dependency of this
document. Everything else is proved from Definitions 1.1–1.4.)*

---

## 4. The rounding chain

**Definition 4.1 (bottom-up floor chain; residuals).** Given demands
$d_1\ge\cdots\ge d_k>0$, define
$$e_k:=d_k,\qquad
e_i:=\Bigl\lfloor\frac{d_i}{e_{i+1}}\Bigr\rfloor e_{i+1}
\quad(i=k-1,\dots,1),\qquad \rho_i:=d_i-e_i .$$

**Lemma 4.2 (chain properties).** *With Definition 4.1: for every
$i\in\{1,\dots,k-1\}$: (a) $e_{i+1}\mid e_i$; (b)
$0<e_{i+1}\le e_i\le d_i$; (c) $0\le\rho_i<e_{i+1}\le d_{i+1}$; and
$\rho_k=0$. Consequently $e_k\mid e_{k-1}\mid\cdots\mid e_1$ and
$e_1=e_{\max}$.*

*Proof.* Reverse induction on $i$; base $i=k$: $e_k=d_k>0$,
$\rho_k=0$, $e_k\le d_k$. Inductive step: assume
$0<e_{i+1}\le d_{i+1}$. Since $d_i\ge d_{i+1}\ge e_{i+1}>0$, the
multiplier $m_i:=\lfloor d_i/e_{i+1}\rfloor$ is an integer with
$m_i\ge1$ (because $d_i/e_{i+1}\ge1$). (a): $e_i=m_ie_{i+1}$ with
$m_i\in\mathbb Z$. (b): $e_i=m_ie_{i+1}\ge e_{i+1}>0$; and
$m_i\le d_i/e_{i+1}$ (floor) with $e_{i+1}>0$ gives $e_i\le d_i$.
(c): $\rho_i=d_i-e_i\ge0$ by (b); $d_i/e_{i+1}<m_i+1$ (floor) with
$e_{i+1}>0$ gives $d_i<e_i+e_{i+1}$, i.e. $\rho_i<e_{i+1}$; and
$e_{i+1}\le d_{i+1}$ is the inductive hypothesis. The full chain
divides pairwise because each consecutive ratio is an integer and
products of integers are integers; $e_1=\max_ie_i$ by the monotonicity
in (b). $\square$

---

## 5. The reduction

**Construction 5.1.** Let $x=\sum_{i=1}^kx^i$ be a fractional flow for
demands $(d_1,\dots,d_k)$, and let $e_1\ge e_2\ge\cdots\ge e_k$ be ANY
values with $e_k\mid\cdots\mid e_1$ and $0<e_i\le d_i$ for all $i$;
write $\rho_i:=d_i-e_i\ge0$. Define
$$x':=\sum_{i=1}^k\frac{e_i}{d_i}\,x^i .$$
By Lemma 2.2 (scaling with $\alpha_i=e_i/d_i\in(0,1]$, then summing),
$x'$ with the decomposition $((e_i/d_i)x^i)_i$ is a fractional flow for
the demands $(e_1,\dots,e_k)$, which are non-increasing, positive, and
form a divisibility chain. By Corollary 3.2 there are paths
$P_1,\dots,P_k$ (one $s$–$t_i$ path per $i$) with
$$\bigl|y'_a-x'_a\bigr|\ \le\ e_1\quad\text{for every }a,\qquad
\text{where } y':=\textstyle\sum_ie_i\mathbf 1_{P_i}. \tag{5.1}$$
Define the routing $y:=\sum_id_i\mathbf 1_{P_i}$ (the SAME paths,
carrying the original demands). Note $y$ is an unsplittable flow for
the original instance (Definition 1.4).

**Lemma 5.2 (residual riding).** *In Construction 5.1, for every arc
$a$:*
$$|y_a-x_a|\ \le\ e_1+\sum_{i=1}^k\rho_i .$$

*Proof.* Fix an arc $a$. Three atomic steps.

*Step 1 (two identities).* From $d_i=e_i+\rho_i$, termwise
($x^i_a=\frac{e_i}{d_i}x^i_a+\frac{\rho_i}{d_i}x^i_a$ and
$d_i\mathbf 1_{P_i}(a)=e_i\mathbf 1_{P_i}(a)+\rho_i\mathbf
1_{P_i}(a)$):
$$x_a=x'_a+\sum_{i=1}^k\frac{\rho_i}{d_i}x^i_a,\qquad
y_a=y'_a+\sum_{i=1}^k\rho_i\mathbf 1_{P_i}(a).$$

*Step 2 (per-commodity box).* For each $i$:
$$\rho_i\mathbf 1_{P_i}(a)-\frac{\rho_i}{d_i}x^i_a\ \in\
[-\rho_i,\ \rho_i].$$
Sources: $0\le x^i_a\le d_i$ by Lemma 2.1 applied to the flow $x^i$
(this is the sole use of acyclicity in the reduction), hence
$0\le\frac{\rho_i}{d_i}x^i_a\le\rho_i$ (using $\rho_i\ge0$, $d_i>0$);
and $\rho_i\mathbf 1_{P_i}(a)\in\{0,\rho_i\}$. The difference of two
elements of $[0,\rho_i]$ lies in $[-\rho_i,\rho_i]$.

*Step 3 (assembly).* Subtracting Step 1's identities:
$$y_a-x_a=(y'_a-x'_a)+\sum_{i=1}^k\Bigl(\rho_i\mathbf 1_{P_i}(a)-
\frac{\rho_i}{d_i}x^i_a\Bigr).$$
The triangle inequality with (5.1) for the first term and Step 2 for
each summand gives $|y_a-x_a|\le e_1+\sum_{i=1}^k\rho_i$. $\square$

---

## 6. The main theorem

**Theorem 6.1 (Conjecture 1 for $k=2$).** *For every instance with two
commodities (Definition 1.3, $k=2$) and every fractional flow $x$,
there exists an unsplittable flow $y$ with
$x_a-d_{\max}\le y_a\le x_a+d_{\max}$ for every arc $a$.*

*Proof.* Apply Definition 4.1 with $k=2$: $e_2=d_2$ and
$e_1=\lfloor d_1/d_2\rfloor d_2$, so $\rho_2=0$ and $\rho_1=d_1-e_1$.
By Lemma 4.2, $(e_1,e_2)$ satisfies the hypotheses of
Construction 5.1: $e_2\mid e_1$, $0<e_2\le e_1$ (part (b)),
$e_1\le d_1$, $e_2\le d_2$. Construction 5.1 yields a routing $y$, and
Lemma 5.2 gives, for every arc,
$$|y_a-x_a|\ \le\ e_1+\rho_1+\rho_2\ =\ e_1+(d_1-e_1)+0\ =\ d_1\ =\
d_{\max},$$
which is the two-sided bound with weak inequalities. $\square$

**Dependencies used:** Definitions 1.1–1.4; Lemmas 2.1, 2.2, 4.2, 5.2;
Corollary 3.2 (= Theorem 3.1, external).
**Assumptions used:** finite DAG (only inside Lemma 2.1); $k=2$;
$d_1\ge d_2>0$; the fixed commodity decomposition (Definition 1.3).
**Unproved claims used:** none beyond the cited Theorem 3.1.

---

## 7. Formal remarks

**Remark 7.1 (novelty; priority caveat).** Direct search of the five
reference papers (Dinitz–Garg–Goemans 1999; Morell–Skutella 2022;
Traub–Vargas Koch–Zenklusen 2024; Almoghrabi–Skutella–Warode 2025/26;
Swamy–Traub–Vargas Koch–Zenklusen 2026) and three live literature
sweeps (2026-07-23; ledger in `docs/LITERATURE.md`) found no resolution of
the $k=2$ case and no additive-residual rounding argument; the
conjecture is reported open in general and for every fixed $k$ as of
2026-07-22. Novelty is claimed only relative to this corpus; the
argument is short enough that it could exist implicitly elsewhere. A
specialist priority check (e.g. Morell or Skutella) is required before
any public claim.

**Remark 7.2 (no cost version).** Theorem 3.1 is a convex-combination
(hence cost-preserving) statement, but restoring the residuals on each
member does not preserve the barycenter: Theorem 3.1 pins aggregate arc
loads of $x'$, not commodity-wise path marginals. Theorem 6.1 is
therefore a load-only statement — consistent with the known refutation
of the cost conjectures (problem statement, §6).

**Remark 7.3 (tightness of the budget).** The proof spends the budget
exactly: $e_1+\rho_1=d_1$. Any chain with $\rho_2>0$ would exceed
$d_{\max}$ by $\rho_2$ — which is precisely why this argument yields
$k=2$ (and chain-tail demand classes) but not general $k$; see
`proofs/Msverify/EstablishedBounds/Proof.md`, Remark 3.

**Remark 7.4 (computational validation — evidence, not proof).**
`verification/test_k2_theorem.py` validates the reduction end-to-end
in exact rational arithmetic on hundreds of random instances; the MILP
adversary (`experiments/legacy/code/usflow.py`) certified `holds` on every $k=2$
instance tested, including variable-demand modes. Theorem 6.1 does not
depend on any of this.

---

## 8. Machine verification (Lean 4)

The reduction is machine-checked in
`proofs/Msverify/K2/K2.lean` (Lean 4 + Mathlib; compiles
with zero `sorry`; axiom footprint
`[propext, Classical.choice, Quot.sound]` only):

| Lean theorem | This document | Scope |
|---|---|---|
| `K2.chain_facts` | Lemma 4.2, $k=2$ case | fully verified |
| `K2.residual_riding_arc` | Lemma 5.2, per-arc body ($k=2$) | fully verified; $p_i\in[0,1]$ (= Lemma 2.1's conclusion) taken as hypothesis |
| `K2.k2_arc` | Theorem 6.1, per-arc | verified **with Theorem 3.1 as an explicit hypothesis** (never a silent axiom) |

Machine-checked scope = the reduction (this document's contribution);
Lemma 2.1, Construction 5.1's flow-level steps, and Theorem 3.1 itself
remain paper-level. See `archive/formalization/LEAN-CORRESPONDENCE.md`.
