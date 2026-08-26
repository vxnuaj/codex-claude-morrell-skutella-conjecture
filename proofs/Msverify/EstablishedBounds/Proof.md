# New partial results on Morell–Skutella Conjecture 1

**Status of these results: rigorous, with the published
Morell–Skutella Theorem 4 and the planar/series-parallel graph-class
theorems isolated as explicit inputs whose exact statements were
source-verified.**  The externally certified cost/convex-hull equivalence
is used only for comparison; the finite Conjecture 2 refutation below has
its own direct averaging proof.
They do not resolve Conjecture 1 in general; they resolve it exactly for $k=2$
commodities (more generally, whenever the $k-1$ smallest demands form a
divisibility chain) and give a nontrivial graph-independent purely additive
two-sided bound for arbitrary demands (improving the trivial total-demand
bound by the second-largest demand).

Throughout: $D=(V,A)$ is a finite DAG with source $s$, terminals
$t_1,\dots,t_k$, demands $d_1 \ge d_2 \ge \cdots \ge d_k > 0$ (relabeled in
non-increasing order), $d_{\max}=d_1$, and $x$ is a fractional flow with
commodity decomposition $x=\sum_{i=1}^k x^i$, where $x^i$ routes $d_i$ units
from $s$ to $t_i$. (The existence of a commodity decomposition is part of the
definition of a fractional flow; see the problem statement, §2.)

## The ingredient from the literature

**Theorem MS4** (Morell & Skutella, *Math. Programming* 192 (2022), Theorem 4;
statement verified verbatim from the paper's PDF — text extracted directly:
"*Theorem 4 If the demand values are integer multiples of each other, i.e.,
$d_k \mid d_{k-1} \mid \dots \mid d_1$, then any flow $x$ can be written as a
convex combination of unsplittable flows such that each such unsplittable
flow $y$ satisfies $x_a - d_{\max} \le y_a \le x_a + d_{\max}$ for all
$a \in A$.*"; divisibility of reals defined there by $a \mid b \iff b = ca,\ c \in \mathbb Z$).
Restated in the chain notation used below: for demands
$e_k \mid e_{k-1} \mid \cdots \mid e_1$, every fractional flow $x'$ is a convex
combination of unsplittable flows $y'$ with
$|y'_a - x'_a| \le e_{\max} = \max_i e_i$ on every arc (weak inequalities;
single-source DAG; every fractional flow).

In particular at least one unsplittable flow $y'$ with these bounds exists.

## The rounding construction

Define rounded demands $e_1,\dots,e_k$ by **downward rounding along the sorted
order, from the smallest demand up**:
$$e_k := d_k, \qquad e_i := \left\lfloor \frac{d_i}{e_{i+1}} \right\rfloor e_{i+1} \quad (i = k-1, \dots, 1).$$

Write $\rho_i := d_i - e_i \ge 0$ for the residuals ($\rho_k = 0$).

**Lemma 1.** *For all $i$: (a) $e_{i+1} \mid e_i$; (b) $e_{i+1} \le e_i \le d_i$;
(c) $\rho_i < e_{i+1} \le d_{i+1}$ for $i < k$. Consequently
$e_k \mid e_{k-1} \mid \cdots \mid e_1$ and $e_{\max} = e_1$.*

*Proof.* By reverse induction. (b): assuming $e_{i+1} \le d_{i+1} \le d_i$, the
floor multiplier is $\ge 1$, so $e_{i+1} \le e_i \le d_i$. (a) is immediate
from the definition, and (c) is the defining property of floor rounding:
$0 \le d_i - \lfloor d_i/e_{i+1}\rfloor e_{i+1} < e_{i+1}$, together with
$e_{i+1} \le d_{i+1}$ from (b). $\square$

Now set
$$x' := \sum_{i=1}^{k} \frac{e_i}{d_i}\, x^i .$$
Since each $\frac{e_i}{d_i} x^i$ is a fractional $s$–$t_i$ flow of value
$e_i$, the vector $x'$ is a fractional flow for the demands $(e_1,\dots,e_k)$,
which form a divisibility chain by Lemma 1. Apply Theorem MS4 to $x'$: there
is an unsplittable flow $y'$, given by paths $P_1,\dots,P_k$, with
$$|y'_a - x'_a| \;\le\; e_1 \qquad \text{for all } a. \tag{1}$$

**Route the original demands on the same paths**: let $y$ be the unsplittable
flow using path $P_i$ for demand $d_i$, i.e. $y_a = \sum_{i:\,a\in P_i} d_i$.

**Lemma 2 (general form).** *Let $e_1 \ge e_2 \ge \cdots \ge e_k > 0$ be
ANY values with $e_k \mid e_{k-1} \mid \cdots \mid e_1$ and $e_i \le d_i$
for all $i$, and let $\rho_i := d_i - e_i \ge 0$. Construct $x'$, $y'$, $y$
from this chain as above. Then for every arc $a$,*
$$|y_a - x_a| \;\le\; e_1 + \sum_{i=1}^{k} \rho_i .$$
*For the bottom-up floor chain in particular, $\rho_k = 0$, so the sum runs
to $k-1$.*

*Proof.* Write $x = x' + \sum_i \frac{\rho_i}{d_i} x^i$ and
$y = y' + \sum_i \rho_i \mathbf 1_{P_i}$ (both identities hold arc-wise by
definition, using $d_i = e_i + \rho_i$). Hence, for every arc $a$,
$$y_a - x_a = (y'_a - x'_a) + \sum_{i=1}^{k} \left( \rho_i \mathbf 1_{P_i}(a) - \frac{\rho_i}{d_i} x^i_a \right).$$
For each $i$, since $0 \le x^i_a \le d_i$ we have
$0 \le \frac{\rho_i}{d_i} x^i_a \le \rho_i$, and $\rho_i \mathbf 1_{P_i}(a) \in \{0, \rho_i\}$; therefore each summand lies in $[-\rho_i, \rho_i]$.
Combining with (1) gives the claim by the triangle inequality. $\square$

## Main results

**Theorem A (Conjecture 1 for $k = 2$).** *For two commodities, every
fractional flow $x$ admits an unsplittable flow $y$ with*
$$x_a - d_{\max} \le y_a \le x_a + d_{\max} \qquad \text{for all } a \in A .$$

*Proof.* With $k=2$: $e_2 = d_2$, $e_1 = \lfloor d_1/d_2\rfloor d_2$,
$\rho_1 = d_1 - e_1$. Lemma 2 gives
$|y_a - x_a| \le e_1 + \rho_1 = d_1 = d_{\max}$. $\square$

**Theorem B (chain on the smaller demands).** *If the $k-1$ smallest demands
form a divisibility chain, i.e. $d_k \mid d_{k-1} \mid \cdots \mid d_2$
(no condition on $d_1 = d_{\max}$), then Conjecture 1 holds for the instance.*

*Proof.* Choose $e_i = d_i$ for $i \ge 2$ (already a chain) and
$e_1 = \lfloor d_1/d_2 \rfloor d_2$. Then $\rho_i = 0$ for $i \ge 2$ and
Lemma 2 gives $|y_a - x_a| \le e_1 + \rho_1 = d_1 = d_{\max}$. $\square$

(Theorem A is the case $k=2$ of Theorem B. Theorem B strictly extends the
Morell–Skutella divisible-demands case, which requires the chain to include
$d_1$.)

**Lemma R (open-regime reduction, \(k=3\)).** *If a three-commodity
instance is a counterexample to Conjecture 1, then
\(d_3\nmid d_2\).*

*Proof.* If \(d_3\mid d_2\), the two smaller demands form the chain required
by Theorem B, which supplies a routing inside the \(d_{\max}\) box.  This
contradicts the definition of a counterexample. \(\square\)

**Theorem C (purely additive two-sided bound for arbitrary demands).** *For
every instance and every fractional flow $x$ there is an unsplittable flow $y$
with*
$$|y_a - x_a| \;\le\; d_{\max} + \sum_{i=3}^{k} d_{(i)} \qquad \text{for all } a \in A,$$
*where $d_{(i)}$ denotes the $i$-th largest demand. More precisely,*
$$|y_a - x_a| \;\le\; e_1 + \sum_{i=1}^{k-1} \rho_i \;=\; d_{\max} + \sum_{i=2}^{k-1} \big( d_i \bmod e_{i+1} \big) .$$

*Proof.* By Lemma 2 and $e_1 + \rho_1 = d_1$; then bound each remaining
residual via Lemma 1(c): $\rho_i < e_{i+1} \le d_{i+1}$ for $2 \le i \le k-1$.
$\square$

**Corollary D ($k = 3$).** *For three commodities,
$|y_a - x_a| \le d_{\max} + (d_2 \bmod d_3) < d_{\max} + d_{\min}$; i.e.
Conjecture 1 holds for $k=3$ up to additive error $d_{\min}$, with no
multiplicative loss.*

**Corollary D′ (sharpened $k = 3$ bound: error $\le d_{\min}/3$).**
*For three commodities and every $q \in \mathbb N_{\ge 1}$, setting
$e_3(q) := \min(d_3,\, d_2/q)$, there is an unsplittable flow with*
$$|y_a - x_a| \;\le\; d_{\max} + R(q), \qquad R(q) := d_2 + d_3 - (q+1)\,e_3(q),$$
*and $\min_q R(q) \le \frac{d_3}{\lfloor d_2/d_3\rfloor + 2} \le \frac{d_{\min}}{3}$.*

*Proof.* MS Theorem 4's divisibility is over the reals ($a \mid b$ iff
$b = ca$, $c \in \mathbb Z$), so the chain base need not be $d_3$ itself.
Take $e_3 = e_3(q) \le d_3$, $e_2 = q\,e_3 \le d_2$ (a valid chain
$e_3 \mid e_2$, and $e_2 \le d_2$ holds by the definition of $e_3(q)$),
$e_1 = \lfloor d_1/e_2 \rfloor e_2$ (well-defined since
$e_2 \le d_2 \le d_1$). The general form of Lemma 2 gives deviation
$\le e_1 + \rho_1 + \rho_2 + \rho_3 = d_1 + (d_2 - e_2) + (d_3 - e_3)
= d_{\max} + R(q)$.
For the minimum: let $r = d_2/d_3 \ge 1$ and $q_0 = \lfloor r \rfloor \ge 1$.
Then $R(q_0) = (r - q_0)\, d_3$ (there $e_3 = d_3$) and
$R(q_0 + 1) = d_3 - \frac{d_2}{q_0+1}$ (there $e_3 = d_2/(q_0+1) \le d_3$).
As functions of $r \in [q_0, q_0+1)$, the first increases from $0$ and the
second decreases to $0$; they are equal at $r = (q_0+1)^2/(q_0+2)$, where
both take the value $d_3/(q_0+2)$, so
$\min(R(q_0), R(q_0+1)) \le d_3/(q_0+2) \le d_3/3$. $\square$

*(Example: demands $(6,5,3)$: $q=2$ gives $e_3 = 5/2$, $e_2 = 5$,
$e_1 = 5$, deviation $\le 6 + 0 + 1/2 = 6.5$, versus $8$ from Corollary D.)*

## Theorem E: a graph-free characterization (splice closure)

This removes all graph theory from Conjecture 1, isolating the single
combinatorial axiom that carries it.

**Definition.** An *ordered path system* consists of a finite ground set
$E$ with a linear order $<$; commodities $1,\dots,k$ with demands
$d_i > 0$; and for each $i$ a nonempty finite set $S_i$ of nonempty,
strictly $<$-increasing sequences of elements of $E$. (Empty paths are
excluded WLOG: on the DAG side a commodity with $t_i = s$ is trivially
routed and contributes no load, so it may be dropped.) The system is
**splice-closed** if for all $i, j$, all $P \in S_i$, $Q \in S_j$, and
every common element $e \in P \cap Q$:
$$P[\le e] \circ Q[>e] \;\in\; S_j,$$
where $P[\le e]$ is the prefix of $P$ through $e$ and $Q[>e]$ the suffix of
$Q$ strictly after $e$. (The composite is automatically increasing and
repetition-free, by the order.) A *routing* picks one $P_i \in S_i$ per
commodity, with loads $y_e = \sum_{i: e \in P_i} d_i$; a *mixture* is a
convex combination per commodity, with loads $x_e$.

**Abstract Conjecture (AC).** *For every splice-closed ordered path system
and every mixture $x$ there is a routing with $|y_e - x_e| \le d_{\max}$
for every $e \in E$.*

**Theorem E.** *AC and Conjecture 1 are equivalent, constructively in both
directions (counterexamples translate to counterexamples).*

*Proof.* **(AC ⟹ C1.)** Given a DAG instance, fix a topological order
$\pi$ of nodes and order arcs by $\pi(\mathrm{tail})$ (ties arbitrary). A
directed path visits distinct nodes and uses one out-arc per visited node,
so its arc sequence is strictly increasing. Let $S_i$ be the arc sequences
of $s$–$t_i$ paths; splicing two paths at a common arc concatenates a
prefix ending at the arc's head with a suffix leaving it — again a path,
of the suffix's commodity, so the system is splice-closed. Mixtures over
$S_i$ are exactly fractional flows (commodity path decompositions). AC's
bound on every element = C1's bound on every arc. 

**(C1 ⟹ AC.)** Given a splice-closed system, build a DAG $D$: nodes
$s$, $t_1,\dots,t_k$, and $e^-, e^+$ for each $e \in E$; arcs
$\alpha_e = (e^-, e^+)$ for each $e$; $(s, e^-)$ whenever $e$ starts some
path; $(e^+, f^-)$ whenever $f$ immediately follows $e$ in some path;
$(e^+, t_j)$ whenever $e$ ends some path of $S_j$. All arcs increase in
the order, so $D$ is a DAG with single source $s$. Map
$P = (e_1,\dots,e_m) \in S_j$ to the path
$\gamma(P) = s\, e_1^- e_1^+ \cdots e_m^+\, t_j$; every arc of $\gamma(P)$
exists by construction.

*Key claim: every $s$–$t_j$ path of $D$ is $\gamma(Q)$ for some
$Q \in S_j$.* Such a path has the form
$s\, e_1^- e_1^+ e_2^- \cdots e_m^+\, t_j$, and each of its transitions is
witnessed: some path $W_0$ (of some commodity) starts with $e_1$; some
$W_r$ contains $(e_r, e_{r+1})$ consecutively; some $W_m \in S_j$ ends
with $e_m$. Assemble by reverse induction: set $Q_m := W_m \in S_j$
(ends with $e_m$). Given $Q_r \in S_j$ ending with the consecutive block
$(e_r, \dots, e_m)$, splice $W_{r-1}$ into it at $e_r$:
$W_{r-1}[\le e_r] \circ Q_r[>e_r] \in S_j$ ends with
$(e_{r-1}, e_r, \dots, e_m)$ (the elements of $W_{r-1}[\le e_r]$ between
$e_{r-1}$ and $e_r$ are none, by consecutiveness). After reaching $Q_1$,
one final splice with $W_0$ at $e_1$ removes everything before $e_1$:
$W_0[\le e_1] \circ Q_1[>e_1] = (e_1, \dots, e_m) \in S_j$. ∎(claim)

Given a mixture $x$ for the system, push each path's weight through
$\gamma$: a fractional flow on $D$ whose load on $\alpha_e$ is exactly
$x_e$. Apply C1 on $D$: a routing of $D$ within $\pm d_{\max}$ on *all*
arcs of $D$ — in particular on each $\alpha_e$. By the key claim this
routing is $(\gamma(Q_j))_j$ with $Q_j \in S_j$, and $(Q_j)_j$ satisfies
AC's bounds. Conversely an AC-counterexample forces every routing of $D$
to violate on some $\alpha_e$, i.e. is a C1-counterexample on $D$.
$\square$

**Positioning.** The axioms resemble the *switching* property of
Hoffman-style abstract flow networks (paths over an ordered ground set,
closed under crossing rearrangement); we have not carried out a detailed
comparison, and Theorem E should not be read as the first path-system
abstraction in this area. What Theorem E contributes is the
commodity-labelled exact-splice formulation together with a constructive
*equivalence* to the DAG conjecture (including the converse construction
that introduces no illegitimate terminal paths). Whether Conjecture 1 —
or its known special cases — extends to abstract-network settings is an
open question this reformulation makes precise.

**Interpretation.** Conjecture 1 is exactly the statement that *order +
splice closure* tame routing discrepancy to $d_{\max}$. Any proof may use
only these two axioms; any counterexample hunt may work directly with
abstract splice-closed systems. Splice closure is the formal content of
the "crossover" mechanism that defeats all known counterexample attempts:
interleaving element-sharing (which raises discrepancy in unrestricted set
systems) automatically enriches the path sets (which lowers it).

## Theorem F: superseded original and corrected theorem

The version formerly printed here was false as written. A fresh audit
found four distinct defects:

1. the unconditional inequality
   $w+\ell\le\rho_2-\rho_1$ is false;
2. the displayed level-1 width lower bound based on that inequality is
   therefore false;
3. a forced safe direction need not point to the metrically nearest
   grid point;
4. joint offsets can be one full $e_2$ apart, and a fixed $P_3$ peel can
   remove an abstract adjacent option at the nonnegativity boundary.

The complete corrected statement, all eight path-membership cases,
the exact counterexamples, and the conditional constrained-rounding
corollary are in
[`TheoremF.md`](TheoremF.md). The corrected proof uses
$w+\ell\le\rho_2<e_3$ and is formally verified in
[`TheoremF.lean`](TheoremF.lean).

**Current status.** The corrected per-arc necessity theorem and the
conditional implication “global coupled feasibility implies a good
leaf” are proved and Lean-verified. Universal coupled feasibility is an
open premise. No proof of the $k=3$ conjecture follows.

## Appendix: structural facts about heavily loaded arcs

These are independent of the rounding construction; they constrain any
counterexample and may be useful for a future full proof. Fix a fractional
flow $x$ and a path decomposition of it (paths from $s$ to terminals with
positive weights summing, per commodity, to the demands). Call arcs $a, b$
*incomparable* if no directed path of $D$ contains both.

**Proposition E.** *Any set $S$ of pairwise incomparable arcs with
$x_a > c$ for all $a \in S$ has $|S| < \frac{1}{c}\sum_i d_i$. In
particular, the arcs with $x_a > d_{\max}$ contain no antichain of size
$\ge \lceil \sum_i d_i / d_{\max} \rceil$, hence for $k = 2$ (where
$\sum_i d_i \le 2 d_{\max}$) they are totally ordered.*

*Proof.* Each decomposition path contains at most one arc of $S$ (two arcs on
a common path are comparable), so $\sum_{a \in S} x_a \le \sum_i d_i$, while
the left side exceeds $c\,|S|$. $\square$

**Proposition F.** *If $x_a + x_b > \sum_i d_i$ for two arcs $a, b$, then
some single decomposition path traverses both; consequently the set
$\{a : x_a > \tfrac12 \sum_i d_i\}$ is totally ordered and consecutive
members are joined by flow-carrying paths (all within the support of $x$).*

*Proof.* The total weight of decomposition paths through $a$ is $x_a$, and
through $b$ is $x_b$; if no path used both, the two path sets would be
disjoint and their combined weight $x_a + x_b$ would exceed the total weight
$\sum_i d_i$ — impossible. $\square$

For $k = 2$ these propositions say the "dangerous" arcs (those that *must*
be covered by some chosen path, since $y_a = 0$ would violate the lower
bound) always form a single chain threaded by flow paths — the geometric
germ of Theorem A, though the proof above took the algebraic route instead.

## Finite cost separation (B14--B16)

Consider the seven vertices
\[
 \{s,u,v,w,t_1,t_2,t_3\}
\]
and the nine arcs
\[
 st_1,st_2,su,uv,ut_3,vt_1,vw,wt_2,wt_3.
\]
The demands are \((15,10,15)\).  The only nonzero costs are
\(c(st_1)=2\), \(c(st_2)=3\), and \(c(ut_3)=2\).  The fractional aggregate
loads, in the displayed arc order, are
\[
 (10,6,24,14,10,5,9,4,5),
\]
so its cost is \(2(10)+3(6)+2(10)=58\).

There are exactly two source--terminal paths for each commodity:
\[
\begin{array}{c|c|c}
 &\text{paid path}&\text{free path}\\ \hline
t_1&st_1&su,uv,vt_1\\
t_2&st_2&su,uv,vw,wt_2\\
t_3&su,ut_3&su,uv,vw,wt_3 .
\end{array}
\]
The displayed vector is a feasible fractional multiflow, not merely an
arc vector: split commodities \(1,2,3\) between their paid and free paths
in amounts
\[
 (10,5),\qquad (6,4),\qquad (10,5),
\]
respectively.  Each pair is nonnegative and sums to its demand.  Summing
the six weighted path-incidence vectors gives, arc by arc,
\[
\begin{array}{c|ccccccccc}
a&st_1&st_2&su&uv&ut_3&vt_1&vw&wt_2&wt_3\\ \hline
x_a&10&6&5+4+10+5&5+4+5&10&5&4+5&4&5,
\end{array}
\]
which is exactly the displayed aggregate load.  Thus flow conservation,
the commodity values, and the aggregate identity all hold.

Each paid choice costs \(30\), and every free choice costs \(0\).
The path list is exhaustive because the outgoing arcs are respectively
\(\{st_1,st_2,su\}\), \(\{uv,ut_3\}\), \(\{vt_1,vw\}\), and
\(\{wt_2,wt_3\}\), while all terminals are sinks.

**B14 (Goemans' cost conjecture is false).**  A routing of cost below \(60\)
uses at most one paid path.  The four possibilities have an upper-bound
violation of exactly \(16\):

- no paid path: \(y(su)=40>24+15\);
- only commodity 1 paid: \(y(vw)=25>9+15\);
- only commodity 2 paid: \(y(uv)=30>14+15\);
- only commodity 3 paid: \(y(su)=40>24+15\).

Thus every routing satisfying \(y\le x+15\) costs at least \(60>58\).
The bound \(60\) is attained when commodities 1 and 2 use their paid
paths and commodity 3 uses its free path.  This refutes the arbitrary-cost
upper-good routing assertion.

**B15 (Morell--Skutella Conjecture 2 is false).**  Every two-sided-good
routing is upper-good, so B14 says every such routing has cost at least
\(60\).  If
\[
 x=\sum_{y\in Y}\lambda_y y,\qquad
 \lambda_y\ge0,\qquad \sum_{y\in Y}\lambda_y=1,
\]
were a convex representation by two-sided-good unsplittable loads, cost
linearity would give
\[
 58=c^\mathsf Tx
   =\sum_{y\in Y}\lambda_y c^\mathsf Ty
   \ge\sum_{y\in Y}60\lambda_y=60,
\]
a contradiction.  Hence \(x\) is not in that convex hull, which directly
refutes Conjecture 2.  The published finite convex-separation equivalence
B15a independently identifies this convex-hull statement with the
arbitrary-cost formulation; the project does not need B15a as a premise
for the displayed averaging contradiction.

**B16 (Conjecture 1 holds on this instance).**  With commodities 1 and 2
paid and commodity 3 free, the integral loads are
\[
 (15,10,15,15,0,0,15,0,15).
\]
Their absolute deviations from \(x\) are
\[
 (5,4,9,1,10,5,6,4,10),
\]
all at most \(10<15\).  Hence this cost counterexample is not a
Conjecture 1 counterexample.  Exhaustive enumeration gives four
two-sided-good routings among the eight.

The fractional commodity decomposition, all graph arcs, path-exhaustion
arguments, eight-routing checks, costs, loads, the convex-hull
contradiction, and the implications above are independently formalized in
[`CostCounterexample.lean`](CostCounterexample.lean).

## Necessary counterexample location (B17)

Let a *counterexample* mean an instance with no routing inside the
two-sided \(d_{\max}\) box.  The one-commodity case is immediate, and
Theorem A excludes two commodities.  Theorem B shows that a counterexample
must fail the chain-tail condition.  The externally certified planar and
series-parallel results show that it must be nonplanar and outside the
series-parallel class.

For \(k=3\), Corollary D′ supplies a routing of error at most
\(d_{\max}+d_{\min}/3\).  A counterexample has no routing of error at most
\(d_{\max}\).  Consequently its minimum possible excess over
\(d_{\max}\) lies in
\[
 (0,d_{\min}/3].
\]
This is an upper restriction on the excess; it does **not** say that a
counterexample “evades” the \(d_{\min}/3\) routing.  That earlier wording
reversed the implication and is withdrawn.  The exact logical composition,
with the planar and series-parallel theorems supplied as explicit premises,
is verified in [`Location.lean`](Location.lean).

## Remarks

1. **Novelty.** We verified (by direct search of the five reference papers)
   that no statement resolving the $k=2$ case, no $d_{\max}+d_{\min}$-type
   additive bound, and no additive-residual rounding argument appears in
   Dinitz–Garg–Goemans 1999, Morell–Skutella 2022, Traub–Vargas Koch–Zenklusen
   2024, Almoghrabi–Skutella–Warode 2025/26, or Swamy–Traub–Vargas
   Koch–Zenklusen 2026. A live literature check (July 2026) additionally
   found Liu–Reis, *Weighted Chairman Assignment and Flow-Time Scheduling*
   (arXiv:2511.18546, Nov 2025), which confirms the conjecture — with the
   stronger bound $(1-\tfrac{1}{2m-2})d_{\max}$ — on the graph family
   encoding weighted chairman assignment instances. That is a *graph-class*
   special case, orthogonal to the demand-restricted cases here; no $k=2$,
   chain-tail, or purely additive general-demand result appears there
   either, and the conjecture remains open in general per all sources
   found. A second sweep (2026-07-23, external search agent, key items
   re-verified against primary sources; see `docs/LITERATURE.md`) added two
   adjacent but non-overlapping items. Direct inspection of
   Debgupta–Morell–Skutella, *Unsplittable Transshipments*
   (arXiv:2602.07230, ICALP 2026), verifies separate routings with strict
   one-sided bounds $y^+<x+d_{\max}$ and $y^->x-d_{\max}$; it does not give
   one routing satisfying both sides. Alemán Espinosa–Schlomberg
   (arXiv:2606.04456, ICALP 2026) proves an outerplanar undirected
   multicommodity capacity-violation bound of $2d_{\max}$, superseding the
   earlier $\tfrac{18}{5}d_{\max}$ theorem of Alemán-Espinosa–Kumar
   (arXiv:2505.13635). These transshipment and undirected congestion results
   do not contain two-sided fixed-$k$ statements for the present model. A
   third sweep the same day (second agent; see `docs/LITERATURE.md` for full
   reconciliation) added the
   journal version of the planar paper (Traub–Vargas Koch–Zenklusen,
   *Math. Programming*, published 2026-07-22, extending to bounded genus) and
   Morell's 2025 PhD thesis (verified: consolidates only the classical
   full-divisibility two-sided case) — both confirming the conjecture open,
   in general and for every fixed $k$, as of 2026-07-22. Novelty claims are
   relative to this corpus: the correct reading is
   "to our knowledge, these results do not appear in the directly relevant
   literature reviewed." The $k=2$ argument is short enough that it could
   exist implicitly elsewhere under different terminology; before any
   public claim, the theorem note should be checked with a specialist
   (e.g., Morell or Skutella) for priority. Traub–Vargas Koch–Zenklusen explicitly write that no
   nontrivial case beyond divisible demands / two-layer graphs was known
   before the planar result; commodity-count-restricted cases are not
   mentioned anywhere. The closest relative is Morell–Skutella's factor-2
   theorem, which rounds *all* demands to a geometric chain at once and pays a
   multiplicative factor 2 in redistributing the flow; the observation here is
   that rounding *bottom-up along the sorted order* and riding each residual
   additively on the chosen path costs only $\sum_{i \ge 2} \rho_i$, which
   telescopes away entirely when only the largest demand is rounded.

2. **Comparison with existing bounds.** Theorem C is purely additive:
   $y \in [x - (d_{\max}+R),\, x + (d_{\max}+R)]$ with
   $R=\sum_{i\ge 3} d_{(i)}$, versus Morell–Skutella's
   $y \in [x/2 - d_{\max},\, 2x + d_{\max}]$. Neither dominates arc-wise
   (on arcs with $x_a < R$ the multiplicative bound can be tighter), but for
   $k \le 3$, or whenever all demands except the two largest are small,
   Theorem C is strictly stronger on every arc carrying substantial flow.
   Note the trivial demand-only bound $|y_a - x_a| \le \sum_i d_i$ always
   holds (both quantities lie in $[0, \sum_i d_i]$); since
   $d_{\max} + \sum_{i\ge3} d_{(i)} = \sum_i d_i - d_{(2)}$, Theorem C is a
   *nontrivial graph-independent additive bound improving the trivial
   total-demand bound by exactly the second-largest demand* — to our
   knowledge the first nontrivial purely additive improvement for arbitrary
   demands in the directly relevant literature reviewed, but not the first
   demand-only bound per se.

3. **Why this does not extend to a full proof.** The construction forces each
   residual $\rho_i$ to ride the path $P_i$ chosen for the rounded instance;
   for $i \ge 2$ these residuals can stack on a single arc on top of a
   worst-case divisible-instance deviation $e_1$. Closing Conjecture 1 this
   way would need a rounding scheme in which *only the largest demand carries
   a residual* — impossible as soon as three demands pairwise fail
   divisibility. The obstruction is genuine: the deviation budget $d_{\max}$
   is exactly consumed by $e_1 + \rho_1$, leaving zero slack for the middle
   residuals.

4. **Cost versions do not follow.** Theorem MS4 is a convex-combination
   (hence cost-preserving) statement. Restoring the residual demands on
   each member still yields a convex combination of unsplittable flows,
   but its *barycenter* need not equal the original $x$: MS4 pins the
   aggregate arc loads of the rounded flow $x'$, not the commodity-wise
   path marginals, which need not match $x^i/d_i$. Hence expected cost
   need not equal $c(x)$, and Theorems A–C are load-only statements. This is consistent with the refutation of the cost conjectures
   (problem statement, §6): on the Appendix instance, $k=3$ with demands
   $(15,10,15)$, i.e. sorted $(15,15,10)$; the smallest two demands are
   $(15,10)$, not a chain, so Theorem B does not apply to it — no
   contradiction with the cost separation there. Note $d_2 \bmod d_3 = 5$, so
   Corollary D guarantees deviation $\le 20$ on that instance; the actual
   optimum there is $6$.

5. **Computational validation.** `verification/test_k2_theorem.py` validates the
   reduction end-to-end in exact rational arithmetic on hundreds of random
   instances: every routing satisfying the divisible bounds w.r.t.
   $(x', e)$ also satisfies the Conjecture-1 bounds w.r.t. $(x, d)$, and such
   routings always existed. Independently, the MILP adversary
   (`experiments/legacy/code/usflow.py`) certified `holds` on every $k=2$ instance tested,
   including with demands ranging over all ratios (variable-demand mode).
