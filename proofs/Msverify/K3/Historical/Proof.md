# Audited proofs for the Stage 4 historical lemmas

All sums below are finite.  A path is represented by its arc indicator,
so every indicator is either zero or one.  These results are local facts
about the abandoned proof programs; they are not dependencies of the live
`k=3` architecture.

## H01 — quadratic-potential move formula

Fix a fractional aggregate load \(x\), an unsplittable routing load \(y\),
a commodity of demand \(d>0\), its current path \(P\), and an alternative
path \(Q\).  Put
\[
  \delta_a=y_a-x_a,\qquad
  y'_a=y_a+d(\mathbf1_Q(a)-\mathbf1_P(a)).
\]
There are four membership cases for an arc \(a\).

1. If \(a\in Q\setminus P\), then
   \[
   (y'_a-x_a)^2-(y_a-x_a)^2
      =(\delta_a+d)^2-\delta_a^2
      =d(d+2\delta_a).
   \]
2. If \(a\in P\setminus Q\), then
   \[
   (y'_a-x_a)^2-(y_a-x_a)^2
      =(\delta_a-d)^2-\delta_a^2
      =-\,d(2\delta_a-d).
   \]
3. If \(a\in P\cap Q\), the two indicators cancel and \(y'_a=y_a\).
4. If \(a\notin P\cup Q\), both indicators vanish and \(y'_a=y_a\).

Summing the four disjoint cases gives
\[
\Phi(y')-\Phi(y)=
\sum_{a\in Q\setminus P}d(d+2\delta_a)
-\sum_{a\in P\setminus Q}d(2\delta_a-d). \tag{H01.1}
\]

Define the current-routing-dependent weights
\[
  \widetilde w^P_a
    =2\delta_a+d-2d\mathbf1_P(a).
\]
Expanding the right side below in the same four cases gives
\[
  \Phi(y')-\Phi(y)
    =d\left(
       \sum_{a\in Q}\widetilde w^P_a
       -\sum_{a\in P}\widetilde w^P_a
      \right). \tag{H01.2}
\]
Because \(d>0\), the move does not decrease \(\Phi\) exactly when the
weight of \(P\) is at most the weight of \(Q\).  Requiring this for every
alternative path and every commodity proves the minimum-weight-path
characterization of weak local minima.

## H02 — equilibrium inequality

For commodity \(i\), write \(d_i>0\), let \(r_i(a)=\mathbf1_{P_i}(a)\),
and let \(p_i(a)\) be the normalized fractional arc load.  Thus
\[
  \delta_a=y_a-x_a
    =\sum_i d_i\bigl(r_i(a)-p_i(a)\bigr). \tag{H02.1}
\]
Let
\[
  L_i=\sum_a r_i(a),\qquad
  \ell_i=\sum_a p_i(a).
\]
At a weak local minimum, H01 says that \(P_i\) has no larger
\(\widetilde w^i\)-weight than any \(s\)-to-\(t_i\) path.  Average that
inequality against a normalized path decomposition of commodity \(i\).
Its expected path indicator is \(p_i\), hence
\[
\sum_a r_i(a)\widetilde w^i_a
 \le \sum_a p_i(a)\widetilde w^i_a. \tag{H02.2}
\]
Insert
\(\widetilde w^i_a=2\delta_a+d_i-2d_i r_i(a)\).
Since \(r_i(a)^2=r_i(a)\), (H02.2) rearranges to
\[
2\sum_a\bigl(r_i(a)-p_i(a)\bigr)\delta_a
 \le d_i\left(
       L_i+\ell_i-2\sum_a p_i(a)r_i(a)
     \right). \tag{H02.3}
\]
Every term \(p_i(a)r_i(a)\) is nonnegative.  Multiplication by \(d_i\)
therefore yields
\[
2d_i\sum_a\bigl(r_i(a)-p_i(a)\bigr)\delta_a
 \le d_i^2(L_i+\ell_i). \tag{H02.4}
\]
Sum (H02.4) over \(i\), interchange the two finite sums, and use
(H02.1):
\[
\begin{aligned}
2\sum_i d_i\sum_a(r_i(a)-p_i(a))\delta_a
 &=2\sum_a\delta_a
       \sum_i d_i(r_i(a)-p_i(a))\\
 &=2\sum_a\delta_a^2.
\end{aligned}
\]
Consequently
\[
  2\lVert y-x\rVert_2^2
     \le \sum_i d_i^2(L_i+\ell_i).
\]
The discarded overlap term is nonnegative; no path-length-independent
arcwise conclusion is inferred from this aggregate inequality.

## H03 — strict-local-minimum reduction

The word “generic” in the archived sketch is made precise here.
Fix one finite instance.  Let \(\mathcal R\) be its finite routing set,
let \(Y_r\in\mathbb R^A\) be routing \(r\)'s load vector, and identify
routings with the same load vector.  For a feasible fractional aggregate
\(z\), put
\[
  \phi_z(r)=\lVert Y_r-z\rVert_2^2.
\]
Call \(z\) **generic** when
\(\phi_z(r)\ne\phi_z(r')\) for all distinct load classes \(r,r'\).

### Generic feasible aggregates are dense

Every routing load belongs to the feasible aggregate polytope \(C\).
Every fractional multiflow aggregate also belongs to
\(\operatorname{conv}\{Y_r:r\in\mathcal R\}\): choose a path decomposition
for each commodity, independently sample one path per commodity, and
take the product distribution.  Its expected unsplittable load is the
given aggregate.

For two distinct load vectors \(u,v\), define
\[
  f_{u,v}(z)=\lVert u-z\rVert_2^2-\lVert v-z\rVert_2^2.
\]
The quadratic terms in \(z\) cancel, so \(f_{u,v}\) is affine.  It is
not identically zero on \(C\), because \(u\in C\) and
\[
  f_{u,v}(u)=-\lVert u-v\rVert_2^2<0.
\]

We use the following finite affine-avoidance argument.  Let \(C\) be
convex and let \(f_1,\ldots,f_N\) be affine functions, none identically
zero on \(C\).  Inductively suppose \(z\in C\) avoids the first \(j\)
zero sets.  Choose \(w\in C\) with \(f_{j+1}(w)\ne0\), and consider
\(z_t=(1-t)z+tw\), \(0<t<1\).  Each function
\(t\mapsto f_i(z_t)\) is affine.  For \(i\le j\) it is nonzero at
\(t=0\); for \(i=j+1\) it is nonzero at \(t=1\).  A nonzero affine
function has at most one root.  The \(j+1\) functions therefore forbid
only finitely many values of \(t\), while \((0,1)\) is infinite.  Choose
an allowed \(t\).  Convexity gives \(z_t\in C\), completing the
induction.

Apply this argument to the finitely many \(f_{u,v}\) to obtain a generic
\(z_\ast\in C\).  For an arbitrary \(x\in C\), the segment
\[
  x_t=(1-t)x+t z_\ast
\]
lies in \(C\).  For each pair \(u\ne v\), the affine function
\(t\mapsto f_{u,v}(x_t)\) is nonzero at \(t=1\), so it has at most one
root.  Avoiding the finite set of roots while taking \(t\downarrow0\)
produces generic feasible aggregates arbitrarily close to \(x\).

### Descent and passage to the limit

At a generic aggregate \(x_t\), start from any routing and repeatedly
make a single-commodity move that strictly decreases \(\phi_{x_t}\).
There are finitely many load classes, and the potential strictly
decreases at every step, so the process terminates.  At termination no
adjacent distinct load class has smaller potential.  Genericity excludes
equality, hence every adjacent distinct load class has larger potential:
the terminal routing is a strict local minimum modulo load-equivalence.

Assume every such strict local minimum satisfies
\[
  |Y_r(a)-x_t(a)|\le d_{\max}\quad\text{for every arc }a. \tag{H03.1}
\]
Choose a sequence of generic \(x_n\to x\) and a terminal routing \(r_n\)
for each \(x_n\).  Finiteness of \(\mathcal R\) supplies a routing \(r\)
that occurs on an infinite subsequence.  On that subsequence (H03.1)
reads
\[
  |Y_r(a)-x_n(a)|\le d_{\max}.
\]
Absolute value is continuous and there are finitely many arcs, so the
limit gives
\[
  |Y_r(a)-x(a)|\le d_{\max}
\]
on every arc.  This proves the reduction for the original, possibly
nongeneric, fractional flow.  H04 refutes the reduction's hypothesis,
not this implication.

## H10 — pinch bound P1

Fix an arc and a probability mixture \((\lambda_r)_r\) of nonnegative
rounded routing loads \(Y_r\), with barycenter
\[
  x'=\sum_r\lambda_rY_r.
\]
Let \(W\) be a set of mixture members and
\(\mu=\sum_{r\in W}\lambda_r\).  If every \(r\in W\) carries at least
\(e_1+e_2\) on the arc, then
\[
\begin{aligned}
x'
 &=\sum_{r\in W}\lambda_rY_r+
   \sum_{r\notin W}\lambda_rY_r\\
 &\ge\sum_{r\in W}\lambda_r(e_1+e_2)
  =\mu(e_1+e_2).
\end{aligned}
\]
For \(e_1+e_2>0\),
\[
  \mu\le\frac{x'}{e_1+e_2}.
\]
This is an arcwise bound only; it supplies no union bound over damaged
arcs.

## H11 — pinch bound P2

Let \(W^{\rm dmg}\) have mixture weight
\(\mu^{\rm dmg}\), and suppose every member in this set has load strictly
larger than
\[
  T=x'+e_1-w.
\]
All routing loads and mixture weights are nonnegative, hence
\[
  x'=\sum_r\lambda_rY_r
     \ge\sum_{r\in W^{\rm dmg}}\lambda_rY_r
     >\mu^{\rm dmg}T
\]
when \(\mu^{\rm dmg}>0\); the asserted weak bound also holds when
\(\mu^{\rm dmg}=0\).  In the historical regime,
\[
  0\le w\le\rho_2<e_3\le e_1,
\]
so \(e_1-w>0\) and \(T>x'\ge0\).  Division by \(T\) gives
\[
  \mu^{\rm dmg}\le\frac{x'}{x'+e_1-w}<1.
\]
As H10, this is a fixed-arc statement.

## H12 — mixture-marginal identity Q

Let \(s_{r,i}(a)\in\{0,1\}\) record whether routing \(r\)'s commodity
\(i\) path uses arc \(a\), and define
\[
  q_i(a)=\sum_r\lambda_r s_{r,i}(a).
\]
If the rounded routing-load mixture has barycenter \(x'\), then on every
arc
\[
\begin{aligned}
\sum_i e_iq_i(a)
 &=\sum_i e_i\sum_r\lambda_rs_{r,i}(a)\\
 &=\sum_r\lambda_r\sum_i e_is_{r,i}(a)\\
 &=x'_a
  =\sum_i e_ip_i(a).
\end{aligned}
\]
The middle equality is only an interchange of two finite sums.
Commoditywise equality is not implied.  For example, with
\(e_1=e_2=1\), \(q=(1,0)\) and \(p=(0,1)\) have the same weighted
aggregate but \(q\ne p\).

## H15 — Stage-A per-arc safety switch

Fix an arc.  Suppose Stage A rounds down, so its post-rounding displacement
from \(x'\) is nonpositive.  The maximum total later upward movement in
the floor-chain tree is \(e_1-e_3\).  Therefore the final rounded
displacement \(D\) satisfies
\[
  D\le e_1-e_3.
\]
The upper window obeys \(w\le\rho_2<e_3\), hence
\[
  D\le e_1-e_3<e_1-w.
\]
This is the strict upper-safety threshold in the historical damage
characterization.

If Stage A rounds up, its displacement is nonnegative and the maximum
later downward movement is \(e_1-e_3\).  Thus
\[
  D\ge-(e_1-e_3).
\]
For the lower window \(\ell\le\rho_2<e_3\),
\[
  D\ge-(e_1-e_3)>-(e_1-\ell),
\]
which is the strict lower-safety threshold.  The conclusion is per arc;
H13's failed steering idea attempted to impose all desired directions
simultaneously.

## H19 — conditional repair induction P2

This implication is valid but retired because H18 refutes its universal
premise.  Let \(\mathcal C\) be the finite family of Hoffman cuts.  For
each cut \(S\), let

- \(D_S\in\mathbb Z\) be its current positive deficit; and
- \(U_S\) be the set of currently unraised eligible outgoing repair arcs.

Assume
\[
  D_S>0\quad\Longrightarrow\quad |U_S|\ge D_S \tag{H19.1}
\]
for every cut.  Pick a violated cut \(S_0\).  By (H19.1),
\(U_{S_0}\ne\varnothing\); choose \(a\in U_{S_0}\) and raise its upper
capacity by one.

For every cut \(S\) whose outgoing boundary contains \(a\), both
\(|U_S|\) and \(D_S\) decrease by one.  Their difference is unchanged.
For every other cut both quantities are unchanged.  Increasing an upper
capacity cannot create a new positive deficit.  Hence (H19.1) is
preserved after the raise.

The selected cut's positive deficit decreases by one, and no cut's
positive deficit increases.  Therefore
\[
  \sum_{S\in\mathcal C}\max(D_S,0)
\]
strictly decreases.  It is a nonnegative integer, so after finitely many
raises it reaches zero.  At that point every Hoffman inequality holds and
the repaired box-flow system is feasible.  This proof establishes only
the conditional repair process; H18 shows that (H19.1) need not hold.
