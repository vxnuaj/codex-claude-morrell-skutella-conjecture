# Q2-09 projection lemmas — lower deficit forces ordered blue overlap

## 1. Status and boundary

This note proves exact pointwise consequences of the literal lower window
and one pairwise path-decomposition consequence in the open \(m=q=1\)
regime. They are formally verified in
[`FractionalProjection.lean`](FractionalProjection.lean).

It does **not** prove either of the two open implications in the current
Q2-09 projection architecture:

1. for a valid Q2 real-flow instance, CAP-M1 together with its literal
   lower window implies feasibility of the joint *fractional* labelled
   system; or
2. fractional feasibility of that joint system implies an integral
   labelled path triple.

Proofs of both implications would suffice for Q2-09. A counterexample to
either abstract implication would refute only that route unless it is
reconstructed as a valid Q2 real-flow instance with the full literal
window. Both implications remain open. The finite SMT results below are
computational evidence only.

## 2. Exact scalar statement

Put

\[
 a=\rho _1,\qquad b=\rho _2,\qquad
 n^*=p_1+p_2+p_3,
\]

where \(0\le p_i\le1\), \(0\le b\le a\), and \(c>0\). At \(q=1\),

\[
 x'=cn^*,\qquad
 \ell=\max\{bp_2-a(1-p_1),0\},
\]

and

\[
 L=\left\lceil
   \frac{\max\{0,x'+\ell-c\}}{c}
 \right\rceil .
\]

Then the exact asymmetric estimate is

\[
 x'<cL
 \quad\Longrightarrow\quad
 cL-x'<bp_2-a(1-p_1).
\tag{2.1}
\]

Since \(b\le a\), this implies

\[
 cL-x'<a(p_1+p_2-1).
\tag{2.2}
\]

Consequently,

\[
 p_1+p_2>1,
 \qquad
 cL-x'<ap_1,
 \qquad
 cL-x'<ap_2.
\tag{2.3}
\]

In the open regime \(a\ge b>0\). Therefore every lower-deficient arc
has positive support in both blue normalized commodities. The first
inequality (2.1) is strictly stronger than (2.2) when \(b<a\).

## 3. Proof

Assume \(x'<cL\). Nonnegativity of \(x'\) and positivity of \(c\)
give \(L>0\). The already-certified strict lower-support row gives

\[
 cL<x'+\ell.
\tag{3.1}
\]

Combining (3.1) with \(x'<cL\) gives
\(\ell>cL-x'>0\). Hence the positive branch of the maximum defining
\(\ell\) is active:

\[
 \ell=bp_2-a(1-p_1).
\tag{3.2}
\]

Equations (3.1)--(3.2) prove (2.1). Because \(b\le a\) and
\(p_2\ge0\),

\[
 bp_2-a(1-p_1)
 \le ap_2-a(1-p_1)
 =a(p_1+p_2-1),
\tag{3.3}
\]

which proves (2.2). Positivity of \(cL-x'\) gives
\(p_1+p_2>1\), and the inequalities
\(p_1+p_2-1\le p_i\), for \(i=1,2\), prove (2.3).

No cut, carrier, or finite-topology assumption enters this proof.

## 4. Pairwise ordering of deficient arcs

Let

\[
 D=\{a:x'(a)<cL(a)\}.
\]

For distinct \(a,b\in D\), (2.3) gives

\[
 [p_1(a)+p_2(a)]+[p_1(b)+p_2(b)]>2.
\]

Hence either \(p_1(a)+p_1(b)>1\) or
\(p_2(a)+p_2(b)>1\). In a unit-flow path decomposition, two arc loads
whose sum exceeds one must occur together on some positive-weight
stored path: otherwise every path uses at most one of them and their
total load is at most one. The two arcs are therefore comparable by
directed arc precedence along that path.

Thus the deficient arcs are pairwise ordered by `ArcPrecedes`. The
witnessing blue commodity and stored path may depend on the pair. This
does **not** prove that one blue path contains every deficient arc, nor
does it choose any labelled path triple.

## 5. Exact remaining dual target

Aggregate the two blue labels as \(g=y_1+y_2\), and write \(r=y_3\).
The normalized original pair
\(b=p_1+p_2\), \(p_3\) already satisfies every upper row:

- on a thin arc, \(x\ge c(p_1+p_2+p_3)\) and \(x<c\), so
  \(p_1+p_2+p_3<1\);
- on a mid arc,
  \(x\ge d_2(p_1+p_2)\) and \(x<d_2\), so
  \(p_1+p_2<1\).

Only the lower rows can fail. Let \(D\) be their deficient set and put
\(\delta_a=L_a-(p_{1,a}+p_{2,a}+p_{3,a})\).

For a Farkas tuple, let \(\phi,\psi\) be blue and red node potentials,
and let \(\mu,\tau,\beta\ge0\) multiply the lower, thin, and mid rows.
For \(a=u\to v\), put

\[
 q^g_a=\phi_u-\phi_v-\mu_a+\tau_a+\beta_a,
 \qquad
 q^r_a=\psi_u-\psi_v-\mu_a+\tau_a,
\]

where \(\tau\) and \(\beta\) vanish off their arc classes. Dual
feasibility is \(q^g,q^r\ge0\). Evaluating the dual objective on the
normalized original flows gives the exact identity

\[
\begin{aligned}
 \operatorname{DualObj}
 ={}&\sum_a b_aq^g_a+\sum_a p_{3,a}q^r_a
 +\sum_a\mu_a(n^*_a-L_a)\\
 &+\sum_{a\ {\rm thin}}\tau_a(1-n^*_a)
 +\sum_{a\ {\rm mid}}\beta_a(1-b_a).
\end{aligned}
\tag{5.1}
\]

All displayed terms are nonnegative except the lower-deficit terms
\(-\mu_a\delta_a\) on \(D\). Therefore an infeasibility certificate
must make those terms dominate every nonnegative slack in (5.1).
Equations (2.1)--(2.2) sharply bound each \(\delta_a\), but no proved
all-DAG argument yet converts the dual column constraints and the
pairwise ordering of \(D\) into the required reverse domination.

This is the precise fractional-feasibility gap. It is not discharged by
the pointwise inequalities alone.

## 6. Exact integral-projection reduction

Independently of the literal window, let \(T\) and \(M\) be the thin
and mid arc sets, and define the blue, red, and total balances

\[
 b_B=2\mathbf1_s-\mathbf1_{t_1}-\mathbf1_{t_2},
 \qquad
 b_R=\mathbf1_s-\mathbf1_{t_3},
 \qquad b=b_B+b_R.
\]

With \(B\) the out-minus-in incidence operator, put

\[
\begin{aligned}
 Q_M&=\{g\ge0:Bg=b_B,\ g_a\le1\ (a\in M)\},\\
 R&=\{r\ge0:Br=b_R\},\\
 P_M&=Q_M+R.
\end{aligned}
\tag{6.1}
\]

A total real carrier \(h\) has a fractional blue/red labeling exactly
when \(h\in P_M\). Decomposing a feasible two-unit blue flow supplies
the two blue terminal labels. For fixed integral \(h\), Q2-09b rounds
the red fiber and gives an integral labelled triple. The abstract
integral-projection claim is therefore exactly

\[
 P_M\cap\{h:h\ge L,\ h_a\le1\ (a\in T)\}\ne\varnothing
 \quad\Longrightarrow\quad
 \text{that intersection contains an integral }h.
\tag{6.2}
\]

Membership in \(P_M\) has an exact cut projection. For
\(Bh=b\) and \(h\ge0\), it is equivalent to

\[
 b_B(S)\le
 h(\delta^+(S)\setminus M)
 +\sum_{a\in M\cap\delta^+(S)}\min\{h_a,1\}
 \qquad\text{for every }S\subseteq V.
\tag{6.3}
\]

Indeed, (6.3) is precisely the capacitated-flow cut condition for
choosing \(g\), with capacity \(h_a\) off \(M\) and
\(\min\{h_a,1\}\) on \(M\); then \(r=h-g\). Linearizing the minima,
(6.3) is equivalent to

\[
 b_B(S)\le h(\delta^+(S)\setminus D)+|D|
 \quad
 (D\subseteq M\cap\delta^+(S)).
\tag{6.4}
\]

For a feasible joint point, \(h_a\le2\) on mid arcs. Using the three
special terminal balances, every row in (6.4) is automatic except

\[
 h(\delta^+(S)\setminus\{a\})\ge1
\tag{6.5}
\]

for

\[
 s,t_3\in S,qquad t_1,t_2\notin S,qquad
 a\in M\cap\delta^+(S).
\]

For an integral carrier, failure of (6.5) is exactly a cut with no
entering carrier load and one sole outgoing mid arc of load two. Thus
the whole projection obstruction is a doubled-mid bridge separating
\(s,t_3\) from \(t_1,t_2\).

This reduction does not by itself prove (6.2). In particular, the
combined cut function

\[
 F_h(S)=h(\delta^+(S))-
   \max\bigl(\{h_a:a\in M\cap\delta^+(S)\}\cup\{0\}\bigr)
\]

is not submodular, even on an integral labelled carrier. Take the three
paths

\[
 s\to x\to t_1,qquad s\to y\to t_2,qquad s\to t_3,
\]

and \(M=\{x\to t_1,y\to t_2\}\). For
\(I=\{s,t_3\}\), \(A=I\cup\{x\}\),
\(B=I\cup\{y\}\), and \(U=I\cup\{x,y\}\),

\[
 F_h(I)=2,qquad F_h(A)=F_h(B)=F_h(U)=1,
\]

so \(F_h(A)+F_h(B)=2<3=F_h(I)+F_h(U)\). This refutes only a naive
combined-submodularity uncrossing proof, not the projection theorem.

The projection claim is proved in the following special cases:

- \(M=\varnothing\), by ordinary integer bounded-flow rounding of the
  total carrier;
- \(T=\varnothing\) and \(L=0\), by independently choosing integral
  points of the blue and red network-flow polytopes;
- a feasible joint point already has integral \(g\) or integral \(r\),
  because the other flow then lies in a network-flow box with integral
  bounds and can be rounded. This includes a unique red-path topology.

No proof or exact counterexample is known in the general case.

## 7. Exact falsification gate

[`../../../../research/K3/Q2/verification/pc2_fractional_projection_dual_smt.py`](../../../../research/K3/Q2/verification/pc2_fractional_projection_dual_smt.py)
synthesizes an exact three-commodity real flow on a complete forward
ordered potential DAG and an exact Farkas certificate that the literal
fractional labelled system is infeasible.  Every SAT model is rebuilt
with `Fraction`; its flow, lower rows, optional CAP carrier, multiplier
signs and class support, Farkas columns, and negative right-hand side are
checked independently. The complete path census must agree within the
stated routing limit. A relaxed SAT model is also compared with the
literal lower window before it can be classified as hypothesis
separation.

The relaxed ablations separate hypotheses:

- the free lower model with an integral CAP carrier is SAT on five
  vertices;
- local levels zero through three with an integral CAP carrier are SAT
  on five vertices;
- local levels four and five are UNSAT on the same bounded topology;
- the already-certified discounted support row
  \(L>0\Rightarrow cL<x-\rho _1p_1\), even together with CAP and the
  base lower/class rows, is SAT on
  six vertices and therefore does not by itself imply fractional
  labelability;
- the base lower/class rows and the strict blue-excess row (2.2), even
  **without** requiring an integral CAP carrier, are UNSAT on the
  canonical five-, six-, and seven-vertex topologies for demands
  \((9,8,5)\);
- adding CAP gives the same bounded UNSAT result through the canonical
  seven-vertex topology for demands \((9,8,5)\), and on the
  seven-vertex topology for demands \((5,4,3)\), \((7,5,4)\), and
  \((9,6,5)\);
- the stronger asymmetric row (2.1), with all deficient arcs restricted
  to \(L=2\), is UNSAT on the canonical five-vertex topology. Without
  either window consequence, the same \(L=2\)-only relaxed model is SAT
  and its reconstructed lower vector differs from the literal window.

The unrestricted eight-vertex blue-excess run timed out after 300
seconds.  The slice with at most twelve enabled arcs timed out after
180 seconds. The newer asymmetric, \(L=2\)-only, at-most-twelve-arc
slice also timed out after 120 seconds. All three runs are inconclusive.
None of the UNSAT results is an all-DAG theorem.

[`../../../../research/K3/Q2/verification/pc2_falsifier.py`](../../../../research/K3/Q2/verification/pc2_falsifier.py)
also preserves an exact six-vertex positive control with demands
\((9,8,5)\). Each normalized marginal sends \(9/10\) through one source
branch and \(1/10\) through the other, while the literal lower count on
the first branch is three. Q2 is feasible, but its unique labelled
routing sends all three labels through the first branch. Thus every
normalized marginal must move; freezing even one original marginal is
an invalid proof architecture.

The SAT relaxed witnesses refute only their explicitly weakened
implications.  They do not satisfy the literal lower window and do not
refute Q2.

## 8. Formal verification

`FractionalProjection.lean` proves:

- `lowerCount_deficit_lt_rawLower`;
- `lowerCount_deficit_lt_rho1_blueExcess`;
- `lowerCount_deficit_lt_each_blue_component`;
- `lowerCount_deficit_blue_sum_gt_one`;
- `lowerCount_deficit_blue_components_pos`;
- `exists_path_using_both_of_value_lt_two_loads`;
- `K3FractionalFlow.lower_deficit_lt_blueExcess`;
- `K3FractionalFlow.lower_deficit_lt_rawLower`;
- `K3FractionalFlow.lower_deficit_blue_support`;
- `K3FractionalFlow.lower_deficient_arcs_comparable`.

The last theorem proves pairwise directed comparability only. It does
not assert a common path through the deficient set.

The file contains no axiom, `sorry`, `admit`, or open-obligation marker.
