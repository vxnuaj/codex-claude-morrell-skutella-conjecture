# Q2-01–Q2-04: exact reformulation, relief calculus, and cut bounds

## 1. Scope and verdict

Let \(G=(V,A)\) be the finite directed multigraph of a three-commodity
single-source instance. The source is \(s\), the terminals are
\(t_1,t_2,t_3\), and the fixed fractional commodity flows are
\(x^1,x^2,x^3\). Assume the fixed path decompositions required by the
certified carrier layer. Throughout this note,

\[
 m=\left\lfloor \frac{d_2}{d_3}\right\rfloor=1,
 \qquad
 q=\left\lfloor \frac{d_1}{c}\right\rfloor=1,
 \qquad c=d_3.
\tag{1.1}
\]

Write

\[
 L(a):=\widetilde n_{\mathrm{lo}}(a)
 =\left\lceil
 \frac{\max\{0,x'_a+\ell_a-c\}}{c}
 \right\rceil .
\tag{1.2}
\]

An arc is **thin** when \(x_a<d_3\), **mid** when
\(d_3\le x_a<d_2\), and **fat** when \(x_a\ge d_2\).

The four audited results are:

| ID | Exact result | Verdict |
|---|---|---|
| Q2-01 | The original fixed-path carrier system is equivalent, by \(\nu=\widetilde n-\mathbf1_\pi\), to the displayed residual system. | Formally Lean-verified |
| Q2-02 | For a fixed path, residual feasibility is equivalent to the relief inequality on **every** finite-cap cut. | Formally Lean-verified |
| Q2-03 | Every finite-cap cut with positive baseline deficit has a lower-positive entering arc. | Formally Lean-verified |
| Q2-04 | Every finite-cap cut satisfies the stated CAP-M1 deficit bound. | Formally Lean-verified |

These results do not choose one path satisfying all cuts. That
simultaneous selection statement is Q2-09 and remains open.

## 2. Supplies and path notation

At \(q=1\), the absorbed carrier supply and residual supply are

\[
 \widetilde b
 =3\mathbf1_s-\mathbf1_{t_1}-\mathbf1_{t_2}-\mathbf1_{t_3},
\qquad
 b=2\mathbf1_s-\mathbf1_{t_1}-\mathbf1_{t_2}.
\tag{2.1}
\]

For an \(s\)-to-\(t_3\) directed path \(\pi\), let
\(p(a)=\mathbf1_\pi(a)\). Since the stored path is simple,
\(p(a)\in\{0,1\}\), and

\[
 \operatorname{div}p=\mathbf1_s-\mathbf1_{t_3}.
\tag{2.2}
\]

Consequently,

\[
 \widetilde b-(\mathbf1_s-\mathbf1_{t_3})=b.
\tag{2.3}
\]

## 3. Q2-01: the exact \((\nu,\pi)\) reformulation

### 3.1 Original fixed-path system

For a fixed path \(\pi\), an integral arc function
\(\widetilde n:A\to\mathbb Z\) is an original PC2 carrier-path witness
when all of the following hold:

\[
\begin{aligned}
 &0\le \widetilde n(a), \qquad
 L(a)\le\widetilde n(a), \qquad
 p(a)\le\widetilde n(a),                                      &&(a\in A),\\
 &\widetilde n(a)\le1,                                        &&(a\text{ thin}),\\
 &\widetilde n(a)\le1+p(a),                                   &&(a\text{ mid}),\\
 &\operatorname{div}\widetilde n=\widetilde b. &&
\end{aligned}
\tag{3.1}
\]

The path-dependent mid cap in (3.1) is exactly the usual PC2 wording.
Indeed,

\[
 \bigl[\widetilde n(a)\le1+p(a)\text{ on every mid arc}\bigr]
\tag{3.2}
\]

is equivalent to the conjunction

\[
 \widetilde n(a)\le2\text{ on every mid arc},
\qquad
 \widetilde n(a)=2\Longrightarrow p(a)=1.
\tag{3.3}
\]

For (3.2) \(\Rightarrow\) (3.3), use \(p(a)\le1\). Conversely, if
\(p(a)=1\), the cap two in (3.3) gives (3.2). If \(p(a)=0\), an integer
violating \(\widetilde n(a)\le1\) would equal \(2\), and the coverage
condition in (3.3) would force \(p(a)=1\), a contradiction.

Thus (3.1) says precisely: a CAP-M1 carrier, a path contained in its
support, and that path traversing every mid arc on which the chosen
carrier has value two.

### 3.2 Residual system

Define

\[
 \nu(a):=\widetilde n(a)-p(a).
\tag{3.4}
\]

The transformed lower bound is

\[
 L_\pi(a):=\max\{L(a)-p(a),0\},
\tag{3.5}
\]

and the transformed upper bound is

\[
 U_\pi(a)=
 \begin{cases}
 1-p(a),&a\text{ thin},\\
 1,&a\text{ mid},\\
 +\infty,&a\text{ fat}.
 \end{cases}
\tag{3.6}
\]

The exact residual system is

\[
 L_\pi(a)\le\nu(a)\le U_\pi(a),
\qquad
 \operatorname{div}\nu=b.
\tag{3.7}
\]

Here the lower bound already implies \(\nu\ge0\).

### 3.3 Proof of equivalence

Assume (3.1) and set \(\nu=\widetilde n-p\).

The support condition \(p\le\widetilde n\) gives \(\nu\ge0\), while
\(L\le\widetilde n\) gives

\[
 L-p\le\widetilde n-p=\nu.
\]

Together these yield \(L_\pi\le\nu\). On a thin arc,
\(\widetilde n\le1\) gives \(\nu\le1-p\). On a mid arc,
\(\widetilde n\le1+p\) gives \(\nu\le1\). Fat arcs have no finite upper
bound. Finally, (2.2)–(2.3) give

\[
 \operatorname{div}\nu
 =\operatorname{div}\widetilde n-\operatorname{div}p
 =\widetilde b-(\mathbf1_s-\mathbf1_{t_3})=b.
\]

Conversely, assume (3.7) and set
\(\widetilde n=\nu+p\). Since \(L-p\le L_\pi\le\nu\), one has
\(L\le\nu+p=\widetilde n\). Also \(\nu\ge0\) gives
\(p\le\widetilde n\). The thin and mid upper bounds in (3.6) give the
two caps in (3.1), and (2.3) gives the absorbed divergence.

Both substitutions are literal pointwise inverses. This proves Q2-01.

## 4. Q2-02: the fixed-path relief calculus

### 4.1 Local validity of the residual box

Gale–Hoffman requires compatible lower and upper bounds. This is not
silently assumed.

The certified window inequalities give

\[
 L(a)=0\quad(a\text{ thin}),
\qquad
 L(a)\le1\quad(a\text{ mid}).
\tag{4.1}
\]

For the first assertion, thinness gives \(x_a<d_3=c\), while
\(x'_a+\ell_a\le x_a\). Hence the numerator in (1.2) has nonpositive
positive part. For the second, whenever \(L(a)\ne0\), the strict lower
support estimate gives

\[
 L(a)<\frac{x_a}{c}.
\]

A mid arc has \(x_a<d_2<2c\), so the integer \(L(a)\) is below \(2\).

If a thin path arc has \(p(a)=1\), (4.1) gives
\(L_\pi(a)=0=U_\pi(a)\). If it is not used, the bounds are \(0\le1\).
On a mid arc, \(L(a)\le1\) implies \(L_\pi(a)\le1=U_\pi(a)\) for either
value of \(p(a)\). Thus the residual box is valid for every fixed path;
no extra local-compatibility hypothesis is missing.

### 4.2 Cut quantities

For \(S\subseteq V\), put

\[
 B(S):=\sum_{v\in S}b(v),
\quad
 k_t(S):=\#\{a\in\delta^+(S):a\text{ thin}\},
\quad
 k_m(S):=\#\{a\in\delta^+(S):a\text{ mid}\}.
\tag{4.2}
\]

The baseline deficit is

\[
 v_0(S):=
 B(S)+\sum_{a\in\delta^-(S)}L(a)-k_t(S)-k_m(S).
\tag{4.3}
\]

A cut is **finite-cap** precisely when every exit has load below
\(d_2\), equivalently every exit is thin or mid. A fat exit has
\(+\infty\) residual upper capacity and makes its Hoffman inequality
automatic.

For a fixed path define

\[
\begin{aligned}
 E_\pi(S)
 &:=
 \sum_{a\in\delta^-(S)}
   \mathbf1[L(a)\ge1]\,p(a),\\
 T_\pi(S)
 &:=
 \sum_{a\in\delta^+(S)}
   \mathbf1[a\text{ thin}]\,p(a),\\
 R_\pi(S)&:=E_\pi(S)-T_\pi(S).
\end{aligned}
\tag{4.4}
\]

Here \(E_\pi(S)\) counts lower-positive entries actually used by the
path; the existence of a lower-positive entry alone does not make it
path-usable.

### 4.3 The two exact sum identities

Since \(L(a)\ge0\) and \(p(a)\in\{0,1\}\),

\[
 \max\{L(a)-p(a),0\}
 =
 L(a)-\mathbf1[L(a)\ge1]p(a).
\tag{4.5}
\]

Summing (4.5) on the entering cut gives

\[
 \sum_{\delta^-(S)}L_\pi
 =
 \sum_{\delta^-(S)}L-E_\pi(S).
\tag{4.6}
\]

On a finite-cap cut, the residual upper capacity of each exit is one,
except that a thin exit used by the path loses one unit. Hence

\[
 \sum_{\delta^+(S)}U_\pi
 =
 k_t(S)+k_m(S)-T_\pi(S).
\tag{4.7}
\]

### 4.4 Gale–Hoffman equivalence

For a finite-cap cut, the fixed-path Gale–Hoffman inequality is

\[
 B(S)+\sum_{\delta^-(S)}L_\pi
 \le
 \sum_{\delta^+(S)}U_\pi.
\tag{4.8}
\]

Substitution of (4.6)–(4.7) into (4.8) gives exactly

\[
 v_0(S)\le E_\pi(S)-T_\pi(S)=R_\pi(S).
\tag{4.9}
\]

The integral Gale–Hoffman theorem applies because the residual bounds
are valid and \(\sum_v b(v)=0\). Therefore, for every fixed path
\(\pi\),

\[
\exists\nu\text{ satisfying (3.7)}
\quad\Longleftrightarrow\quad
\forall S\text{ finite-cap},\ v_0(S)\le R_\pi(S).
\tag{4.10}
\]

Combining (4.10) with Q2-01 yields

\[
\mathrm{PC2}
\quad\Longleftrightarrow\quad
\exists\,s\text{-to-}t_3\text{ path }\pi\
\forall S\text{ finite-cap},\ v_0(S)\le R_\pi(S).
\tag{4.11}
\]

The universal quantifier in (4.11) is over **all** finite-cap cuts.
The legacy shorthand “relieve every bad cut” is safe only if “bad” means
a cut violating (4.9) for the fixed path. This audit does not assert that
checking only baseline-positive cuts \(v_0(S)>0\) is sufficient.

This proves Q2-02.

## 5. Q2-03: baseline-positive cuts have a lower-positive entry

### 5.1 Exact theorem

For every finite-cap \(S\),

\[
 v_0(S)>0
 \quad\Longrightarrow\quad
 \exists a\in\delta^-(S)\text{ with }L(a)\ge1.
\tag{5.1}
\]

This theorem does not say that one common \(s\)-to-\(t_3\) path can use
the displayed entry.

### 5.2 Reduction under the contrary assumption

Suppose every entering lower count is zero. Let
\[
 k:=k_t(S)+k_m(S)=|\delta^+(S)|.
\]
Then
\[
 v_0(S)=B(S)-k.
\tag{5.2}
\]

At \(q=1\),
\[
 B(S)=
 2\mathbf1[s\in S]
 -\mathbf1[t_1\in S]
 -\mathbf1[t_2\in S].
\tag{5.3}
\]

The placement of \(t_3\) does not occur in (5.3), but it is still
enumerated explicitly below.

### 5.3 Complete placement table

In the final column, “none” means that no nonnegative integer \(k\)
satisfies \(B(S)-k>0\).

| \(s\in S\) | \(t_1\in S\) | \(t_2\in S\) | \(t_3\in S\) | \(B(S)\) | Values of \(k\) allowed by \(v_0>0\) | Resolution |
|---:|---:|---:|---:|---:|---|---|
| 0 | 0 | 0 | 0 | 0 | none | Arithmetic contradiction |
| 0 | 0 | 0 | 1 | 0 | none | Arithmetic contradiction |
| 0 | 0 | 1 | 0 | \(-1\) | none | Arithmetic contradiction |
| 0 | 0 | 1 | 1 | \(-1\) | none | Arithmetic contradiction |
| 0 | 1 | 0 | 0 | \(-1\) | none | Arithmetic contradiction |
| 0 | 1 | 0 | 1 | \(-1\) | none | Arithmetic contradiction |
| 0 | 1 | 1 | 0 | \(-2\) | none | Arithmetic contradiction |
| 0 | 1 | 1 | 1 | \(-2\) | none | Arithmetic contradiction |
| 1 | 0 | 0 | 0 | 2 | \(0,1\) | Both \(t_1,t_2\) are outside; treated below |
| 1 | 0 | 0 | 1 | 2 | \(0,1\) | Both \(t_1,t_2\) are outside; treated below |
| 1 | 0 | 1 | 0 | 1 | \(0\) | \(t_1\) is outside, so an exit exists |
| 1 | 0 | 1 | 1 | 1 | \(0\) | \(t_1\) is outside, so an exit exists |
| 1 | 1 | 0 | 0 | 1 | \(0\) | \(t_2\) is outside, so an exit exists |
| 1 | 1 | 0 | 1 | 1 | \(0\) | \(t_2\) is outside, so an exit exists |
| 1 | 1 | 1 | 0 | 0 | none | Arithmetic contradiction |
| 1 | 1 | 1 | 1 | 0 | none | Arithmetic contradiction |

It remains to eliminate the six non-arithmetic rows.

If exactly one of \(t_1,t_2\) is outside, its positive fractional demand
must cross \(\delta^+(S)\). Therefore the outgoing cut is nonempty,
contradicting the forced value \(k=0\).

If both \(t_1,t_2\) are outside, the same conservation argument rules out
\(k=0\). If \(k=1\), let \(a\) be the unique exit. The unique-exit bridge
identity gives

\[
 x_a
 =
 \sum_{i:t_i\notin S}d_i
 +x(\delta^-(S))
 \ge d_1+d_2>d_2.
\tag{5.4}
\]

Thus \(a\) is fat, contradicting the finite-cap hypothesis. Every row is
closed, proving (5.1).

## 6. Q2-04: the finite-cap per-cut deficit bound

CAP-M1 is already fully graph-level Lean-verified. At \(m=q=1\), its
absorbed carrier has lower bound \(L\), upper capacity one on thin arcs,
upper capacity two on mid arcs, and no finite upper bound on fat arcs.
Therefore every finite-cap cut satisfies

\[
 \widetilde b(S)+L(\delta^-(S))
 \le k_t(S)+2k_m(S).
\tag{6.1}
\]

The two supplies satisfy

\[
 b(S)
 =
 \widetilde b(S)
 -\mathbf1[s\in S]
 +\mathbf1[t_3\in S].
\tag{6.2}
\]

Using (4.3), (6.1), and (6.2),

\[
\begin{aligned}
v_0(S)
&=\widetilde b(S)-\mathbf1[s\in S]+\mathbf1[t_3\in S]
  +L(\delta^-(S))-k_t(S)-k_m(S)\\
&\le
k_m(S)+\mathbf1[t_3\in S]-\mathbf1[s\in S].
\end{aligned}
\tag{6.3}
\]

This proves Q2-04. The finite-cap qualifier is essential: the exact
`nu3-ferry` certificate has a fat-exit cut violating the unrestricted
version. That refutation remains documented in
[`DeficitBounds.md`](DeficitBounds.md).

## 7. Adversarial audit

The following failure modes were checked explicitly.

1. **Bounds validity was not inferred from cut inequalities.** It was
   proved locally from \(L=0\) on thin arcs and \(L\le1\) on mid arcs.
2. **Fat exits were not assigned a finite capacity.** They make the
   extended Hoffman cut automatic.
3. **Path entries and reachable/usable entries were not conflated.**
   \(E_\pi(S)\) counts only lower-positive entries actually used by the
   fixed path.
4. **Thin path exits were charged.** Omitting \(T_\pi(S)\) changes the
   theorem.
5. **All source and terminal placements were checked.** The sixteen
   Q2-03 rows are both displayed above and case-split in Lean.
6. **Q2-04 uses the actual graph-level CAP-M1 theorem.** It no longer has
   a paper-only antecedent.
7. **All finite-cap cuts remain quantified in Q2-02.** No unsupported
   reduction to the subset \(v_0(S)>0\) is used.

The exact UV gate
[`../../../../research/K3/Q2/verification/q2_foundation_exact.py`](../../../../research/K3/Q2/verification/q2_foundation_exact.py)
checks the sixteen placement rows, the pointwise change-of-variable
identities, 32,400 Q2-04 integer cases, and every fixed-path/cut pair of
the `nu3-ferry` instance. These finite checks are computational evidence,
not the general proof.

## 8. Lean correspondence

The complete formalization is
[`Foundation.lean`](Foundation.lean). Its main declarations are:

| ID | Lean declarations |
|---|---|
| Q2-01 | `mid_path_cap_iff_cap_two_and_covers`; `carrierPath_to_residual`; `residual_to_carrierPath`; `carrierPath_exists_iff_residual_exists` |
| Q2-02 | `residualBoundsValid`; `residualLower_inCut_sum`; `residualUpper_outCut_sum`; `fixedCut_hoffman_iff_relief`; `hoffman_iff_all_finite_relief`; `residual_exists_iff_all_finite_relief`; `pc2_iff_exists_relief_path` |
| Q2-03 | `no_entry_bad_placement_table`; `bad_finiteCap_has_positive_lower_entry` |
| Q2-04 | `lowerSupply_sum_eq_absorbed`; `finiteCap_deficit_bound_graph` |

The file contains no `axiom`, `opaque`, `sorry`, `admit`, or
`native_decide`.
