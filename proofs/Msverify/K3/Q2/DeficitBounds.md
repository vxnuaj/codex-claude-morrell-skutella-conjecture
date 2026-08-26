# Q2 finite-cap deficit bounds and exact counterexamples

## 1. Scope and verdicts

This note audits the deficit claims used around the open \(m=q=1\)
PC2 problem. It proves or refutes only the following sharply separated
statements.

| ID | Exact statement | Verdict |
|---|---|---|
| Q2-04 | Every **finite-cap** cut satisfies \(v_0(S)\le k_m+\mathbf 1[t_3\in S]-\mathbf 1[s\in S]\). | Fully graph-level Lean-verified in `Foundation.lean`; this note retains an independent arithmetic derivation. |
| Q2-04x | The same inequality for arbitrary cuts, with no finite-cap hypothesis. | False by the exact `nu3-ferry` cut \(\{o_0\}\). |
| Q2-05 | Every finite-cap cut has \(v_0(S)\le1\). | False by the exact `nu3-ferry` cut with \(v_0=2\). |
| Q2-06 | PC2 holds on the finite `nu3-ferry` instance. | True by one explicit path and one explicit integral \(\nu\). |
| Q2-07 | Every finite-cap cut has \(v_0(S)\le2\). | False by an exact rational flow on a 21-vertex DAG with \(v_0=3\). |
| Q2-08 | No absolute constant bounds all finite-cap deficits. | Open. The previous assertion is withdrawn. |

The Q2-07 witness is a single finite example. It refutes bounds \(1\)
and \(2\); it cannot prove that the deficits are unbounded. None of the
results in this note proves or refutes PC2 in general.

## 2. Definitions

Fix \(m=q=1\), demands \(d_1\ge d_2\ge d_3>0\), and put
\(c=d_3\), \(\rho _1=d_1-c\), and \(\rho _2=d_2-c\). For an arc \(a\),
write

\[
 p_1(a)=\frac{x^1_a}{d_1},\qquad
 p_2(a)=\frac{x^2_a}{d_2},
\]

\[
 x'_a=c\,p_1(a)+c\,p_2(a)+x^3_a,
\qquad
 \ell_a=\max\{\rho _2p_2(a)-\rho _1(1-p_1(a)),0\},
\]

and

\[
 \widetilde n_{\rm lo}(a)
 =\max\!\left\{0,\left\lceil
 \frac{x'_a+\ell_a-c}{c}\right\rceil\right\}.
\tag{2.1}
\]

An arc is thin when its total load \(x_a<d_3\), mid when
\(d_3\le x_a<d_2\), and fat when \(x_a\ge d_2\). Let
\(k_t(S)\) and \(k_m(S)\) be the numbers of thin and mid arcs in
\(\delta^+(S)\). The PC2 residual supply is

\[
 b=2\mathbf 1_s-\mathbf 1_{t_1}-\mathbf 1_{t_2}.
\]

The baseline deficit is

\[
 v_0(S)=b(S)
 +\widetilde n_{\rm lo}(\delta^-(S))
 -k_t(S)-k_m(S).
\tag{2.2}
\]

A cut is **finite-cap** when it has no fat exit:

\[
 x_a<d_2\qquad\text{for every }a\in\delta^+(S).
\tag{2.3}
\]

This qualification matters. A fat exit has infinite upper capacity in
the fixed-path \(\nu\)-system, so Hoffman imposes no finite inequality
on that cut.

## 3. Q2-04: the corrected finite-cap bound

At \(q=1\), CAP-M1 uses the supply

\[
 \widetilde b
 =3\mathbf 1_s-\mathbf 1_{t_1}
  -\mathbf 1_{t_2}-\mathbf 1_{t_3},
\]

lower bounds \(\widetilde n_{\rm lo}\), upper capacity \(1\) on thin
arcs, upper capacity \(2\) on mid arcs, and no finite cap on fat arcs.
For a finite-cap cut, feasibility of the CAP-M1 carrier gives

\[
 \widetilde b(S)
 +\widetilde n_{\rm lo}(\delta^-(S))
 \le k_t(S)+2k_m(S).
\tag{3.1}
\]

The two supplies satisfy the exact identity

\[
 b(S)=\widetilde b(S)
 -\mathbf 1[s\in S]+\mathbf 1[t_3\in S].
\tag{3.2}
\]

Substitute (3.2) into (2.2), then apply (3.1):

\[
\begin{aligned}
v_0(S)
&=\widetilde b(S)-\mathbf 1[s\in S]+\mathbf 1[t_3\in S]
  +\widetilde n_{\rm lo}(\delta^-(S))-k_t(S)-k_m(S)\\
&\le k_m(S)+\mathbf 1[t_3\in S]-\mathbf 1[s\in S].
\end{aligned}
\tag{3.3}
\]

This proves Q2-04 with the finite-cap hypothesis. The Lean theorem
`finiteCap_deficit_bound` verifies the integer comparison (3.1)--(3.3).
The graph-level theorem `finiteCap_deficit_bound_graph` in
[`Foundation.lean`](Foundation.lean) now supplies (3.1) from the fully
formalized CAP-M1 cut theorem and proves the complete all-instance
statement.

## 4. The `nu3-ferry` instance

### 4.1 Graph and flow

The vertices are

\[
(s,o_0,o_1,v_0,u_1,v_2,u_3,v_4,u_5,v_6,t_3,w_7,t_1,t_2).
\]

The demands are \((d_1,d_2,d_3)=(9,8,5)\), so
\((c,\rho _1,\rho _2)=(5,4,3)\). The complete arc and flow table is:

| \(a\) | tail | head | \(x^1_a\) | \(x^2_a\) | \(x^3_a\) | \(\widetilde n_{\rm lo}(a)\) |
|---:|---|---|---:|---:|---:|---:|
| 0 | \(o_0\) | \(v_0\) | \(8\) | \(13/2\) | \(5\) | 3 |
| 1 | \(v_0\) | \(u_1\) | \(2\) | \(7/8\) | \(5\) | 1 |
| 2 | \(u_1\) | \(v_2\) | \(0\) | \(1/2\) | \(5\) | 1 |
| 3 | \(v_2\) | \(u_3\) | \(2\) | \(7/8\) | \(5\) | 1 |
| 4 | \(u_3\) | \(v_4\) | \(0\) | \(1/2\) | \(5\) | 1 |
| 5 | \(v_4\) | \(u_5\) | \(2\) | \(7/8\) | \(5\) | 1 |
| 6 | \(u_5\) | \(v_6\) | \(0\) | \(1/2\) | \(5\) | 1 |
| 7 | \(v_6\) | \(w_7\) | \(2\) | \(43/8\) | \(0\) | 0 |
| 8 | \(s\) | \(o_0\) | \(8\) | \(13/2\) | \(5\) | 3 |
| 9 | \(s\) | \(o_1\) | \(0\) | \(3/2\) | \(0\) | 0 |
| 10 | \(s\) | \(t_1\) | \(1\) | \(0\) | \(0\) | 0 |
| 11 | \(o_1\) | \(t_2\) | \(0\) | \(3/2\) | \(0\) | 0 |
| 12 | \(v_0\) | \(v_2\) | \(2\) | \(3/8\) | \(0\) | 0 |
| 13 | \(v_0\) | \(v_4\) | \(2\) | \(3/8\) | \(0\) | 0 |
| 14 | \(v_0\) | \(v_6\) | \(2\) | \(39/8\) | \(0\) | 0 |
| 15 | \(v_6\) | \(t_3\) | \(0\) | \(0\) | \(5\) | 0 |
| 16 | \(u_1\) | \(t_1\) | \(2\) | \(0\) | \(0\) | 0 |
| 17 | \(u_1\) | \(t_2\) | \(0\) | \(3/8\) | \(0\) | 0 |
| 18 | \(u_3\) | \(t_1\) | \(2\) | \(0\) | \(0\) | 0 |
| 19 | \(u_3\) | \(t_2\) | \(0\) | \(3/8\) | \(0\) | 0 |
| 20 | \(u_5\) | \(t_1\) | \(2\) | \(0\) | \(0\) | 0 |
| 21 | \(u_5\) | \(t_2\) | \(0\) | \(3/8\) | \(0\) | 0 |
| 22 | \(w_7\) | \(t_1\) | \(2\) | \(0\) | \(0\) | 0 |
| 23 | \(w_7\) | \(t_2\) | \(0\) | \(43/8\) | \(0\) | 0 |

Taking outflow minus inflow in the displayed vertex order gives

\[
\operatorname{div}(x^1)=9\mathbf1_s-9\mathbf1_{t_1},\quad
\operatorname{div}(x^2)=8\mathbf1_s-8\mathbf1_{t_2},\quad
\operatorname{div}(x^3)=5\mathbf1_s-5\mathbf1_{t_3}.
\tag{4.1}
\]

Every table entry is nonnegative. Thus these are valid commodity
flows of the stated demands. A topological rank is
\[
(0,1,1,2,3,4,5,6,7,8,10,9,10,10)
\]
in the displayed vertex order; every listed arc strictly increases
rank. Hence this graph is acyclic.

### 4.2 Q2-05: exact deficit two

Let

\[
S_F=\{v_0,v_2,v_4,v_6,t_3\}.
\]

Its entering arcs are \(0,2,4,6\), with lower counts \(3,1,1,1\).
Its exiting arcs are \(1,3,5,7\), whose loads are respectively

\[
\frac{63}{8},\quad\frac{63}{8},\quad
\frac{63}{8},\quad\frac{59}{8}.
\]

All four lie in \([5,8)\), so the cut is finite-cap, has no thin exit,
and has four mid exits. Also \(b(S_F)=0\). Therefore

\[
v_0(S_F)=0+(3+1+1+1)-0-4=2.
\tag{4.2}
\]

For example, the exceptional first entering lower count follows from

\[
x'_0=\frac{1945}{144},\qquad
\ell_0=\frac{287}{144},\qquad
\left\lceil\frac{x'_0+\ell_0-5}{5}\right\rceil=3.
\]

Formula (2.1), applied to all 24 rows, gives exactly the lower-count
column in the table. Hence (4.2) is an exact flow-level refutation of
the uniform deficit-one lemma.

### 4.3 Q2-04x: why finite-cap cannot be omitted

Take \(S_X=\{o_0\}\). Its only entering arc is \(8\), with lower count
three, and its only exit is arc \(0\), whose load is \(39/2\ge8\).
Thus the exit is fat. We have

\[
b(S_X)=0,\qquad k_t(S_X)=k_m(S_X)=0,\qquad v_0(S_X)=3.
\]

The right side of the unrestricted Q2-04 formula is
\(0+\mathbf1[t_3\in S_X]-\mathbf1[s\in S_X]=0\). Thus the literal
all-cuts statement would say \(3\le0\), and is false. This does not
contradict the finite-cap theorem: the fat exit gives this cut infinite
capacity in the relevant Hoffman system.

### 4.4 Q2-06: an explicit PC2 certificate

Let \(\pi\) be the \(s\)-to-\(t_3\) path with arc sequence

\[
(8,0,1,2,3,4,5,6,15).
\tag{4.3}
\]

In arc order \(0,\ldots,23\), define

\[
\nu=(2,1,0,1,0,0,0,0,2,0,0,0,1,0,0,0,1,0,0,1,0,0,0,0).
\tag{4.4}
\]

The endpoint table proves that (4.3) is contiguous from \(s\) to
\(t_3\). Substitution of (4.4) gives

\[
\operatorname{div}(\nu)
=2\mathbf1_s-\mathbf1_{t_1}-\mathbf1_{t_2}.
\tag{4.5}
\]

For every arc, the same substitution verifies

\[
\nu_a\ge
\max\{0,\widetilde n_{\rm lo}(a)-\mathbf1_\pi(a)\},
\tag{4.6}
\]

\[
\nu_a\le1-\mathbf1_\pi(a)\quad\text{on thin arcs},
\qquad
\nu_a\le1\quad\text{on mid arcs},
\tag{4.7}
\]

with no upper bound required on fat arcs. Equations (4.3)--(4.7)
are a direct feasible solution of the fixed-path PC2 system. They prove
PC2 on this finite instance without relying on an optimizer. Exact
enumeration independently finds four \(s\)-to-\(t_3\) paths, three of
which satisfy every fixed-path Hoffman cut.

For completeness, this certificate also has the original
carrier/decomposition form. The residual \(\nu\) in (4.4) is the sum
of the two unit paths

\[
P_1=(8,0,1,16)\quad(s\to t_1),\qquad
P_2=(8,0,12,3,19)\quad(s\to t_2).
\]

Hence
\(\widetilde n=\mathbf1_{P_1}+\mathbf1_{P_2}+\mathbf1_\pi
=\nu+\mathbf1_\pi\) has supply
\(3@s,-1@t_1,-1@t_2,-1@t_3\), dominates
\(\widetilde n_{\rm lo}\), is at most \(1\) on thin arcs and at most
\(2\) on mid arcs, and every mid arc with
\(\widetilde n_a=2\) lies on \(\pi\). This is precisely the required
finite-instance CAP-M1 decomposition.

## 5. Q2-07: exact finite-cap deficit three

### 5.1 Two-track DAG construction

Use demands

\[
(d_1,d_2,d_3)=(9,9,5),\qquad
(c,\rho _1,\rho _2)=(5,4,4).
\]

The vertices are two tracks

\[
o_0,\ldots,o_8,\qquad i_0,\ldots,i_8
\]

and terminals \(t_1,t_2,t_3\). The source is \(o_0\). Give \(o_j\)
and \(i_j\) rank \(j\), and give each terminal rank \(9\). Every arc
in the following complete table strictly increases rank, so the graph
is a DAG.

| \(a\) | tail | head | \(x^1_a\) | \(x^2_a\) | \(x^3_a\) | \(\widetilde n_{\rm lo}(a)\) |
|---:|---|---|---:|---:|---:|---:|
| 0 | \(o_0\) | \(i_1\) | \(251/50\) | \(9\) | \(5\) | 3 |
| 1 | \(o_0\) | \(o_1\) | \(199/50\) | \(0\) | \(0\) | 0 |
| 2 | \(i_0\) | \(i_1\) | \(0\) | \(0\) | \(0\) | 0 |
| 3 | \(i_1\) | \(o_2\) | \(251/50\) | \(0\) | \(99/25\) | 1 |
| 4 | \(i_1\) | \(i_2\) | \(0\) | \(9\) | \(26/25\) | 1 |
| 5 | \(o_1\) | \(o_2\) | \(199/50\) | \(0\) | \(0\) | 0 |
| 6 | \(i_2\) | \(o_3\) | \(0\) | \(449/50\) | \(0\) | 0 |
| 7 | \(i_2\) | \(i_3\) | \(0\) | \(1/50\) | \(26/25\) | 0 |
| 8 | \(o_2\) | \(o_3\) | \(9\) | \(0\) | \(99/25\) | 1 |
| 9 | \(o_3\) | \(i_4\) | \(9\) | \(449/50\) | \(26/25\) | 3 |
| 10 | \(o_3\) | \(o_4\) | \(0\) | \(0\) | \(73/25\) | 0 |
| 11 | \(i_3\) | \(i_4\) | \(0\) | \(1/50\) | \(26/25\) | 0 |
| 12 | \(i_4\) | \(o_5\) | \(632/125\) | \(21/10\) | \(0\) | 0 |
| 13 | \(i_4\) | \(i_5\) | \(493/125\) | \(69/10\) | \(52/25\) | 1 |
| 14 | \(o_4\) | \(o_5\) | \(0\) | \(0\) | \(73/25\) | 0 |
| 15 | \(i_5\) | \(o_6\) | \(0\) | \(69/10\) | \(52/25\) | 1 |
| 16 | \(i_5\) | \(i_6\) | \(493/125\) | \(0\) | \(0\) | 0 |
| 17 | \(o_5\) | \(o_6\) | \(632/125\) | \(21/10\) | \(73/25\) | 1 |
| 18 | \(o_6\) | \(i_7\) | \(251/50\) | \(9\) | \(0\) | 2 |
| 19 | \(o_6\) | \(o_7\) | \(9/250\) | \(0\) | \(5\) | 1 |
| 20 | \(i_6\) | \(i_7\) | \(493/125\) | \(0\) | \(0\) | 0 |
| 21 | \(o_7\) | \(i_8\) | \(9/250\) | \(0\) | \(5\) | 1 |
| 22 | \(o_7\) | \(o_8\) | \(0\) | \(0\) | \(0\) | 0 |
| 23 | \(i_7\) | \(i_8\) | \(2241/250\) | \(9\) | \(0\) | 2 |
| 24 | \(i_8\) | \(t_1\) | \(9\) | \(0\) | \(0\) | 0 |
| 25 | \(i_8\) | \(t_2\) | \(0\) | \(9\) | \(0\) | 0 |
| 26 | \(i_8\) | \(t_3\) | \(0\) | \(0\) | \(5\) | 0 |

The table is generated by an exact stock-preserving construction.
Before each layer, let \(O_j\) and \(I_j\) be the three commodity
stocks on the outside and inside tracks. For an entering vector \(z\),
send \(z\) from \(o_j\) to \(i_{j+1}\), \(O_j-z\) from \(o_j\) to
\(o_{j+1}\), and \(I_j\) from \(i_j\) to \(i_{j+1}\). For an exiting
vector \(z\), reverse the crossing and use the analogous two holdover
arcs. The eight crossing vectors, in order, are

\[
\begin{array}{c|c}
\text{kind}&z\\ \hline
I&(251/50,9,5)\\
O&(251/50,0,99/25)\\
O&(0,449/50,0)\\
I&(9,449/50,26/25)\\
O&(632/125,21/10,0)\\
O&(0,69/10,52/25)\\
I&(251/50,9,0)\\
I&(9/250,0,5).
\end{array}
\tag{5.1}
\]

Each crossing vector is coordinatewise at most the stock on its tail
side; the remaining values are exactly the nonnegative holdover rows
in the table. Starting from \(O_0=(9,9,5)\), \(I_0=0\), the final
stocks are \(O_8=0\), \(I_8=(9,9,5)\), which the three terminal arcs
drain. Consequently

\[
\operatorname{div}(x^1)=9\mathbf1_{o_0}-9\mathbf1_{t_1},\quad
\operatorname{div}(x^2)=9\mathbf1_{o_0}-9\mathbf1_{t_2},\quad
\operatorname{div}(x^3)=5\mathbf1_{o_0}-5\mathbf1_{t_3}.
\tag{5.2}
\]

Thus the table is a genuine nonnegative three-commodity flow, not only
an ordered-cut configuration.

### 5.2 The target cut

Let

\[
S_3=\{i_0,\ldots,i_8,t_1,t_2,t_3\}.
\]

The complete endpoint table gives

\[
\delta^-(S_3)=\{0,9,18,21\},\qquad
\delta^+(S_3)=\{3,6,12,15\}.
\tag{5.3}
\]

For the four entries, formula (2.1) has the following exact values:

| arc | \(x'_a\) | \(\ell_a\) | \((x'_a+\ell_a-5)/5\) | \(\widetilde n_{\rm lo}(a)\) |
|---:|---:|---:|---:|---:|
| 0 | \(1151/90\) | \(502/225\) | \(501/250\) | 3 |
| 9 | \(4963/450\) | \(898/225\) | \(501/250\) | 3 |
| 18 | \(701/90\) | \(502/225\) | \(251/250\) | 2 |
| 21 | \(251/50\) | \(0\) | \(1/250\) | 1 |

The four exit loads, in the order \(3,6,12,15\), are

\[
\frac{449}{50},\quad\frac{449}{50},\quad
\frac{1789}{250},\quad\frac{449}{50}.
\tag{5.4}
\]

Every number in (5.4) lies in \([5,9)\). Hence the cut is finite-cap
with \(k_t=0\) and \(k_m=4\). The source is outside, while \(t_1,t_2\)
are inside, so

\[
b(S_3)=-2.
\]

Using (5.3) and the lower counts in the table,

\[
v_0(S_3)=-2+(3+3+2+1)-0-4=3.
\tag{5.5}
\]

This exact DAG-flow cut refutes the universal deficit-two lemma. It is
consistent with Q2-04, whose right side here is
\(4+1-0=5\).

## 6. Q2-08: the exact open question

The only absolute-constant formulation recorded as live is:

> Does there exist \(C\in\mathbb N\) such that, for every finite
> single-source DAG, every positive demand triple in the open
> \(m=q=1\) regime
> (\(0\le\rho _1<c\) and \(0<\rho _2<c\)), every valid
> three-commodity fractional flow on that DAG,
> and every finite-cap vertex cut \(S\), one has \(v_0(S)\le C\)?

Its negation is

\[
\forall C\in\mathbb N\ \exists(G,d,x,S)
\quad S\text{ finite-cap and }v_0(S)>C.
\tag{6.1}
\]

The one witness (5.5) proves only that a valid \(C\) cannot be \(0\),
\(1\), or \(2\). It supplies neither the quantifier pattern nor the
parametric family required by (6.1). Therefore both the existence of
an absolute constant and its negation remain open.

## 7. Machine-checked boundary

[`DeficitBounds.lean`](DeficitBounds.lean) uses the shared graph
divergence and directed-cut definitions. It verifies:

- the complete integer implication (3.1)--(3.3);
- every ferry endpoint, commodity conservation equation,
  nonnegativity and demand-box inequality, lower-count value, and
  relevant cut;
- the explicit \((\pi,\nu)\) certificate (4.3)--(4.7);
- every two-track endpoint, rank inequality, commodity conservation
  equation, nonnegativity and demand-box inequality, lower-count
  value, and target cut; and
- the exact deficit conclusions \(2\) and \(3\), plus the unrestricted
  Q2-04x counterexample.

It contains no axiom and no `sorry`. It does not formalize CAP-M1,
Gale--Hoffman, the general relief calculus, Q2/PC2, or either direction
of the open statement in §6.

The independent exact Python gate is
[`../../../../research/K3/Q2/verification/deficit_cluster_exact.py`](../../../../research/K3/Q2/verification/deficit_cluster_exact.py).
It uses `fractions.Fraction`, reconstructs both flows, checks the
two-track rank and actual crossing sets, and includes deliberate
corrupted-certificate failure controls. Its finite computations are
certificates for the displayed instances, not a proof of any
all-instance theorem.
