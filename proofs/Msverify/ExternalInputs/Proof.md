# External inputs and published boundary theorems

## 0. Purpose, conventions, and audit rule

This note fixes the exact Stage 0 boundary used by the repository. It
contains:

1. self-contained proofs of the two classical finite-network results used
   directly by the K3 manuscript (E01 and E02); and
2. exact source extractions and scope audits for the published results
   E03--E12.

For a finite directed multigraph with arc set \(A\), vertex set \(V\), and
tail/head maps, write

\[
\delta^+(S)=\{a:\operatorname{tail}(a)\in S,
                    \operatorname{head}(a)\notin S\},
\qquad
\delta^-(S)=\{a:\operatorname{tail}(a)\notin S,
                    \operatorname{head}(a)\in S\}.
\]

The divergence convention is

\[
\operatorname{div} f(v)=f(\delta^+(\{v\}))
                         -f(\delta^-(\{v\})).
\]

Thus, for every \(S\subseteq V\),

\[
\sum_{v\in S}\operatorname{div}f(v)
  =f(\delta^+(S))-f(\delta^-(S)).                 \tag{0.1}
\]

Parallel arcs are allowed. Empty paths are irrelevant below because every
cited SSUF terminal is distinct from its source. A
published theorem is accepted as an external boundary result only in the
scope stated by its source; source inspection is not a project proof of the
published theorem.

## E01. Integral max-flow/min-cut

### Exact statement used

Let \(s,t\in V\) be distinct, let \(c:A\to\mathbb Z_{\ge0}\), and let
\(r\in\mathbb Z_{\ge0}\). There is an integer arc function
\(f:A\to\mathbb Z_{\ge0}\) such that

\[
f\le c,\qquad
\operatorname{div}f=r\mathbf1_s-r\mathbf1_t       \tag{E01.1}
\]

if and only if

\[
c(\delta^+(S))\ge r
\quad\text{for every }S\subseteq V
\text{ with }s\in S,\ t\notin S.                 \tag{E01.2}
\]

Equivalently, the maximum value of an \(s\)-\(t\) flow equals the minimum
capacity of an \(s\)-\(t\) cut, and an integer maximum flow exists when
capacities are integral.

This is the exact decision form needed in Theorem TP: the auxiliary
capacities are integral and the requested value is \(2\).

### Self-contained proof

Necessity follows from (0.1). If \(S\) separates \(s\) from \(t\), then

\[
r=f(\delta^+(S))-f(\delta^-(S))
 \le f(\delta^+(S))\le c(\delta^+(S)).
\]

For sufficiency and the max/min equality, run the integral augmenting-path
algorithm from the zero flow. The residual digraph has, for every original
arc \(a=(u,v)\),

- a forward residual copy \(u\to v\) when \(f_a<c_a\); and
- a backward residual copy \(v\to u\) when \(f_a>0\).

Whenever there is a residual \(s\)-\(t\) path, augment one unit along it:
increase \(f_a\) on forward copies and decrease \(f_a\) on backward copies.
The result is again integral, remains between \(0\) and \(c\), preserves
flow conservation away from \(s,t\), and increases the value by exactly
one. The process terminates because every augmentation increases the
integer value and every flow value is at most
\(\sum_{a\in\delta^+(\{s\})}c_a\).

Suppose it terminates at \(f\), and let \(S\) be the vertices reachable
from \(s\) in the residual digraph. Then \(s\in S\) and \(t\notin S\).
Every original arc in \(\delta^+(S)\) is saturated—otherwise its forward
residual copy leaves \(S\). Every original arc in \(\delta^-(S)\) carries
zero flow—otherwise its backward residual copy leaves \(S\). Hence (0.1)
gives

\[
\operatorname{value}(f)
 =f(\delta^+(S))-f(\delta^-(S))
 =c(\delta^+(S)).
\]

Every flow is bounded by every separating cut by the necessity argument,
so this flow and cut are simultaneously maximum and minimum. If every
separating cut has capacity at least \(r\), the algorithm cannot terminate
at a value below \(r\). Its unit augmentations therefore produce a flow of
value exactly \(r\) after the \(r\)-th augmentation. This proves
(E01.1)--(E01.2). \(\square\)

### Source and adversarial scope check

Classical source: Ford and Fulkerson, *Flows in Networks* (1962). A modern
matching formulation is Schrijver, *Combinatorial Optimization* (2003),
Chapter 10.

The proof above was checked against the cases \(S=\varnothing,V\), arcs
entering \(s\), arcs leaving \(t\), antiparallel arcs, and parallel arcs.
No acyclicity is needed. Integrality does require integral capacities; the
real-capacity max/min equality alone would not supply the integer flow used
by TP.

### Exact Lean correspondence and formal audit

The theorem
`ExternalInputs.integralSTFlow_iff_cut` formalizes the displayed
equivalence, with finite types \(V,A\), endpoint maps
`tail head : A → V`, hypotheses \(s\ne t\), \(0\le r\), and
\(0\le c_a\), and integer-valued arc functions. No acyclicity, simplicity,
or prohibition on parallel or antiparallel arcs occurs in its statement.

The Lean proof expands every step of the augmenting-path argument:

1. `FeasibleBelow` is a finite set because each arc value lies in the
   finite integer interval \([0,c_a]\). The zero flow belongs to it, so a
   member maximizing source divergence exists.
2. Residual reachability is the reflexive-transitive closure of the exact
   forward/backward residual relation. `FiniteRelation.lean` proves cycle
   erasure for an arbitrary relation chain: the resulting list has no
   repeated vertex and retains both endpoints and every retained
   consecutive relation.
3. `augment_simple_residual_chain` inducts on that simple list. It records
   the support changed by the suffix. Since the first vertex does not occur
   in the suffix, the first residual arc was not changed by the suffix;
   its original residual inequality therefore supplies the required
   capacity bound. The divergence calculation is performed at every
   vertex, including either orientation of every backward copy.
4. If \(t\) is not reachable, every original arc leaving the reachable set
   is saturated and every original arc entering it carries zero. The
   crossing identity then identifies the current flow value with that
   cut's capacity.
5. If the maximum value below \(r\) were smaller than \(r\), residual
   reachability of \(t\) would contradict maximality, while
   non-reachability would contradict the assumed cut lower bound. Hence
   the selected value is exactly \(r\).

The converse theorem `stCutCondition_of_flow` uses the crossing identity
and the four terminal-membership contributions explicitly. An axiom-footprint
audit of the final equivalence reports only Mathlib's standard
`propext`, `Classical.choice`, and `Quot.sound`; there is no project axiom
or admitted proposition.

## E02. Gale--Hoffman integral bounded transshipment

### Exact finite-upper statement

Let \(\ell,u:A\to\mathbb Z\) satisfy \(0\le\ell\le u\), and let
\(b:V\to\mathbb Z\) satisfy \(b(V)=0\). There is
\(n:A\to\mathbb Z\) with

\[
\ell\le n\le u,\qquad \operatorname{div}n=b       \tag{E02.1}
\]

if and only if, for every \(S\subseteq V\),

\[
b(S)\le u(\delta^+(S))-\ell(\delta^-(S)).         \tag{E02.2}
\]

The same statement holds when some upper bounds are \(+\infty\), with the
right side interpreted as \(+\infty\) whenever an infinite-upper arc leaves
\(S\).

### Necessity

If (E02.1) holds, (0.1) and the bounds give

\[
b(S)=n(\delta^+(S))-n(\delta^-(S))
\le u(\delta^+(S))-\ell(\delta^-(S)).
\]

### Hoffman circulation lemma

Let \(d,c:A\to\mathbb Z\) with \(d\le c\). There is an integer circulation
\(f\), meaning \(\operatorname{div}f=0\), with \(d\le f\le c\) if and only if

\[
d(\delta^-(S))\le c(\delta^+(S))
\quad\text{for every }S\subseteq V.               \tag{E02.3}
\]

Only sufficiency needs proof. The integer box
\(\{f:d\le f\le c\}\) is finite and nonempty, so choose \(f\) minimizing

\[
\sum_{v\in V}|e_f(v)|,\qquad
e_f(v):=f(\delta^-(\{v\}))-f(\delta^+(\{v\})).
\]

Assume some \(e_f(v)\ne0\). Since \(\sum_v e_f(v)=0\), both
\(P:=\{v:e_f(v)>0\}\) and \(N:=\{v:e_f(v)<0\}\) are nonempty. Form the
residual digraph with a forward copy of \(a\) when \(f_a<c_a\) and a
backward copy when \(f_a>d_a\). If a residual path from \(P\) to \(N\)
exists, choose it simple and augment one unit along it. At its first vertex
\(e_f\) decreases by one, at its last vertex \(e_f\) increases by one, and
all intermediate excesses are unchanged. The objective decreases by two,
contradicting minimality. Therefore no such path exists.

Let \(S\) be all vertices reachable from \(P\) in the residual digraph.
Then \(P\subseteq S\) and \(S\cap N=\varnothing\), so \(e_f(S)>0\).
No forward residual arc leaves \(S\), hence \(f_a=c_a\) on
\(\delta^+(S)\). No backward residual arc leaves \(S\), hence \(f_a=d_a\)
on \(\delta^-(S)\). Therefore

\[
0<e_f(S)
 =f(\delta^-(S))-f(\delta^+(S))
 =d(\delta^-(S))-c(\delta^+(S)),
\]

contradicting (E02.3). Thus \(e_f=0\), and \(f\) is the required integer
circulation. \(\square\)

### Reduction from bounded transshipment to circulation

Adjoin one vertex \(r\). For each \(v\in V\):

- if \(b(v)>0\), add a fixed-flow arc \(r\to v\) with lower and upper
  bound \(b(v)\);
- if \(b(v)<0\), add a fixed-flow arc \(v\to r\) with lower and upper
  bound \(-b(v)\);
- if \(b(v)=0\), add nothing.

An original arc function extends to a circulation in this augmented graph
exactly when its divergence is \(b\). It remains to compare cut conditions.

If \(r\notin W\), put \(S=W\subseteq V\). The augmented Hoffman inequality
is

\[
\ell(\delta^-(S))+\sum_{v\in S,\ b(v)>0}b(v)
\le
u(\delta^+(S))+\sum_{v\in S,\ b(v)<0}(-b(v)),
\]

which is exactly (E02.2). If \(r\in W\), put
\(S=V\setminus W\). Original arcs entering \(W\) are
\(\delta^+(S)\), and original arcs leaving \(W\) are \(\delta^-(S)\).
The fixed arcs entering \(W\) are \(v\to r\) for
\(v\in S,\ b(v)<0\), while the fixed arcs leaving \(W\) are
\(r\to v\) for \(v\in S,\ b(v)>0\). The augmented Hoffman inequality is

\[
\ell(\delta^+(S))+\sum_{v\in S,\ b(v)<0}(-b(v))
\le
u(\delta^-(S))+\sum_{v\in S,\ b(v)>0}b(v).
\]

After rearrangement this says

\[
-b(S)\le u(\delta^-(S))-\ell(\delta^+(S)).
\]

Because \(b(V)=0\), the left side is \(b(V\setminus S)\); the two cuts on
the right are respectively \(\delta^+(V\setminus S)\) and
\(\delta^-(V\setminus S)\). This is exactly (E02.2) for
\(V\setminus S\). Thus every augmented cut satisfies (E02.3), and the
circulation lemma supplies an integral circulation. Deleting the fixed
arcs gives (E02.1).

### Infinite upper bounds

Let \(I=\{a:u_a=+\infty\}\). There are finitely many vertex subsets. Choose
an integer \(M\) at least every \(\ell_a\) for \(a\in I\), at least zero,
and, for every \(S\) with \(I\cap\delta^+(S)\ne\varnothing\), at least

\[
b(S)+\ell(\delta^-(S))
 -\sum_{a\in\delta^+(S)\setminus I}u_a.
\]

Replace every infinite upper bound by \(M\). A cut with no infinite arc
leaving it retains its original finite inequality. A cut with at least one
such arc receives at least one \(M\) term, and the displayed choice makes
its finite inequality true. The finite theorem gives a feasible integral
transshipment, which also satisfies the original infinite bounds.
\(\square\)

For the standing hypotheses \(0\le\ell\le u\), one explicit choice used by
the Lean proof is

\[
M=\sum_{v\in V}|b(v)|+\sum_{a\in A}\ell_a.        \tag{E02.4}
\]

Indeed, if an infinite-upper arc leaves \(S\), the replaced outgoing
capacity is at least \(M\): that arc contributes \(M\), and every other
finite replacement is nonnegative. Moreover

\[
b(S)\le\sum_{v\in S}|b(v)|
     \le\sum_{v\in V}|b(v)|,
\qquad
\ell(\delta^-(S))\le\sum_{a\in A}\ell_a.
\]

Consequently
\[
u_M(\delta^+(S))-\ell(\delta^-(S))
\ge M-\sum_{a\in A}\ell_a
=\sum_{v\in V}|b(v)|
\ge b(S),
\]
which verifies every cut made finite by (E02.4).

### Source and adversarial scope check

The precise source is Schrijver, *Combinatorial Optimization: Polyhedra and
Efficiency* (2003), Theorem 11.2 (Hoffman's circulation theorem) and
Corollary 11.2f (bounded \(b\)-transshipments). Schrijver uses
inflow-minus-outflow; taking complements converts that convention to
(E02.2) under this repository's outflow-minus-inflow convention.

The sign conversion, both placements of the new vertex \(r\), the
\(S=\varnothing,V\) cuts, integral data, and \(+\infty\) extension were
checked explicitly. The earlier repository citation to a
“Corollary 12.2a-type derivation” was imprecise and is superseded by the
exact citation above.

### Exact Lean correspondence and formal audit

`ExternalInputs.boundedTransshipment_iff_cutCondition` proves the exact
finite-upper equivalence. Its sufficiency proof is expanded in
`Shared/IntegralTransshipment.lean`:

1. subtracting the lower-bound function replaces \(b\) by
   \(b-\operatorname{div}\ell\) and capacities by \(u-\ell\);
2. the auxiliary graph has two fresh vertices, one source arc and one sink
   arc for every original vertex, and all original residual-capacity arcs;
3. for an arbitrary auxiliary cut \(W\), Lean defines
   \(S=\{v:v\in W\}\) and proves the complete capacity identity containing
   original crossings, positive shifted balance outside \(S\), and negative
   shifted balance inside \(S\);
4. E01 supplies a flow of the total positive shifted balance; divergence
   at both fresh vertices and equality-from-sums prove that every auxiliary
   source and sink arc is saturated individually;
5. conservation at each original vertex then gives the shifted divergence,
   and adding \(\ell\) produces the requested bounded transshipment.

For infinite uppers, `ExtendedUpper` is `Option ℤ`, with `none` representing
\(+\infty\). `ExtendedHoffmanCutCondition` makes a cut automatic precisely
when an infinite-upper arc leaves it.
`extendedBoundedTransshipment_iff_cut` proves both directions and implements
the explicit replacement (E02.4). Thus the formal statement covers the
finite theorem and the stated \(+\infty\) extension, not merely a finite
surrogate.

An axiom-footprint audit of the finite and extended equivalences reports
only `propext`, `Classical.choice`, and `Quot.sound`.

## E03. Morell--Skutella Theorem 4

### Exact statement

In a finite single-source DAG, order positive real demands so that

\[
d_k\mid d_{k-1}\mid\cdots\mid d_1,
\qquad
a\mid b\ \Longleftrightarrow\
b=za\text{ for some }z\in\mathbb Z.
\]

For every fractional flow \(x\), its aggregate arc-load vector is a convex
combination of aggregate loads \(y\) of unsplittable routings such that

\[
x_a-d_{\max}\le y_a\le x_a+d_{\max}
\quad\text{for every arc }a
\]

for every routing carrying positive coefficient in the combination.
Here \(d_{\max}=d_1\), and the inequalities are weak.

### Source, role, and scope check

Source: Sarah Morell and Martin Skutella, “Single source unsplittable flows
with arc-wise lower and upper bounds,” *Mathematical Programming* 192
(2022), 477--496, Theorem 4; local PDF
[`../../../references/morell-skutella-2022-arcwise-bounds.pdf`](../../../references/morell-skutella-2022-arcwise-bounds.pdf),
statement on PDF page 4 (printed page 480), proof in Section 4.

The audit checked: real rather than integer demands; integer-multiple
divisibility; the chain includes the largest demand; convex combination
rather than mere existence; aggregate arc loads rather than commodity-flow
vectors; and weak two-sided inequalities. MS4 is the sole published
mathematical input to the residual-riding proofs of Theorems A--D′.

The published proof is not reproduced in this repository. The Lean
declaration `MorellSkutella4` records the exact load/convex-combination
conclusion for a supplied finite route family; it does not encode the
common-DAG/path-validity hypothesis or the universal graph theorem. K2
continues to pass the needed per-arc consequence as an explicit hypothesis.

## E04. Dinitz--Garg--Goemans upper-side theorem

### Exact statement

For every fractional single-source flow \(x\), one can compute an
unsplittable flow \(y\) such that

\[
y_a<x_a+d_{\max}\quad\text{for every arc }a.
\]

The weaker \(y_a\le x_a+d_{\max}\) form used in repository prose follows
immediately.

### Source and scope check

Source: Yefim Dinitz, Naveen Garg, and Michel X. Goemans, “On the
Single-Source Unsplittable Flow Problem,” *Combinatorica* 19 (1999),
17--41, Theorem 3.5; local PDF
[`../../../references/dgg-1999-unsplittable.pdf`](../../../references/dgg-1999-unsplittable.pdf),
PDF page 9. Morell--Skutella restate the weak form as their Theorem 2 and
give a shorter proof.

The theorem is upper-side only. It gives neither a lower bound, a cost
guarantee, nor a convex-combination representation. Directed cycles may be
removed from the given flow before the algorithm; no simultaneous
two-sided conclusion follows from that reduction.

## E05. Morell--Skutella lower-side theorem and tightness

### Exact statement

For every fractional flow \(x\) on a single-source DAG, there is an
unsplittable flow \(y\) satisfying

\[
y_a\ge x_a-d_{\max}\quad\text{for every arc }a.    \tag{E05.1}
\]

Moreover, for every \(\varepsilon>0\), there is an instance and a
fractional flow for which no unsplittable flow satisfies

\[
y_a\ge x_a-d_{\max}+\varepsilon
\quad\text{on every arc}.                         \tag{E05.2}
\]

### Source and scope check

Source: Morell--Skutella (2022), Theorem 3 and the tightness construction
at the start of Section 3; local PDF pages 4 and 7.

The same routing is not asserted to satisfy the DGG upper bound.
“Essentially tight” means the quantified family (E05.2); it does not mean
that equality is forced on a fixed instance.

## E06. Morell--Skutella simultaneous factor-two theorem

### Exact statement

For every fractional flow \(x\) in the Morell--Skutella single-source DAG
setting, there is an unsplittable flow \(y\) such that, for every arc,

\[
\frac{x_a}{2}-d_{\max}\le y_a\le2x_a+d_{\max}.     \tag{E06.1}
\]

### Source and scope check

Source: Morell--Skutella (2022), Theorem 5; local PDF page 5 (printed
page 481).

Both inequalities hold for one routing, but (E06.1) is not an additive
\(\pm d_{\max}\) theorem. It is contextual and unused by the repository's
new proofs.

## E07. Planar single-source theorem

### Exact statements

For a planar acyclic single-source instance and fractional flow \(x\), there
is an unsplittable flow \(y\) with

\[
x_a-d_{\max}\le y_a\le x_a+d_{\max}
\quad\text{for every arc }a.                      \tag{E07.1}
\]

It can be computed in \(O(|V|^2)\) time for rational input. With
nonnegative rational arc costs \(c\), there is an unsplittable \(y\) with

\[
x_a-2d_{\max}\le y_a\le x_a+2d_{\max}
\quad\text{for every arc }a,\qquad c^\top y\le c^\top x.  \tag{E07.2}
\]

The paper separately explains that existence for arbitrary real data
follows by continuity.

### Source and scope check

Source: Vera Traub, Laura Vargas Koch, and Rico Zenklusen,
“Single-Source Unsplittable Flows in Planar Graphs,” SODA 2024,
639--668, Theorems 1.7 and 1.8; local PDF
[`../../../references/traub-vargaskoch-zenklusen-planar.pdf`](../../../references/traub-vargaskoch-zenklusen-planar.pdf),
PDF page 4, with the real-data remark on PDF page 30.

The audit checked planarity, acyclicity, common source, rational
algorithmic input, and the factor \(2\) in the cost-preserving statement.
No \(d_{\max}\)-cost theorem is claimed. Consequently a counterexample to
Conjecture 1 must be nonplanar.

## E08. Series-parallel multiflow theorem

### Exact statement

Let \(x\) be a fractional multiflow in a directed series-parallel graph,
with possibly distinct source--sink pairs and maximum demand \(d_{\max}\).
Its total arc-load vector is a convex combination of total arc-load vectors
\(y\) of unsplittable multiflows satisfying

\[
x_a-d_{\max}<y_a<x_a+d_{\max}
\quad\text{for every arc }a.                      \tag{E08.1}
\]

### Source and scope check

Source: Mohammed Majthoub Almoghrabi, Martin Skutella, and Philipp Warode,
“Integer and unsplittable multiflows in series-parallel digraphs,”
*Mathematical Programming* (2026), Theorem 2; local PDF
[`../../../references/almoghrabi-skutella-warode-series-parallel.pdf`](../../../references/almoghrabi-skutella-warode-series-parallel.pdf),
PDF page 5.

The strict bounds and total-load convex combination were checked directly.
The theorem is stronger than the single-source conclusion on this graph
class, but it does not cover arbitrary DAGs. Any counterexample to
Conjecture 1 must lie outside the directed series-parallel class.

## E09. Conditional cost transfer

### Exact statement

Assume the algorithmic Morell--Skutella two-sided conjecture: every
fractional flow \(x\) in every acyclic single-source network can be rounded
in polynomial time to an unsplittable flow within
\(\pm d_{\max}\) on every arc. Then, for every such network with
nonnegative arc costs \(c\), one can compute an unsplittable flow \(y\)
such that

\[
c^\top y\le c^\top x,\qquad
x_a-2d_{\max}\le y_a\le x_a+2d_{\max}
\quad\text{for every arc }a.                      \tag{E09.1}
\]

### Source and scope check

Source: Chaitanya Swamy, Vera Traub, Laura Vargas Koch, and Rico Zenklusen,
“Unsplittable Cost Flows from Unweighted Error-Bounded Variants,” SOSA
2026, Theorem 1.6, proved via Theorem 2.2 and Proposition 3.1; local PDF
[`../../../references/swamy-traub-vargaskoch-zenklusen-cost-flows.pdf`](../../../references/swamy-traub-vargaskoch-zenklusen-cost-flows.pdf).

This is an implication, not an unconditional cost theorem. Its hypothesis
is the algorithmic all-instance conjecture, and its conclusion uses
nonnegative costs and twice the additive error.

## E10. Liu--Reis weighted-chairman / parallel-prefix theorem

### Exact statement

Let \(m,n\) be positive integers with \(m>1\). Let
\(x\in[0,1]^{m\times n}\) satisfy
\(\sum_{i=1}^m x_{ij}=1\) for every column \(j\), and let
\(d_1,\ldots,d_n>0\). There is an assignment
\(y\in\{0,1\}^{m\times n}\), with
\(\sum_i y_{ij}=1\) for every \(j\), such that for every row \(i\) and
prefix \(t\),

\[
\left|\sum_{j=1}^{t}d_j(x_{ij}-y_{ij})\right|
\le
\left(1-\frac1{2m-2}\right)\max_j d_j.            \tag{E10.1}
\]

The assignment can be computed in linear time.

### Source and scope check

Source: Siyue Liu and Victor Reis, “Weighted Chairman Assignment and
Flow-Time Scheduling,” ITCS 2026, Theorem 1; local PDF
[`../../../references/liu-reis-2511.18546.pdf`](../../../references/liu-reis-2511.18546.pdf),
PDF pages 1--2.

The paper maps (E10.1) to a DAG consisting of \(m\) parallel prefix paths
with terminal attachments. It therefore proves a structured graph-family
case, not Conjecture 1 on arbitrary DAGs. The sharp constant depends on the
number \(m\) of assignment rows, not the number of flow commodities.
The Lean interface records the existential mathematical conclusion, not
the theorem's linear-time complexity claim.

## E11. Unsplittable transshipment one-sided theorems

### Exact statements

Let \(D\) be a finite acyclic digraph, let
\(b:V\to\mathbb R\) have total sum zero, and let \(x\ge0\) be a
\(b\)-transshipment under the outflow-minus-inflow convention. An
unsplittable \(b\)-transshipment has a source--sink path decomposition
using at most one path for each source--sink pair. If

\[
d_{\max}:=\max_{t:b(t)<0}|b(t)|,
\]

then there is an efficiently computable unsplittable transshipment
\(y^{+}\) with

\[
y^{+}_a<x_a+d_{\max}\quad\text{for every arc }a.  \tag{E11.1}
\]

There is also an efficiently computable, generally different,
unsplittable transshipment \(y^{-}\) with

\[
y^{-}_a>x_a-d_{\max}\quad\text{for every arc }a.  \tag{E11.2}
\]

For the upper theorem, reversing the network also gives the refined error
\(\min\{\max_{s:b(s)>0}b(s),\max_{t:b(t)<0}|b(t)|\}\).

### Source and scope check

Source: Srinwanti Debgupta, Sarah Morell, and Martin Skutella,
“Unsplittable Transshipments,” ICALP 2026, DOI
10.4230/LIPIcs.ICALP.2026.74, Theorems 3 and 6 and Remark 5; local PDF
[`../../../references/debgupta-morell-skutella-unsplittable-transshipments.pdf`](../../../references/debgupta-morell-skutella-unsplittable-transshipments.pdf),
PDF pages 9--10.

This direct PDF inspection corrects the earlier abstract-only ledger:
the lower-side theorem is present. The two theorems do **not** supply one
routing satisfying both sides; the paper explicitly leaves simultaneous
two-sided transshipment rounding open. The result is contextual and unused
downstream.

## E12. Outerplanar cut-condition congestion bounds

### Current exact theorem

Let \(G\) be an undirected outerplanar supply graph with capacities \(u\),
an arbitrary demand graph \(H\) on the same vertices, nonnegative demands,
and \(d_{\max}\) the largest demand. If the instance is fractionally
feasible—equivalently in this setting, if it satisfies the cut
condition—then there is a polynomial-time computable unsplittable
multicommodity flow \(y\) such that

\[
y(e)\le u(e)+2d_{\max}\quad\text{for every supply edge }e. \tag{E12.1}
\]

The companion lower bound is: for every \(\varepsilon>0\), there is a
feasible instance on an outerplanar supply graph such that every
unsplittable flow \(y\) has some supply edge \(e\) with

\[
y(e)>u(e)+\left(\frac43-\varepsilon\right)d_{\max}. \tag{E12.2}
\]

### Source, supersession, and scope check

Current source: David Alemán Espinosa and Niklas Schlomberg, “Pinning on
Tight Cuts: Improved Algorithm and Bounds for Unsplittable Multicommodity
Flows in Outerplanar Graphs,” ICALP 2026, DOI
10.4230/LIPIcs.ICALP.2026.11, Theorems 1 and 2; local PDF
[`../../../references/aleman-espinosa-schlomberg-pinning-tight-cuts.pdf`](../../../references/aleman-espinosa-schlomberg-pinning-tight-cuts.pdf),
PDF page 3.

The predecessor theorem of David Alemán-Espinosa and Nikhil Kumar,
“Unsplittable Multicommodity Flows in Outerplanar Graphs,” IPCO 2025,
Theorem 3.1, gave
\((2\alpha_{\mathrm{RL}}+1)d_{\max}\), hence
\((18/5)d_{\max}\) using the then-current ring-loading bound. It remains a
true theorem but is superseded as the frontier by (E12.1); local PDF
[`../../../references/aleman-espinosa-kumar-outerplanar.pdf`](../../../references/aleman-espinosa-kumar-outerplanar.pdf).

Both results concern undirected multicommodity capacity violation. They do
not prove a two-sided approximation to a specified fractional arc-load
vector and are orthogonal to the directed single-source DAG conjecture.

## Final boundary verdict

- E01 and E02 are proved self-containedly above and fully Lean-verified,
  including E02's \(+\infty\)-upper extension.
- E03 is the only published nonclassical theorem on which the repository's
  established new bounds logically depend.
- E04--E12 are context, exclusions, or conditional consequences. They are
  not dependencies of the new proofs.
- Direct source inspection found no contradiction to any E01--E12
  statement after the E11 and E12 corrections above.
- No source extraction, theorem interface, finite experiment, or successful
  build is being counted as a Lean proof of a published theorem.
