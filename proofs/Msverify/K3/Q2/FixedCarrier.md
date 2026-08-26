# Q2-09b — fixed-carrier path rounding

## 1. Status and scope

This note records a new reduction inside the open \(m=q=1\) Q2 branch.

> **Q2-09b (fixed-carrier rounding).** Fix an integral absorbed carrier
> \(N\). If the \(t_3\)-unit can be assigned *fractionally* inside \(N\)
> while covering every doubled mid arc, then it can be assigned as one
> integral \(s\)-to-\(t_3\) path with exactly the same requirements.

The proof below uses only integral bounded-flow rounding and unit-flow
decomposition on a finite DAG. Both directions have received a fresh
adversarial audit and are exactly formalized in
[`FixedCarrier.lean`](FixedCarrier.lean). Accordingly, Q2-09b is
**formally Lean-verified**.

Q2-09b does not prove Q2-09. It proves integrality of the red
\(t_3\)-flow only after the total carrier \(N\) has been fixed. The open
problem is still to choose a suitable integral \(N\), or to refute the
existence of one.

## 2. Exact statement

Use the notation of [`Proof.md`](Proof.md). Let

\[
  L(a)=\widetilde n_{\mathrm{lo}}(a)
\]

and let \(N:A\to\mathbb Z\) satisfy the ordinary absorbed-carrier
conditions

\[
\begin{aligned}
  &N(a)\ge0,\qquad N(a)\ge L(a) &&(a\in A),\\
  &N(a)\le1 &&(a\text{ thin}),\\
  &N(a)\le2 &&(a\text{ mid}),\\
  &\operatorname{div}N
    =3\mathbf1_s-\mathbf1_{t_1}-\mathbf1_{t_2}-\mathbf1_{t_3}.
\end{aligned}
\tag{2.1}
\]

For this fixed carrier define integral red-flow bounds

\[
 \lambda_N(a)=
 \begin{cases}
   \max\{N(a)-1,0\},&a\text{ mid},\\
   0,&a\text{ not mid},
 \end{cases}
\qquad
 u_N(a)=\min\{N(a),1\}.
\tag{2.2}
\]

Call \(N\) **fractionally \(t_3\)-labelable** if there is a real arc
function \(r:A\to\mathbb R\) such that

\[
\begin{aligned}
 \lambda_N(a)&\le r(a)\le u_N(a) &&(a\in A),\\
 \operatorname{div}r&=\mathbf1_s-\mathbf1_{t_3}.
\end{aligned}
\tag{2.3}
\]

Then:

> If \(N\) satisfies (2.1) and (2.3), there is a directed path
> \(P_3:s\to t_3\) such that
> \[
>   \mathbf1_{P_3}(a)\le N(a)
>   \quad\text{for every }a,
> \tag{2.4}
> \]
> and
> \[
>   N(a)\le1+\mathbf1_{P_3}(a)
>   \quad\text{for every mid arc }a.
> \tag{2.5}
> \]
> Hence \((N,P_3)\) is a `CarrierPathFeasible` witness.

Conversely, every `CarrierPathFeasible` pair \((N,P_3)\) makes \(N\)
fractionally \(t_3\)-labelable by taking
\(r=\mathbf1_{P_3}\). Thus, for a fixed carrier, fractional and integral
\(t_3\)-labelability are equivalent.

## 3. Proof

Assume (2.1) and let \(r\) satisfy (2.3). The lower and upper bounds in
(2.2) are integers. Since \(\lambda_N(a)\ge0\), the real flow \(r\) is
nonnegative.

Apply integral bounded-flow rounding to \(r\). Equivalently, apply the
floor/ceiling theorem to obtain \(z:A\to\mathbb Z\) with

\[
 \lfloor r(a)\rfloor\le z(a)\le\lceil r(a)\rceil
 \quad\text{and}\quad
 \operatorname{div}z=\mathbf1_s-\mathbf1_{t_3}.
\tag{3.1}
\]

Because the bounds in (2.3) are integral,

\[
 \lambda_N(a)\le r(a)
 \Longrightarrow
 \lambda_N(a)\le\lfloor r(a)\rfloor,
\tag{3.2}
\]

and

\[
 r(a)\le u_N(a)
 \Longrightarrow
 \lceil r(a)\rceil\le u_N(a).
\tag{3.3}
\]

Combining (3.1)--(3.3) gives

\[
 \lambda_N(a)\le z(a)\le u_N(a)
 \quad\text{for every }a.
\tag{3.4}
\]

In particular \(z\ge0\). It is an integral unit \(s\)-to-\(t_3\) flow.
The graph is a finite DAG, so it contains no nonzero circulation.
Integral unit-flow decomposition therefore gives one stored directed
path \(P_3:s\to t_3\) with

\[
 z=\mathbf1_{P_3}.
\tag{3.5}
\]

From \(z(a)\le u_N(a)\le N(a)\), (2.4) follows.

Now let \(a\) be mid. By (3.4),

\[
 \max\{N(a)-1,0\}\le z(a)=\mathbf1_{P_3}(a).
\tag{3.6}
\]

Since \(N(a)\ge0\), (3.6) implies

\[
 N(a)\le1+\mathbf1_{P_3}(a),
\]

which is (2.5). The lower bound, thin cap, nonnegativity, and absorbed
divergence required by `CarrierPathFeasible` are inherited from (2.1).
This proves the forward direction.

For the converse, suppose \((N,P_3)\) is `CarrierPathFeasible` and take
\(r=\mathbf1_{P_3}\). The path-support condition gives
\(r(a)\le N(a)\), and a path indicator is at most one, so
\(r(a)\le u_N(a)\). On a mid arc, the path-dependent cap
\(N(a)\le1+r(a)\) gives \(N(a)-1\le r(a)\); together with
\(r(a)\ge0\), this gives \(\lambda_N(a)\le r(a)\). The path divergence
is \(\mathbf1_s-\mathbf1_{t_3}\). Hence (2.3) holds.

## 4. What remains

Q2-09 is now equivalent to the following existence problem:

> Find an integral carrier \(N\) satisfying (2.1) whose red bounded-flow
> fiber (2.3) is nonempty.

CAP-M1 proves that at least one carrier satisfying (2.1) exists.
Q2-09b proves that every *fractionally labelable* such carrier is already
integrally labelable. Neither theorem shows that the two properties can
be achieved by the same \(N\).

One possible route is to prove that the projection onto \(N\) of the
joint real \((N,r)\) flow system contains an integer point whenever it
is nonempty. This is a box-integrality or integral-projection question,
not the already-proved integrality of each fixed-\(N\) fiber. The naive
combined constraint matrix is not totally unimodular: an explicit
minor of determinant \(2\) has been found. Therefore total
unimodularity cannot be asserted from the displayed matrix alone.

The projection now has an exact cut description in
[`FractionalProjection.md` §6](FractionalProjection.md#6-exact-integral-projection-reduction).
Its only genuine extra rows exclude a sole load-two mid exit across a
cut containing \(s,t_3\) but neither blue terminal. This identifies the
precise doubled-mid bridge obstruction, but does not prove the boxed
projection is integral. The combined projected cut function is not
submodular, so naive uncrossing is also invalid.

Concretely, on the ordered four-vertex DAG, take arcs
\[
 a_0=0\to1,\quad a_1=0\to2,\quad
 a_2=0\to3,\quad a_3=1\to2.
\]
In the block matrix with blue-incidence rows, red-incidence rows, and
coupling rows \(g_a+r_a\), select rows
\[
 B_g(0),\ B_g(1),\ B_r(0),\ B_r(2),\
 (g_{a_2}+r_{a_2}),\ (g_{a_3}+r_{a_3})
\]
and columns
\[
 g_{a_0},g_{a_2},g_{a_3},r_{a_1},r_{a_2},r_{a_3}.
\]
The resulting minor is
\[
\begin{pmatrix}
 1&1&0&0&0&0\\
-1&0&1&0&0&0\\
 0&0&0&1&1&0\\
 0&0&0&-1&0&-1\\
 0&1&0&0&1&0\\
 0&0&1&0&0&1
\end{pmatrix},
\qquad \det=-2.
\tag{4.1}
\]
This refutes only the direct TU argument; it does not refute
box-integrality or Q2.

Another natural selector is now known not to work universally. Minimize
the number of doubled mid arcs,
\[
 \Phi(N)=
 \sum_{a\ {\rm mid}}\max\{N(a)-1,0\},
\]
over CAP-M1 carriers. An exact positive-support instance has seven
\(\Phi\)-minimizers, six fractionally labelable and one not. Thus
Q2-09b cannot be completed by asserting that every minimum carrier has a
nonempty red fiber. The weaker existence of some labelable minimizer is
open. So is the sharper tie-break which, among \(\Phi\)-minimizers,
maximizes normalized commodity-three mass on carrier support plus that
mass again on doubled mid arcs. Its exact red-box-distance identity and
finite evidence are recorded in
[`../../../../research/K3/Q2/HANDOFF.md`](../../../../research/K3/Q2/HANDOFF.md#current-minimum-carrier-lead).
The order of those objectives is essential: another exact
positive-support instance has bad carriers among its global minimizers
of the full red-box distance, although all of its
\(\Phi\)-minimum carriers are labelable. This refutes the global
distance every-minimizer shortcut, not the lexicographic selector.
A further exact positive-support instance has a unique nonlabelable
carrier nearest to the normalized aggregate \(p_1+p_2+p_3\), while all
27 of its \(\Phi\)-minimum carriers label. Thus total-carrier proximity
does not replace the primary \(\Phi\) objective either.

The bounded SMT gate
[`../../../../research/K3/Q2/verification/q2_path_integrality_smt.py`](../../../../research/K3/Q2/verification/q2_path_integrality_smt.py)
tests an even more abstract fractional-to-integral labelled-path
implication. Its UNSAT runs are evidence only and do not prove the
projection theorem.

## 5. Formal verification

The Lean proof uses the two required certified ingredients:

- `exists_integral_floor_ceil_flow` in
  `Msverify.Shared.IntegralFlowDecomposition`;
- `exists_directedPath_eq_integerUnitFlow` in
  `Msverify.Shared.IntegralPathDecomposition`.

[`FixedCarrier.lean`](FixedCarrier.lean) defines `labelLower`,
`labelUpper`, and `FractionallyLabelable` using `RealBoxFlow`. Its main
declarations are:

- `fractionallyLabelable_to_carrierPath`, the rounding and path-extraction
  direction;
- `carrierPath_to_fractionallyLabelable`, the path-indicator converse;
- `fractionallyLabelable_iff_exists_carrierPath`, the exact fixed-carrier
  equivalence.

The formal theorem assumes an integral absorbed carrier with the lower
row, nonnegativity, thin cap one, mid cap two, and absorbed divergence,
encoded by `SimultaneousCappedCarrier`. The proof derives the endpoint
balance sum, retains both integer box bounds through floor/ceiling
rounding, proves nonnegativity of the rounded flow, and invokes the DAG
unit-flow decomposition. No axiom, `sorry`, `admit`, or open-obligation
marker is used.

The audit also confirms the non-implication that remains essential:
the theorem assumes the fixed carrier's fractional fiber is nonempty.
It neither constructs such a carrier nor proves integral projection of
the joint \((N,r)\) system. Q2-09 therefore remains open.
