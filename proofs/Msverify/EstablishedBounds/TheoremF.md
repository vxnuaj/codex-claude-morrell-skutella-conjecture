# Corrected Theorem F: the \(k=3\) per-arc dichotomy

Status: **corrected statement formally verified in Lean**. The original
version in `Proof.md` was not true as written. This note gives the exact
replacement, proves every membership case, records exact counterexamples
to the discarded assertions, and separates the proved conditional
corollary from its open feasibility premise.

Lean source:
[`TheoremF.lean`](TheoremF.lean). Independent exact finite adversarial
gate:
[`verification/theorem_f_exact.py`](verification/theorem_f_exact.py).
The finite gate is computational evidence, not a proof.

## 1. Setting and exact leaf invariants

Fix one arc \(a\) in one leaf of the two-stage peel-and-round
construction for the bottom-up \(k=3\) floor chain. Write

\[
e_3\mid e_2\mid e_1,\qquad
d_1=e_1+\rho _1,\qquad d_2=e_2+\rho _2,
\]

where

\[
0<e_3\le e_2\le e_1,\qquad
0\le \rho _1,\qquad 0\le \rho _2<e_3,\qquad d_2\le d_1.
\tag{1.1}
\]

Let

\[
p_i=p_i(a):=\frac{x^i_a}{d_i}\in[0,1]\qquad(i=1,2).
\]

The residual of commodity \(3\) is zero. Define the two damage windows

\[
\begin{aligned}
u&:=\rho _2(1-p_2)-\rho _1p_1,
&w&:=u^+=\max(u,0),\\
v&:=\rho _2p_2-\rho _1(1-p_1),
&\ell&:=v^+=\max(v,0).
\end{aligned}
\tag{1.2}
\]

Let \(x'\) be the rounded-demand fractional load. If \(f\in[0,e_3)\)
is its \(e_3\)-fractional part, the first box rounding \(z\) has offset

\[
\alpha:=z_a-x'_a\in
\begin{cases}
\{-f,e_3-f\},&f>0,\\
\{0\},&f=0.
\end{cases}
\tag{1.3}
\]

After peeling \(P_3\), the second box rounding is \(g\), and

\[
\beta:=g_a-z_a+e_3\mathbf 1_{P_3}(a),\qquad
\sigma:=\alpha+\beta=g_a+e_3\mathbf 1_{P_3}(a)-x'_a.
\tag{1.4}
\]

The input to the second rounding is \(e_3\)-integral. Since
\(e_3\mid e_2\), either it is already \(e_2\)-integral or its
\(e_2\)-remainder belongs to
\(\{e_3,2e_3,\ldots,e_2-e_3\}\). Rounding to either adjacent
\(e_2\)-grid value therefore gives

\[
-(e_2-e_3)\le\beta\le e_2-e_3.
\tag{1.5}
\]

Equations (1.3)--(1.5) give the strict bounds

\[
-e_2<\sigma<e_2.
\tag{1.6}
\]

Peel an \(s\)-\(t_2\) path \(P_2\) from \(g\) and put

\[
h:=g-e_2\mathbf 1_{P_2}.
\]

The remaining single-commodity flow \(h\) has value \(e_1\), is
\(e_2\)-integral, and has the form

\[
e_1=q e_2,\qquad h_a=n e_2,\qquad 0\le n\le q
\tag{1.7}
\]

for integers \(q\ge1\) and \(n\ge0\). The final \(P_1\) is a support
path of \(h\), and every arc with \(h_a=e_1\) is forced onto \(P_1\).
Consequently,

\[
\begin{array}{ll}
a\in P_1 &\Longrightarrow h_a\ge e_2,\\
a\notin P_1&\Longrightarrow h_a\le e_1-e_2.
\end{array}
\tag{1.8}
\]

The first implication uses \(n\ge1\) on a support-path arc. For the
second, \(a\notin P_1\) and the full-arc rule exclude \(n=q\); hence
\(n\le q-1\).

Let \(y'\) be the divisible-demand routing at the leaf. Since
\(g=h+e_2\mathbf 1_{P_2}\),

\[
\begin{aligned}
D&:=y'_a-x'_a\\
 &=e_1\mathbf 1_{P_1}(a)+e_2\mathbf 1_{P_2}(a)
   +e_3\mathbf 1_{P_3}(a)-x'_a\\
 &=\sigma+e_1\mathbf 1_{P_1}(a)-h_a.
\end{aligned}
\tag{1.9}
\]

Restoring the residual demands on the same paths gives the exact
deviation identity

\[
\Delta:=y_a-x_a
=D+\rho _1(\mathbf 1_{P_1}(a)-p_1)
  \rho _2(\mathbf 1_{P_2}(a)-p_2).
\tag{1.10}
\]

An arc has upper damage when \(\Delta>d_1\) and lower damage when
\(\Delta<-d_1\).

## 2. Correct window arithmetic

From (1.2), nonnegativity of \(\rho_1\), and \(p_1,p_2\in[0,1]\),

\[
0\le w\le \rho _2(1-p_2),\qquad
0\le\ell\le\rho _2p_2.
\tag{2.1}
\]

Adding the two inequalities gives the bound used in the repaired proof:

\[
w+\ell\le\rho _2<e_3.
\tag{2.2}
\]

When both raw expressions \(u\) and \(v\) are positive,
\(w+\ell=u+v=\rho _2-\rho _1\). That equality does not extend to
points at which one raw expression is nonpositive.

## 3. Corrected theorem

**Theorem F′ (per-arc necessity and local arithmetic).** For every arc
of every leaf satisfying (1.1)--(1.10):

1. If \(\Delta>d_1\), then
   \[
   a\in P_1\cap P_2,\qquad
   w>0,\qquad
   \sigma>e_2-w,\qquad
   \alpha>e_3-w.
   \tag{F1}
   \]

2. If \(\Delta<-d_1\), then the stronger conclusion
   \[
   a\notin P_1\cup P_2,\qquad
   \ell>0,\qquad
   \sigma<\ell-e_2,\qquad
   \alpha<\ell-e_3
   \tag{F2}
   \]
   holds. In particular, the original necessary condition
   \(a\notin P_2\) holds.

3. The level-1 interval
   \[
   I_1:=[\ell-e_3,e_3-w]
   \tag{F3a}
   \]
   has width
   \[
   |I_1|=2e_3-(w+\ell)>e_3.
   \tag{F3b}
   \]
   At least one locally available first-stage offset lies in \(I_1\).
   More precisely,
   \[
   \begin{aligned}
   -f\in I_1&\iff f\le e_3-\ell,\\
   e_3-f\in I_1&\iff w\le f.
   \end{aligned}
   \tag{F3c}
   \]
   Thus \(f<w\) makes the down direction the unique safe direction,
   and \(f>e_3-\ell\) makes the up direction the unique safe
   direction. These two forced regions are disjoint.

4. The level-2 interval
   \[
   I_2:=[\ell-e_2,e_2-w]
   \tag{F4a}
   \]
   has width
   \[
   |I_2|=2e_2-(w+\ell)>2e_2-e_3\ge e_2.
   \tag{F4b}
   \]
   Hence, for every \(r\in[0,e_2)\), at least one member of the
   abstract adjacent-grid pair
   \[
   -r,\qquad e_2-r
   \tag{F4c}
   \]
   lies in \(I_2\).

Part 4 is only a local lattice-arithmetic statement. It does not assert
that both adjacent offsets are compatible with a fixed \(P_3\) peel,
nor that choices can be made simultaneously on all arcs.

## 4. Proof of the upper necessity statement

There are four membership cases for \((P_1,P_2)\).

### Case U00: \(a\notin P_1\) and \(a\notin P_2\)

Equations (1.9)--(1.10) give

\[
\Delta=\sigma-h_a-\rho _1p_1-\rho _2p_2.
\]

Every term after \(\sigma\) is nonpositive. By (1.6) and
\(e_2\le e_1\le d_1\),

\[
\Delta<e_2\le d_1.
\]

Upper damage is impossible in this case.

### Case U01: \(a\notin P_1\) and \(a\in P_2\)

Here

\[
\Delta=\sigma-h_a-\rho _1p_1+\rho _2(1-p_2).
\]

Use \(\sigma<e_2\), \(h_a\ge0\),
\(\rho _1p_1\ge0\), and
\(\rho _2(1-p_2)\le\rho _2\):

\[
\Delta<e_2+\rho _2=d_2\le d_1.
\]

Upper damage is impossible in this case.

### Case U10: \(a\in P_1\) and \(a\notin P_2\)

By (1.8), \(h_a\ge e_2\). Therefore

\[
\begin{aligned}
\Delta
&=\sigma+e_1-h_a+\rho _1(1-p_1)-\rho _2p_2\\
&<e_2+e_1-e_2+\rho _1=d_1.
\end{aligned}
\]

Upper damage is impossible in this case.

### Case U11: \(a\in P_1\cap P_2\)

The preceding three cases prove the two membership conclusions in
(F1). In the remaining case,

\[
\Delta
=\sigma+e_1-h_a+\rho _1(1-p_1)+\rho _2(1-p_2).
\]

If \(\Delta>d_1=e_1+\rho _1\), then

\[
\sigma>h_a-
\bigl(\rho _2(1-p_2)-\rho _1p_1\bigr)
=h_a-u.
\tag{4.1}
\]

Since \(h_a\ge e_2\) and \(\sigma<e_2\), (4.1) forces \(u>0\).
Thus \(w=u\), and (4.1) yields

\[
\sigma>h_a-w\ge e_2-w.
\tag{4.2}
\]

Finally, \(\sigma=\alpha+\beta\) and
\(\beta\le e_2-e_3\). Subtracting that upper bound from (4.2) gives

\[
\alpha>e_3-w.
\]

This proves (F1).

## 5. Proof of the lower necessity statement

Again enumerate all four membership cases.

### Case L11: \(a\in P_1\cap P_2\)

Use \(h_a\le e_1\), (1.6), and nonnegativity of both residual terms:

\[
\begin{aligned}
\Delta
&=\sigma+e_1-h_a+\rho _1(1-p_1)+\rho _2(1-p_2)\\
&>-e_2\ge-e_1\ge-d_1.
\end{aligned}
\]

Lower damage is impossible in this case.

### Case L01: \(a\notin P_1\) and \(a\in P_2\)

By (1.8), \(h_a\le e_1-e_2\). Since
\(\rho _1p_1\le\rho _1\),

\[
\begin{aligned}
\Delta
&=\sigma-h_a-\rho _1p_1+\rho _2(1-p_2)\\
&>-e_2-(e_1-e_2)-\rho _1=-d_1.
\end{aligned}
\]

Lower damage is impossible in this case.

### Case L10: \(a\in P_1\) and \(a\notin P_2\)

Use \(h_a\le e_1\), \(\rho _1(1-p_1)\ge0\), and
\(\rho _2p_2\le\rho _2\):

\[
\begin{aligned}
\Delta
&=\sigma+e_1-h_a+\rho _1(1-p_1)-\rho _2p_2\\
&>-e_2-\rho _2=-d_2\ge-d_1.
\end{aligned}
\]

Lower damage is impossible in this case.

### Case L00: \(a\notin P_1\cup P_2\)

The preceding cases prove both nonmembership conclusions in (F2). In
the remaining case,

\[
\Delta=\sigma-h_a-\rho _1p_1-\rho _2p_2.
\]

The assumption \(\Delta<-d_1=-e_1-\rho _1\) is equivalent to

\[
\sigma-h_a
<-e_1+\rho _2p_2-\rho _1(1-p_1)
=-e_1+v.
\tag{5.1}
\]

On the other hand, (1.6) and \(h_a\le e_1-e_2\) give

\[
\sigma-h_a>-e_2-(e_1-e_2)=-e_1.
\tag{5.2}
\]

Equations (5.1)--(5.2) force \(v>0\), so \(\ell=v\). Combining
(5.1) with \(h_a\le e_1-e_2\) gives

\[
\sigma<-e_1+\ell+h_a\le\ell-e_2.
\tag{5.3}
\]

Since \(\sigma=\alpha+\beta\) and
\(\beta\ge-(e_2-e_3)\), (5.3) gives

\[
\alpha<\ell-e_3.
\]

This proves (F2).

## 6. Proof of the local interval statements

Equation (2.2) gives

\[
2e_3-(w+\ell)>e_3,
\]

which proves (F3b).

For the down offset, the upper inequality in \(I_1\) always holds:

\[
-f\le0<e_3-w.
\]

Its lower inequality is

\[
\ell-e_3\le-f\iff f\le e_3-\ell.
\]

For the up offset, the lower inequality always holds because
\(\ell<e_3\) and \(e_3-f\ge0\). Its upper inequality is

\[
e_3-f\le e_3-w\iff w\le f.
\]

If neither offset were safe, then
\[
f>e_3-\ell
\quad\text{and}\quad
f<w,
\]
which would imply \(w+\ell>e_3\), contradicting (2.2). This proves
(F3c) and the existence assertion in part 3.

For part 4, (2.2) and \(e_3\le e_2\) give

\[
|I_2|=2e_2-(w+\ell)>2e_2-e_3\ge e_2.
\]

Fix \(r\in[0,e_2)\). The lower adjacent offset \(-r\) always satisfies
the upper endpoint inequality because
\[
-r\le0<e_2-w.
\]
If it also satisfies \(\ell-e_2\le-r\), it belongs to \(I_2\).
Otherwise \(r>e_2-\ell\). From \(w+\ell<e_3\le e_2\),
\[
w<e_2-\ell<r,
\]
and hence
\[
e_2-r<e_2-w.
\]
Moreover \(e_2-r>0\ge\ell-e_2\). Thus the upper adjacent offset
\(e_2-r\) belongs to \(I_2\). This proves (F4).

## 7. Exact corrections to the original text

The following are mathematical corrections, not stylistic changes.

### 7.1 The old window-sum bound is false

Take

\[
\rho _2=\frac12,\qquad
\rho _1=\frac14,\qquad
p_1=p_2=0.
\]

Then
\[
w=\frac12,\qquad \ell=0,\qquad
\rho _2-\rho _1=\frac14.
\]

Therefore \(w+\ell\le\rho _2-\rho _1\) is false. The same example
refutes the old displayed lower bound
\[
2e_3-(w+\ell)\ge2e_3-(\rho _2-\rho _1).
\]

### 7.2 “Nearest grid point” is false

Take

\[
e_3=1,\quad
\rho _2=\frac9{10},\quad
\rho _1=0,\quad
p_1=p_2=0,\quad
f=\frac45.
\]

Then \(w=9/10\), \(\ell=0\), and \(f<w\), so (F3c) makes down the
unique safe direction. Its distance is \(4/5\), while the upper grid
point has distance \(1/5\). Thus the safe forced direction need not be
the metrically nearest grid point.

### 7.3 The old joint-gap bound is false

Let \(e_2=3\), \(e_3=1\), and \(f=1/5\). A lower first-stage choice
followed by the two second-stage directions can give joint offsets

\[
-\frac65,\qquad \frac95.
\]

Their gap is \(3=e_2\), which exceeds \(e_2-e_3=2\). The repaired
argument uses the true gap \(e_2\) and the stronger width conclusion
\(|I_2|>e_2\).

### 7.4 A fixed peel can remove one abstract adjacent option

There is also a boundary condition omitted from the old
“four achievable combinations” sentence. Set

\[
e_1=e_2=e_3=1,\quad
\rho _1=\rho _2=\frac15,\quad
p_1=p_2=0,\quad x'_a=f=\frac1{10}.
\]

Choose the first-stage value \(z_a=1\) and peel \(P_3\) through \(a\).
The post-peel value is \(0\), so its only \(e_2\)-box rounding is
\(g_a=0\). Hence

\[
\alpha=\frac9{10},\qquad
\beta=0,\qquad
\sigma=\frac9{10}.
\]

Here \(w=1/5\), \(\ell=0\), and
\[
I_2=[-1,4/5],
\]
so this fixed leaf has \(\sigma\notin I_2\). It is nevertheless safe:
\(g_a=h_a=0\), so neither \(P_1\) nor \(P_2\) uses the arc. This exact
state is formalized as `boundaryLeaf` in `TheoremF.lean`.

This example does not refute the abstract adjacent-pair arithmetic in
(F4). It refutes the stronger interpretation that both abstract
neighbors remain available after fixing the peel and its support
constraints.

## 8. B11: the exact conditional constrained-rounding corollary

The original corollary mixed a proved implication with an open
existence assertion. The exact proved result is the following.

**Corollary F′-CR (conditional reduction).** Suppose that for every
\(k=3\) instance and every fractional flow, the peel-and-round tree has
a leaf satisfying, on every arc \(a\),

\[
\begin{array}{ll}
a\in P_1\cap P_2
&\Longrightarrow \sigma_a\le e_2-w(a),\\[2mm]
a\notin P_2
&\Longrightarrow \sigma_a\ge\ell(a)-e_2.
\end{array}
\tag{CR}
\]

Then that leaf satisfies
\[
-d_1\le y_a-x_a\le d_1
\qquad\text{for every arc }a.
\tag{8.1}
\]
Consequently, if such a leaf exists for every fractional flow, then
Conjecture 1 holds for \(k=3\).

**Proof.** Fix an arc.

- If it had upper damage, (F1) would put it in \(P_1\cap P_2\) and
  would give \(\sigma_a>e_2-w(a)\), contradicting the first line of
  (CR).
- If it had lower damage, (F2) would put it outside \(P_2\) and would
  give \(\sigma_a<\ell(a)-e_2\), contradicting the second line of
  (CR).

Thus neither strict violation occurs, which is (8.1). The two
contradictions above apply to each arc independently, so every arc
satisfies (8.1) and the leaf is good. If the premise holds for every
fractional flow, selecting its supplied leaf gives the required
unsplittable routing. \(\square\)

There is also a stronger but more restrictive level-1 premise:

\[
\ell(a)-e_3\le\alpha_a\le e_3-w(a)
\qquad\text{for every arc }a.
\tag{8.2}
\]

Under (8.2), (F1) and (F2) rule out damage independently of all later
choices. The implication from (8.2) to a good leaf is formally verified
as `levelOne_constrained_rounding_reduction`.

## 9. What remains open

Corollary F′-CR does **not** prove that a globally compatible leaf
satisfying (CR) always exists. The per-arc choices in (F3)--(F4) are
coupled by flow conservation, path support, and the shared choices of
\(P_1,P_2,P_3\). Exact counterexamples already refute stronger
window-only universal systems recorded in the historical \(S^*\)
program.

Therefore:

- corrected Theorem F′ is proved and Lean-verified;
- the conditional B11 implication is proved and Lean-verified;
- universal coupled feasibility remains an open premise;
- no \(k=3\) resolution follows from this package.

## 10. Verification record

The Lean file proves, over every linear ordered field:

- all four upper membership cases;
- all four lower membership cases;
- the stronger lower nonmembership conclusion;
- the corrected window-sum and width inequalities;
- both exact level-1 direction characterizations;
- the abstract adjacent-\(e_2\)-grid lemma;
- the level-1 and mixed conditional reductions;
- exact counterexamples to the discarded arithmetic and boundary
  assertions.

The independent `Fraction` gate enumerates \(2{,}490{,}600\) small
rational leaf states. It checks 831 upper-damage states and 831
lower-damage states with zero failures, and it verifies all four
positive controls. Those finite counts are evidence only; the Lean
theorems are the all-parameter formal proofs.
