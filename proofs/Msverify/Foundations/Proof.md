# Stage 1 foundations: exact statements and proofs

## 0. Scope and status

This note is the formal Markdown source for Stage 1 entries F01--F11.
F01 and F03--F11 are proved below and have exact Lean counterparts.
F02 is a published finite-DAG flow-decomposition theorem; its use in the
Lean development is an explicit hypothesis, not an axiom. F12--F14 are
retired in §12 because no live result depends on them.

Nothing in this note proves the \(k=3\) conjecture, Q2, or joint selection.

## 1. F01: finite model and fixed decomposition

Let \(V\) and \(A\) be finite types, and let
\(\operatorname{tail},\operatorname{head}:A\to V\). A ranked DAG is supplied
with \(r:V\to\mathbb N\) satisfying
\[
 r(\operatorname{tail}(a))<r(\operatorname{head}(a))
 \quad(a\in A).
\]
Parallel arcs are distinct elements of \(A\). For \(S\subseteq V\), put
\[
\begin{aligned}
\delta^+(S)&=\{a:\operatorname{tail}(a)\in S,\
                    \operatorname{head}(a)\notin S\},\\
\delta^-(S)&=\{a:\operatorname{tail}(a)\notin S,\
                    \operatorname{head}(a)\in S\}.
\end{aligned}
\]
For \(f:A\to\mathbb R\),
\[
 \operatorname{div}f(v)=
 \sum_{\operatorname{tail}(a)=v}f_a-
 \sum_{\operatorname{head}(a)=v}f_a.
\]

A three-commodity instance consists of a source \(s\), terminals
\(t_1,t_2,t_3\ne s\), and demands
\(d_1\ge d_2\ge d_3>0\). A fixed fractional decomposition is a triple
\(x^i\ge0\) satisfying
\[
 \operatorname{div}x^i(v)
 =d_i\mathbf1[v=s]-d_i\mathbf1[v=t_i].
\]
Every derived quantity below is a function of this fixed triple.
Terminals may coincide with each other. Vertices unreachable from \(s\)
may remain in the graph; source reachability is named as an optional
preprocessing predicate and is not a hypothesis of any Stage 1 theorem.

Define
\[
\begin{gathered}
 m=\left\lfloor\frac{d_2}{d_3}\right\rfloor,\qquad
 e_3=d_3,\qquad e_2=md_3,\qquad c=e_2,\\
 q=\left\lfloor\frac{d_1}{e_2}\right\rfloor,\qquad
 e_1=qe_2,\qquad
 \rho_1=d_1-e_1,\qquad \rho_2=d_2-e_2.
\end{gathered}
\]
Because \(d_2/d_3\ge1\), \(m\ge1\), so \(e_2>0\). The floor inequalities
\[
 m\le d_2/d_3<m+1
\]
give
\[
 e_2\le d_2,\qquad 0\le\rho_2<d_3=e_3,\qquad e_3\le e_2.
\]
Since \(e_2\le d_2\le d_1\), \(q\ge1\). Applying the floor inequalities
to \(d_1/e_2\) gives
\[
 e_1\le d_1,\qquad 0\le\rho_1<e_2=c.
\]

For each arc, define
\[
\begin{gathered}
 p_i=x^i/d_i,\qquad x=x^1+x^2+x^3,\\
 x'=e_1p_1+e_2p_2+x^3,\\
 w=\max\{\rho_2(1-p_2)-\rho_1p_1,0\},\\
 \ell=\max\{\rho_2p_2-\rho_1(1-p_1),0\}.
\end{gathered}
\]
For a fixed \(s\)-\(t_3\) path \(P_3\), define
\[
\begin{aligned}
 \beta_a&=x'_a-e_3\mathbf1[a\in P_3],\\
 n_{\rm lo}(a)&=
 \left\lceil\frac{\max\{0,\beta_a+\ell_a-c\}}c\right\rceil,\\
 n^0_{\rm lo}(a)&=
 \left\lceil\frac{\max\{0,x'_a+\ell_a-c\}}c\right\rceil,\\
 n^0_{\rm hi}(a)&=
 \max\left\{
 \left\lfloor\frac{x'_a+c-w_a}{c}\right\rfloor,0\right\}.
\end{aligned}
\]
The path indicator is nonnegative and \(e_3>0\), so
\(\beta_a\le x'_a\). Monotonicity of maximum, division by \(c>0\), and
ceiling gives \(n_{\rm lo}(a)\le n^0_{\rm lo}(a)\).

The two integer supplies are
\[
\begin{aligned}
b(v)&=(q+1)\mathbf1[v=s]-q\mathbf1[v=t_1]-\mathbf1[v=t_2],\\
\widetilde b(v)&=(q+2)\mathbf1[v=s]-q\mathbf1[v=t_1]
 -\mathbf1[v=t_2]-\mathbf1[v=t_3].
\end{aligned}
\]
An arc is thin when \(x_a<d_3\). For paths \(P_i:s\to t_i\), the routed
load is \(y_a=\sum_i d_i\mathbf1[a\in P_i]\), and the routing is
final-good when \(\lvert y_a-x_a\rvert\le d_1\) for every arc.

These are definitions. The displayed floor consequences are proved above.

## 2. F02: path-decomposition boundary

The external input used in Stage 1 is the following exact statement.

**Path decomposition.** Let \(s\ne t\), and let \(f\ge0\) be an
\(s\)-\(t\) flow of value \(F\ge0\) on a finite DAG. There are weights
\(\lambda_P\ge0\), indexed by finite directed \(s\)-\(t\) paths, such that
\[
 \sum_P\lambda_P=F,\qquad
 f_a=\sum_P\lambda_P\mathbf1[a\in P]\quad(a\in A).
\]
In particular,
\[
 0\le f_a\le\sum_P\lambda_P=F.
\]

This is the classical finite-DAG specialization of flow decomposition.
The project records it in Lean as the explicit proposition
`PathDecomposition`; each theorem using it receives a proof of that
proposition as an argument. Every K3 use satisfies \(s\ne t_i\) by F01.

## 3. F03: scaling and finite sums

**Lemma.** If \(f\) is a nonnegative \(s\)-\(t\) flow of value \(F\) and
\(\alpha\ge0\), then \(\alpha f\) is a nonnegative \(s\)-\(t\) flow of
value \(\alpha F\). If \(f^i\) is an \(s\)-\(t_i\) flow of value \(F_i\)
for each member of a finite index set, then \(f=\sum_i f^i\) is
nonnegative and
\[
 \operatorname{div}f(v)=
 \sum_i\bigl(F_i\mathbf1[v=s]-F_i\mathbf1[v=t_i]\bigr).
\]

**Proof.** Nonnegativity of \(\alpha f\) is the product of two
nonnegative numbers. Expanding the two finite sums in the definition of
divergence gives
\[
 \operatorname{div}(\alpha f)(v)
 =\alpha\operatorname{div}f(v)
 =\alpha F\mathbf1[v=s]-\alpha F\mathbf1[v=t].
\]
For the finite sum, each \(\sum_i f^i_a\) is nonnegative. Interchanging
the finite arc and commodity sums gives
\[
\begin{aligned}
\operatorname{div}\left(\sum_i f^i\right)(v)
&=\sum_i\operatorname{div}f^i(v)\\
&=\sum_i\bigl(F_i\mathbf1[v=s]-F_i\mathbf1[v=t_i]\bigr).
\end{aligned}
\]
\(\square\)

## 4. F04: crossing identity

**Lemma.** For every \(f:A\to\mathbb R\) and \(S\subseteq V\),
\[
 \sum_{v\in S}\operatorname{div}f(v)
 =f(\delta^+(S))-f(\delta^-(S)).
\]

**Proof.** Expand the left side as an outgoing sum minus an incoming sum.
An arc with both endpoints in \(S\) occurs once in each sum and cancels.
An arc with both endpoints outside \(S\) occurs in neither sum. An arc
leaving \(S\) occurs once with sign \(+1\), and an arc entering \(S\)
occurs once with sign \(-1\). These four mutually exclusive endpoint
placements exhaust \(A\). \(\square\)

## 5. F05: exact path-crossing bounds

Let \(P\) be a directed \(u\)-\(v\) path, and let
\(N^+(P,S)\) and \(N^-(P,S)\) be its numbers of arcs in
\(\delta^+(S)\) and \(\delta^-(S)\).

**Lemma.**
\[
 N^+(P,S)-N^-(P,S)
 =\mathbf1[u\in S]-\mathbf1[v\in S].
\tag{5.1}
\]
Consequently:

1. If \(\delta^+(S)=\varnothing\), then
   \[
   N^-(P,S)=\mathbf1[v\in S]-\mathbf1[u\in S].
   \]
2. If \(\delta^+(S)=\{a\}\) and \(u\in S\), then
   \[
   N^-(P,S)\le\mathbf1[a\in P].
   \]
3. If \(\delta^+(S)=\{a\}\) and \(u\notin S\), then
   \[
   N^-(P,S)\le\mathbf1[a\in P]+\mathbf1[v\in S].
   \]

**Proof.** The path indicator has divergence
\(\mathbf1_u-\mathbf1_v\). Apply F04 to that indicator to obtain (5.1).
In case 1, \(N^+=0\). In cases 2 and 3, path simplicity gives
\(N^+\le\mathbf1[a\in P]\). Substitution in (5.1), followed by the
specified value of \(\mathbf1[u\in S]\), gives the two inequalities.
\(\square\)

## 6. F06: successor-closed unreachability

**Lemma.** Let \(S\subseteq V\) satisfy \(\delta^+(S)=\varnothing\) and
\(s\in S\). Assume the three fixed commodity flows have the F02
decompositions, and fix an \(s\)-\(t_3\) path \(P_3\). Then:

1. no vertex outside \(S\) is reachable from \(s\);
2. \(t_i\in S\) for \(i=1,2,3\);
3. on every \(a\in\delta^-(S)\),
   \[
   x^i_a=p_i(a)=x_a=x'_a=\ell_a=\mathbf1[a\in P_3]
   =\beta_a=n_{\rm lo}(a)=n^0_{\rm lo}(a)=0;
   \]
4. \(b(S)=\widetilde b(S)=0\).

**Proof.** A directed walk beginning in \(S\) can leave \(S\) only through
an arc of \(\delta^+(S)\). The latter set is empty, proving claim 1.
Every \(s\)-terminal path supplied by F02 remains in \(S\). If
\(t_i\notin S\), no such path exists; every term in its decomposition
sum is then zero, contradicting
\(\sum_P\lambda_P=d_i>0\). This proves claim 2.

Fix \(a\in\delta^-(S)\). Its tail is outside \(S\). No path beginning at
\(s\) uses \(a\), by claim 1. Every path indicator in every commodity
decomposition is zero on \(a\), so \(x^i_a=0\). Division by \(d_i>0\)
gives \(p_i(a)=0\), and the definitions give \(x_a=x'_a=0\). Since
\(\rho_1\ge0\),
\[
 \ell_a=\max\{-\rho_1,0\}=0.
\]
The fixed path \(P_3\) also begins at \(s\), so its indicator on \(a\)
is zero and \(\beta_a=0\). As \(c>0\),
\[
 \max\{0,0+0-c\}=0,
\]
which makes both lower ceilings zero. This proves claim 3.

Claim 2 and \(s\in S\) give
\[
 b(S)=(q+1)-q-1=0,\qquad
 \widetilde b(S)=(q+2)-q-1-1=0.
\]
Coincident terminals cause no exception: each indicator sum contributes
its coefficient once, and the displayed algebra still applies.
\(\square\)

## 7. F07: equality from domination and summed equality

**Lemma.** Let \(E\) be finite and let \(f,g:E\to M\), where \(M\) is an
ordered cancellative additive commutative monoid. If
\[
 f(e)\le g(e)\quad(e\in E),\qquad
 \sum_{e\in E}g(e)\le\sum_{e\in E}f(e),
\]
then \(f(e)=g(e)\) for every \(e\in E\).

**Proof.** Suppose \(f(e_0)\ne g(e_0)\). Pointwise domination gives
\(f(e_0)<g(e_0)\). Summing the weak inequalities at all other indices
and this strict inequality at \(e_0\) gives
\[
 \sum_E f<\sum_E g.
\]
This contradicts the assumed reverse weak inequality. \(\square\)

## 8. F08: scalar window algebra

All quantities in this section are evaluated on one fixed arc. F02 gives
\[
 0\le p_i\le1,\qquad 0\le x^3\le d_3=e_3.
\tag{8.1}
\]
The residual bounds from F01 give
\(0\le\rho_1<c\) and \(0\le\rho_2<e_3\le c\).

**Lemma AL.** The following statements hold.

\[
\begin{aligned}
0&\le\ell\le\rho_2p_2\le\rho_2,\\
0&\le w\le\rho_2(1-p_2)\le\rho_2, \tag{8.2}\\
x-x'&=\rho_1p_1+\rho_2p_2
       \in[0,\rho_1+\rho_2], \tag{8.3}\\
\rho_2&\le w+\rho_1p_1+\rho_2p_2, \tag{8.4}\\
x'+\ell&\le x. \tag{8.5}
\end{aligned}
\]
Moreover, on the support of \(n^0_{\rm lo}\),
\[
\begin{aligned}
n^0_{\rm lo}
&<\frac{x'+\ell}{c}
\le\frac{x}{c},\\
n^0_{\rm lo}
&<\frac{x-\rho_1p_1}{c}, \tag{8.6}
\end{aligned}
\]
and
\[
 x\ge\rho_1p_1,\qquad x<\rho_2\Longrightarrow w>0.
\tag{8.7}
\]

**Proof.** Nonnegativity of \(w,\ell\) is part of their maximum
definitions. Since \(\rho_1(1-p_1)\ge0\), the unclipped lower-window
argument is at most \(\rho_2p_2\), and that upper bound is nonnegative.
This proves the lower half of (8.2). Since \(\rho_1p_1\ge0\), the
unclipped upper-window argument is at most \(\rho_2(1-p_2)\), which is
nonnegative. This proves the upper half.

Substituting \(d_1=e_1+\rho_1\), \(d_2=e_2+\rho_2\), and
\(x^3=e_3p_3\) into \(x=\sum_i d_ip_i\) yields (8.3). Its two bounds use
\(0\le p_1,p_2\le1\). The definition of \(w\) gives
\[
 w\ge\rho_2(1-p_2)-\rho_1p_1.
\]
Adding \(\rho_1p_1+\rho_2p_2\) proves (8.4).

For (8.5), (8.2) gives \(\ell\le\rho_2p_2\), while (8.3) gives
\(x-x'=\rho_1p_1+\rho_2p_2\ge\rho_2p_2\).

Assume \(n^0_{\rm lo}\ne0\). The defining ceiling is nonnegative, so it
is positive. Put
\[
 z=\frac{\max\{0,x'+\ell-c\}}c.
\]
The equivalence \(\lceil z\rceil>0\Longrightarrow z>0\), together with
\(c>0\), gives \(x'+\ell-c>0\). Thus the maximum in \(z\) selects its
second argument. The strict ceiling inequality
\(\lceil z\rceil<z+1\) becomes
\[
 n^0_{\rm lo}<\frac{x'+\ell}{c}.
\]
Dividing (8.5) by \(c>0\) proves the middle inequality in (8.6).

For the sharper inequality, first prove
\[
 x'+\ell+\rho_1p_1\le x. \tag{8.8}
\]
If
\(\rho_2p_2-\rho_1(1-p_1)\le0\), then \(\ell=0\), and (8.8) is (8.3)
with the nonnegative term \(\rho_2p_2\) removed. If the expression is
positive, then
\[
 x-(x'+\ell)=\rho_1\ge\rho_1p_1
\]
by \(p_1\le1\). These two cases prove (8.8). Subtract
\(\rho_1p_1\), divide by \(c>0\), and combine with the strict ceiling
bound to obtain the second line of (8.6).

The first part of (8.7) follows from
\[
 x=\underbrace{x'}_{\ge0}+\rho_1p_1+\rho_2p_2.
\]
For the second part, assume \(x<\rho_2\). Equation (8.3) and \(x'\ge0\)
give
\[
 x'<\rho_2-\rho_1p_1-\rho_2p_2
 =\rho_2(1-p_2)-\rho_1p_1.
\]
The left side is nonnegative, so the expression on the right is positive.
The maximum defining \(w\) selects this positive expression, and \(w>0\).
\(\square\)

## 9. F09: ultrathin identities

**Lemma AL8.**
\[
 n^0_{\rm hi}=0
 \quad\Longleftrightarrow\quad x'<w
 \quad\Longleftrightarrow\quad x<\rho_2.
\tag{9.1}
\]
In addition, the following statement strengthens both historical
case-dependent lower-window conclusions:
\[
 x<d_3\quad\Longrightarrow\quad n^0_{\rm lo}=0.
\tag{9.2}
\]

**Proof.** For any real \(z\),
\(\max\{\lfloor z\rfloor,0\}=0\) exactly when \(\lfloor z\rfloor\le0\),
which is exactly when \(z<1\). With
\(z=(x'+c-w)/c\) and \(c>0\), this is \(x'<w\). This proves the first
equivalence in (9.1).

If \(x'<w\), then \(w>0\). The maximum defining \(w\) selects its
unclipped argument, so
\[
 x'<\rho_2-\rho_1p_1-\rho_2p_2.
\]
Adding the residual terms and using (8.3) gives \(x<\rho_2\).
Conversely, the final paragraph of the proof of AL gives
\[
 x'<\rho_2-\rho_1p_1-\rho_2p_2=w
\]
when \(x<\rho_2\). This proves the second equivalence.

For (9.2), (8.5), thinness, and \(d_3=e_3\le c\) give
\[
 x'+\ell\le x<d_3\le c.
\]
Therefore \(\max\{0,x'+\ell-c\}=0\), and its divided ceiling is zero.
\(\square\)

## 10. F10: prefix crossing inequalities

Fix a topological rank \(r:V\to\mathbb N\). A bijection
\(A\simeq\operatorname{Fin}(|A|)\) supplies an injective map
\(\eta:A\to\mathbb N\) with \(\eta(a)<|A|\). Define the total arc position
\[
 \pi(a)=r(\operatorname{tail}(a))(|A|+1)+\eta(a).
\tag{10.1}
\]
The remainder of \(\pi(a)\) modulo \(|A|+1\) is \(\eta(a)\), so \(\pi\)
is injective. If \(\operatorname{head}(a)=\operatorname{tail}(b)\), then
\[
\begin{aligned}
\pi(a)
&<r(\operatorname{tail}(a))(|A|+1)+(|A|+1)\\
&=(r(\operatorname{tail}(a))+1)(|A|+1)\\
&\le r(\operatorname{tail}(b))(|A|+1)
\le\pi(b).
\end{aligned}
\tag{10.2}
\]
Thus every directed path traverses arcs in strictly increasing
\(\pi\)-position. This construction makes the arbitrary tie-break in the
original statement explicit.

For a nonnegative \(s\)-\(t\) flow \(f\) of value \(F\ge0\), a vertex set
\(S\), and \(\tau\in\mathbb N\), write
\[
\begin{aligned}
\operatorname{In}_{\le\tau}
 &=\sum_{\substack{a\in\delta^-(S)\\\pi(a)\le\tau}}f_a,
&
\operatorname{In}_{<\tau}
 &=\sum_{\substack{a\in\delta^-(S)\\\pi(a)<\tau}}f_a,\\
\operatorname{Out}_{\le\tau}
 &=\sum_{\substack{a\in\delta^+(S)\\\pi(a)\le\tau}}f_a,
&
\operatorname{Out}_{<\tau}
 &=\sum_{\substack{a\in\delta^+(S)\\\pi(a)<\tau}}f_a.
\end{aligned}
\]

**Lemma PRE.** If \(s\notin S\), then
\[
\operatorname{In}_{\le\tau}\le F+\operatorname{Out}_{<\tau},
\qquad
\operatorname{Out}_{\le\tau}\le\operatorname{In}_{<\tau}.
\tag{10.3}
\]
If \(s\in S\), then
\[
\operatorname{In}_{\le\tau}\le\operatorname{Out}_{<\tau},
\qquad
\operatorname{Out}_{\le\tau}\le F+\operatorname{In}_{<\tau}.
\tag{10.4}
\]

**Proof.** Use the explicit F02 decomposition
\[
 f_a=\sum_P\lambda_P\mathbf1[a\in P],\qquad
 \lambda_P\ge0,\qquad \sum_P\lambda_P=F.
\tag{10.5}
\]
Fix one directed path \(P=(a_1,\ldots,a_h)\). Its crossings of \(S\)
alternate because, after an entering arc, the path is inside \(S\), and
after an exiting arc, it is outside \(S\). Equation (10.2) shows that
their positions strictly increase.

Suppose first that \(s\notin S\). Every exit among the arcs with
\(\pi\le\tau\) has an earlier entry. Pair the exit with the immediately
preceding entry. That entry has strictly smaller position, hence belongs
to the strict prefix \(\pi<\tau\). These pairs are injective, so
\[
 N^+_{\le\tau}(P,S)\le N^-_{<\tau}(P,S).
\tag{10.6}
\]
Every entry other than the first entry has an immediately preceding
exit. Pairing those entries with those exits gives
\[
 N^-_{\le\tau}(P,S)\le1+N^+_{<\tau}(P,S).
\tag{10.7}
\]

Now suppose that \(s\in S\). Every entry has an immediately preceding
exit, and every exit other than the first exit has an immediately
preceding entry. Strict increase of \(\pi\) gives the two injective
pairings
\[
 N^-_{\le\tau}(P,S)\le N^+_{<\tau}(P,S),\qquad
 N^+_{\le\tau}(P,S)\le1+N^-_{<\tau}(P,S).
\tag{10.8}
\]
These arguments also cover paths with no crossing and paths with one
crossing; the relevant count is then zero or one as displayed.

Multiply (10.6)--(10.8) by the nonnegative \(\lambda_P\), sum over all
paths, and use (10.5). The sum of every path-crossing count is the
corresponding \(f\)-mass. The additive \(1\) contributes
\(\sum_P\lambda_P=F\). This yields (10.3)--(10.4) for every \(S\) and
\(\tau\), independently of the placement of \(t\).
\(\square\)

For reference, the Lean development also proves a rank-block
specialization without F02. If the prefixes are defined by
\(r(\operatorname{tail}(a))\le\tau\), conservation on
\(\{v\notin S:r(v)\le\tau\}\) and
\(\{v\in S:r(v)\le\tau\}\) gives the corresponding four inequalities.
That result does not replace PRE at a total-order threshold that cuts
through a tail-rank tie.

## 11. F11: the target-unreachable region

Fix \(t\in V\), and put
\[
 U_t=\{v\in V:\text{there is no directed path from \(v\) to \(t\)}\}.
\]

**Lemma.** \(U_t\) is successor-closed. If a flow \(f\) has an F02
decomposition into \(s\)-\(t\) paths, then
\[
 \operatorname{head}(a)\in U_t\Longrightarrow f_a=0.
\]

**Proof.** Suppose an arc \(a\) leaves \(U_t\). Its head has a directed
path to \(t\). Prepending \(a\) produces a directed walk from its tail to
\(t\), contradicting membership of the tail in \(U_t\). Thus no arc
leaves \(U_t\).

Suppose \(\operatorname{head}(a)\in U_t\). Any \(s\)-\(t\) path containing
\(a\) has, after \(a\), a suffix from \(\operatorname{head}(a)\) to \(t\).
No such suffix exists, so every path indicator in the decomposition is
zero on \(a\). The nonnegative weighted reconstruction formula gives
\(f_a=0\). \(\square\)

## 12. Retired Stage 1 material

F12 (BUF), F13 (GAP/GAP+), and F14 (OM-M) belong to a superseded
ordered-model route. The live Q1 proof uses the enhanced-run framework
instead. A recomputation of the dependency graph finds no live incoming
edge from any theorem to F12, F13, or F14. Their historical statements,
proofs, corrections, and reviews remain intact in
[`../K3/Core/Proof.md`](../K3/Core/Proof.md) and the archived audit
records.

Their Stage 1 disposition is therefore **N/A—obsolete**, not
“awaiting Lean.” Reviving any of the three requires a new dependency
audit before it can become a formalization obligation.
