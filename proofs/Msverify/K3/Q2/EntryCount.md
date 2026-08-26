# ENTRY-COUNT and shifted residual feasibility

## 1. Scope and status

This note proves one auxiliary theorem in the open \(m=q=1\) branch of
Q2. It is an all-finite-DAG theorem, not a finite computation.

> **ENTRY-COUNT.** For every finite-cap cut \(S\), the baseline deficit
> \(v_0(S)\) is at most the number of lower-positive arcs entering
> \(S\).

Equivalently, after lowering every positive hard lower bound by one,
the resulting path-independent two-unit residual transshipment is
feasible. Both statements are formally verified in
[`EntryCount.lean`](EntryCount.lean).

This does **not** prove Q2-09. Q2 must choose that residual flow jointly
with one \(s\)-to-\(t_3\) path. Section 6 states the remaining
obstruction exactly.

## 2. Notation

Fix a valid three-commodity fractional flow \(x\) on a finite DAG in
the open regime

\[
  m=q=1,\qquad
  d_1=c+\rho _1,\quad
  d_2=c+\rho _2,\quad
  d_3=c,
\]

where

\[
  0<\rho _2\le \rho _1<c.
\tag{2.1}
\]

For an arc \(a\), write \(x_a=x^1_a+x^2_a+x^3_a\), and let

\[
  L(a)=\widetilde n_{\rm lo}(a)
  =\max\!\left\{0,
    \left\lceil\frac{x'_a+\ell_a-c}{c}\right\rceil\right\}.
\tag{2.2}
\]

Define the shifted lower bound

\[
  M(a)=(L(a)-1)^+.
\tag{2.3}
\]

For \(S\subseteq V\), put

\[
  E(S)=
  \left|\{a\in\delta^-(S):L(a)\ge1\}\right|.
\tag{2.4}
\]

The residual supply is

\[
  b=2\mathbf 1_s-\mathbf 1_{t_1}-\mathbf 1_{t_2}.
\tag{2.5}
\]

If \(S\) is finite-cap, every arc in \(\delta^+(S)\) is thin or mid.
Writing \(k(S)=|\delta^+(S)|\), the baseline deficit is therefore

\[
  v_0(S)=b(S)+L(\delta^-(S))-k(S).
\tag{2.6}
\]

The pointwise identity

\[
  M(a)=L(a)-\mathbf 1[L(a)\ge1]
\tag{2.7}
\]

gives

\[
  M(\delta^-(S))=L(\delta^-(S))-E(S).
\tag{2.8}
\]

## 3. The pointwise load inequality

We first prove

\[
  d_1M(a)\le x_a
  \qquad\text{for every arc }a.
\tag{3.1}
\]

The established \(q=1\) target bound gives \(L(a)\le3\). If
\(L(a)=0\) or \(L(a)=1\), then \(M(a)=0\), so (3.1) follows from
\(x_a\ge0\).

Suppose \(L(a)=2\). The strict lower-support inequality gives

\[
  2<\frac{x_a}{c},
\]

and hence \(x_a>2c\). By \(\rho _1<c\),

\[
  d_1M(a)=d_1=c+\rho _1<2c<x_a.
\]

Suppose \(L(a)=3\). Lower support now gives

\[
  3c<x'_a+\ell_a.
\tag{3.2}
\]

At \(q=1\), the exact window identity is

\[
  x'_a+\ell_a=\max\{x'_a,x_a-\rho _1\}.
\tag{3.3}
\]

The normalized commodity bounds imply \(x'_a\le3c\). Consequently,
(3.2)--(3.3) force the second branch:

\[
  x_a-\rho _1>3c.
\]

Therefore

\[
  x_a>3c+\rho _1
      >2c+2\rho _1
      =2d_1
      =d_1M(a),
\tag{3.4}
\]

where the middle strict inequality is again \(\rho _1<c\). This
proves (3.1) in every possible case.

## 4. The complete placement inequality

Let the aggregate-flow balance of \(S\) be

\[
  D(S)=(d_1+d_2+d_3)\mathbf 1[s\in S]
       -d_1\mathbf 1[t_1\in S]
       -d_2\mathbf 1[t_2\in S]
       -d_3\mathbf 1[t_3\in S].
\tag{4.1}
\]

We need the strict inequality

\[
  b(S)-\frac{D(S)}{d_1}<1.
\tag{4.2}
\]

Since \(d_1>0\), (4.2) is equivalent to

\[
  d_1b(S)-D(S)<d_1.
\tag{4.3}
\]

Let \(\sigma,\tau_1,\tau_2,\tau_3\in\{0,1\}\) be the membership
indicators of \(s,t_1,t_2,t_3\). Direct substitution gives

\[
\begin{aligned}
 d_1b(S)-D(S)
 &= (d_1-d_2-d_3)\sigma +(d_2-d_1)\tau_2+d_3\tau_3\\
 &= (\rho _1-\rho _2-c)\sigma
    +(\rho _2-\rho _1)\tau_2+c\tau_3.
\end{aligned}
\tag{4.4}
\]

The \(\tau_1\) coefficient is zero. The following table covers both
values of \(\tau_1\) in every row, and hence all sixteen
source/terminal placements.

| \(\sigma\) | \(\tau_1\) | \(\tau_2\) | \(\tau_3\) | \(d_1b(S)-D(S)\) | Why it is \(<d_1=c+\rho _1\) |
|---:|:---:|---:|---:|---:|---|
| 0 | 0 or 1 | 0 | 0 | \(0\) | \(d_1>0\) |
| 0 | 0 or 1 | 0 | 1 | \(c\) | \(\rho _1>0\) |
| 0 | 0 or 1 | 1 | 0 | \(\rho _2-\rho _1\) | \(\rho _2\le\rho _1\), \(d_1>0\) |
| 0 | 0 or 1 | 1 | 1 | \(c+\rho _2-\rho _1\) | \(\rho _2\le\rho _1\), \(\rho _1>0\) |
| 1 | 0 or 1 | 0 | 0 | \(\rho _1-\rho _2-c\) | \(-\rho _2<2c\) |
| 1 | 0 or 1 | 0 | 1 | \(\rho _1-\rho _2\) | \(-\rho _2<c\) |
| 1 | 0 or 1 | 1 | 0 | \(-c\) | \(d_1>0\) |
| 1 | 0 or 1 | 1 | 1 | \(0\) | \(d_1>0\) |

Thus (4.2) holds for every placement. The Lean proof expands all four
membership conditionals and discharges the resulting sixteen cases.

## 5. ENTRY-COUNT and the residual flow

Let \(S\) be finite-cap and \(k=|\delta^+(S)|\). Summing (3.1) over
the entering cut gives

\[
  d_1M(\delta^-(S))\le x(\delta^-(S)).
\tag{5.1}
\]

Every exit has \(x_a<d_2\le d_1\), so

\[
  x(\delta^+(S))\le kd_1.
\tag{5.2}
\]

Aggregate-flow conservation and (4.1) give

\[
  x(\delta^-(S))=x(\delta^+(S))-D(S).
\tag{5.3}
\]

Combining (5.1)--(5.3),

\[
  M(\delta^-(S))
  \le k-\frac{D(S)}{d_1}.
\tag{5.4}
\]

Add \(b(S)\) and apply the strict placement inequality (4.2):

\[
  b(S)+M(\delta^-(S))<k+1.
\tag{5.5}
\]

The left side and \(k\) are integers, so

\[
  b(S)+M(\delta^-(S))\le k.
\tag{5.6}
\]

Using (2.6) and (2.8),

\[
\begin{aligned}
v_0(S)
 &=b(S)+M(\delta^-(S))+E(S)-k\\
 &\le E(S).
\end{aligned}
\tag{5.7}
\]

This is ENTRY-COUNT.

There is also a path-independent transshipment consequence. Give every
thin or mid arc upper capacity \(1\), every fat arc upper capacity
\(+\infty\), lower bound \(M(a)\), and supply \(b\). On a cut with a
fat exit, the extended Hoffman upper sum is infinite. On a finite-cap
cut, (5.6) is exactly the Hoffman inequality. The pointwise lower and
upper bounds are valid by (3.1) and the established thin/mid cap
algebra. Gale--Hoffman therefore yields an integral flow \(\nu\) such
that

\[
\begin{aligned}
 \operatorname{div}\nu
   &=2\mathbf1_s-\mathbf1_{t_1}-\mathbf1_{t_2},\\
 \nu(a)&\ge(L(a)-1)^+,\\
 \nu(a)&\le1
   &&\text{on every thin or mid arc}.
\end{aligned}
\tag{5.8}
\]

The exact Lean declarations are:

- `baselineDeficit_le_positiveEntries`;
- `shiftedResidual_cut`;
- `shiftedResidual_boundsValid`;
- `shiftedResidual_exists`.

## 6. Exact remaining Q2-09 obstruction

The flow \(\nu\) in (5.8) is selected without an \(s\)-to-\(t_3\)
path. Q2-09 requires a pair \((\nu,P_3)\) satisfying the stronger
path-dependent residual box

\[
  \nu(a)\ge \max\{L(a)-\mathbf1[a\in P_3],0\},
\tag{6.1}
\]

and, on thin arcs,

\[
  \nu(a)\le1-\mathbf1[a\in P_3].
\tag{6.2}
\]

Thus \(P_3\) must simultaneously:

1. traverse every arc on which \(\nu(a)<L(a)\); and
2. avoid every thin arc on which \(\nu(a)=1\).

ENTRY-COUNT proves that at least one path-independent \(\nu\) exists.
It does not prove that any such \(\nu\) admits a path with both
properties, nor that \(\nu\) can be chosen to make one exist. In fact,
the exact deficit-three positive control has twenty residual path pairs
satisfying (5.8), eight of which admit no completing \(P_3\). One such
residual leaves two forced arcs branching from the same tail, so no
directed path can cover both. The exact checker is
[`../../../../research/K3/Q2/verification/pc2_residual_completion.py`](../../../../research/K3/Q2/verification/pc2_residual_completion.py).
Unrestricted Q2 remains feasible on that instance. Thus the computation
refutes only arbitrary residual completion and confirms that the
residual must be selected jointly with the path.

Even minimizing the number of forced arcs is not, by itself, a valid
selector. An exact five-vertex rational flow has exactly two shifted
residuals. Both force one arc, so both minimize forced-arc cardinality;
one is completable and the other is not. The same checker verifies this
second obstruction and again retains an unrestricted Q2 witness.
Therefore any optimization proof needs a path-sensitive objective or a
proved tie-breaking rule, not merely minimum cardinality.

The later fixed-carrier reduction
[`FixedCarrier.md`](FixedCarrier.md) proves on paper that a fixed
integral carrier needs only a *fractional* feasible \(t_3\)-unit: integer
bounded-flow rounding then produces the path. Both directions are
adversarially audited and Lean-verified in
[`FixedCarrier.lean`](FixedCarrier.lean). The reduction still does not
supply the jointly selected carrier.

## 7. Formal verification boundary

Run:

```sh
cd proofs
lake env lean Msverify/K3/Q2/EntryCount.lean
```

The file compiles without axioms, `sorry`, or placeholders. It checks:

- the exact shift identity (2.7);
- the pointwise case split in Section 3;
- all sixteen placements in Section 4;
- the graph-level cut identities in Section 5;
- the extended Hoffman cut condition and integral residual existence.

No computation is used in this proof. No statement in this note
asserts Q2-09, Q2-10, Q2-11, \(k=3\), or Conjecture 1.
