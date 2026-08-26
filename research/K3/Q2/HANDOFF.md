# Q2-09 handoff

Last updated: 2026-08-10  
Branch: `repo-reorganization`  
Worktree: `/Users/vxuaj/Documents/code/math-llm-migration`  
Current committed base: `289310d948b558a85d5cb63d3ad746202e0b200a`

## 1. Goal and current verdict

The active goal is:

> Resolve Q2-09 falsify-first: prove or refute the exact multi-relief
> path theorem. If it is proved, adversarially audit and Lean-formalize
> Q2-10 and Q2-11, completing joint selection for \(m=q=1\). Update the
> review and dependency records while preserving every gap and
> counterexample.

Q2-09 is **open**. No exact counterexample has been found, and no
all-finite-DAG proof has been completed. Q2-10 and Q2-11 must not be
promoted.

The current mathematical checkpoint is:

- Q2-01--Q2-04 are rigorous and graph-level Lean-verified.
- Q2-09a (ENTRY-COUNT plus a path-independent shifted residual) is
  rigorous and graph-level Lean-verified.
- Q2-09b (fixed-carrier fractional labelability rounds to one path) is
  adversarially audited and graph-level Lean-verified in
  [`../../../proofs/Msverify/K3/Q2/FixedCarrier.md`](../../../proofs/Msverify/K3/Q2/FixedCarrier.md)
  and
  [`../../../proofs/Msverify/K3/Q2/FixedCarrier.lean`](../../../proofs/Msverify/K3/Q2/FixedCarrier.lean).
- The exact lower-window implications
  \(cL-x'<\rho _2p_2-\rho _1(1-p_1)
  \le\rho _1(p_1+p_2-1)\) on every lower-deficient arc are
  paper-proved and graph-level Lean-verified in
  [`../../../proofs/Msverify/K3/Q2/FractionalProjection.md`](../../../proofs/Msverify/K3/Q2/FractionalProjection.md)
  and
  [`../../../proofs/Msverify/K3/Q2/FractionalProjection.lean`](../../../proofs/Msverify/K3/Q2/FractionalProjection.lean).
  Deficient arcs have blue mass greater than one, positive support in
  both blue commodities, and are pairwise comparable by directed
  precedence. The witnessing commodity/path may depend on the pair; no
  common path is proved.
- The abstract integral-projection side has an exact cut reduction: the
  only genuine projected rows exclude a sole load-two mid exit across a
  cut containing \(s,t_3\) but neither blue terminal. This identifies
  the obstruction but does not prove boxed integrality. The combined
  cut function is not submodular.
- The remaining problem is the joint choice of an integral carrier and
  a nonempty fractional \(t_3\)-labeling fiber.
- Exact positive controls now refute completing an arbitrary Q2-09a
  residual and using forced-arc cardinality with arbitrary tie-breaking.
  Both controls retain unrestricted Q2 witnesses.
- A six-vertex exact Q2-feasible control forces all three labels to move
  from their original \(9/10\)-weighted branch, refuting any proof
  architecture that freezes even one normalized marginal.
- A positive-support exact control also refutes the claim that every
  CAP-M1 carrier minimizing doubled mid arcs is labelable. The weaker
  existence claim and the red-box-overlap tie-break described below
  remain open.

This closes only an integrality step inside Q2. It does not prove
\(m=q=1\), \(k=3\), or Conjecture 1.

## 2. Read order

Read these files in order:

1. this handoff;
2. [`README.md`](README.md);
3. [`../../../proofs/Msverify/K3/Q2/Proof.md`](../../../proofs/Msverify/K3/Q2/Proof.md)
   for Q2-01--Q2-04;
4. [`../../../proofs/Msverify/K3/Q2/EntryCount.md`](../../../proofs/Msverify/K3/Q2/EntryCount.md)
   for Q2-09a and the exact joint obstruction;
5. [`../../../proofs/Msverify/K3/Q2/FixedCarrier.md`](../../../proofs/Msverify/K3/Q2/FixedCarrier.md)
   for Q2-09b;
6. [`../../../proofs/Msverify/K3/Q2/FractionalProjection.md`](../../../proofs/Msverify/K3/Q2/FractionalProjection.md)
   for the certified deficit/order lemmas, the exact dual target, and
   the integral cut-projection reduction;
7. [`verification/README.md`](verification/README.md) and
   [`certificates/README.md`](certificates/README.md);
8. [`../../../REVIEW.md`](../../../REVIEW.md), then
   [`../../../docs/ROADMAP.md`](../../../docs/ROADMAP.md) and
   [`../../../docs/DEPENDENCIES.md`](../../../docs/DEPENDENCIES.md).

The repository-wide mathematical research policy in `CLAUDE.md` is
mandatory. In particular, finite search is evidence, every altered
hypothesis invalidates downstream use until rechecked, and no statement
is “proved” merely because a solver returns UNSAT on bounded instances.

## 3. Exact Q2-09 statement

Fix the open regime \(m=q=1\). Let

\[
 L(a)=\widetilde n_{\mathrm{lo}}(a).
\]

Q2-09 asks for an integral absorbed carrier
\(N:A\to\mathbb Z_{\ge0}\) and one directed path
\(P_3:s\to t_3\) such that

\[
\begin{aligned}
 L(a)&\le N(a),\\
 \mathbf1_{P_3}(a)&\le N(a),\\
 N(a)&\le1 &&(a\text{ thin}),\\
 N(a)&\le1+\mathbf1_{P_3}(a) &&(a\text{ mid}),\\
 \operatorname{div}N
   &=3\mathbf1_s-\mathbf1_{t_1}-\mathbf1_{t_2}-\mathbf1_{t_3}.
\end{aligned}
\tag{3.1}
\]

Equivalently, with
\(\nu=N-\mathbf1_{P_3}\), one needs

\[
\begin{aligned}
 \operatorname{div}\nu
   &=2\mathbf1_s-\mathbf1_{t_1}-\mathbf1_{t_2},\\
 \nu(a)&\ge\max\{L(a)-\mathbf1_{P_3}(a),0\},\\
 \nu(a)&\le1-\mathbf1_{P_3}(a) &&(a\text{ thin}),\\
 \nu(a)&\le1 &&(a\text{ mid}).
\end{aligned}
\tag{3.2}
\]

The all-cut form is

\[
 v_0(S)\le
 R_{P_3}(S)
 =
 E_{P_3}(S)-T_{P_3}(S)
\tag{3.3}
\]

for every finite-cap cut \(S\), where \(E_{P_3}\) counts used
lower-positive entries and \(T_{P_3}\) counts used thin exits.

Do not weaken “every finite-cap cut” to “every baseline-positive cut”
without a separate equivalence proof.

### Exact three-path form

Because the graph is a DAG, a feasible \(N\) and designated \(P_3\)
decompose exactly into paths \(P_1:s\to t_1\),
\(P_2:s\to t_2\), and \(P_3:s\to t_3\). Q2-09 is therefore
equivalent to

\[
\begin{aligned}
 \mathbf1_{P_1}(a)+\mathbf1_{P_2}(a)+\mathbf1_{P_3}(a)
   &\ge L(a) &&(a\in A),\\
 \mathbf1_{P_1}(a)+\mathbf1_{P_2}(a)+\mathbf1_{P_3}(a)
   &\le1 &&(a\text{ thin}),\\
 \mathbf1_{P_1}(a)+\mathbf1_{P_2}(a)
   &\le1 &&(a\text{ mid}).
\end{aligned}
\tag{3.4}
\]

Writing \(g=\mathbf1_{P_1}+\mathbf1_{P_2}\) and
\(r=\mathbf1_{P_3}\), the rows are

\[
 g+r\ge L,\qquad
 g+r\le1\text{ on thin arcs},\qquad
 g\le1\text{ on mid arcs}.
\tag{3.5}
\]

This is the literal system encoded by the path-integrality falsifiers.

## 4. Certified foundation

The following are closed:

| ID | Result | Evidence |
|---|---|---|
| Q2-01 | Exact \((\nu,P_3)\) change of variables | `Proof.md`, `Foundation.lean` |
| Q2-02 | Fixed-path Gale--Hoffman iff all finite-cap relief inequalities | `Proof.md`, `Foundation.lean` |
| Q2-03 | Positive-baseline finite-cap cut has a lower-positive entry | Full source/terminal placement proof and Lean |
| Q2-04 | Graph-level finite-cap deficit comparison | CAP-M1-connected Lean theorem |
| Q2-09a | \(v_0(S)\le\#\{\text{lower-positive entries}\}\) and shifted residual existence | `EntryCount.md`, `EntryCount.lean` |

Q2-09a produces an integral path-independent residual \(\nu\) with

\[
 \nu(a)\ge(L(a)-1)^+,
 \qquad
 \nu(a)\le1\quad\text{on thin or mid arcs}.
\tag{4.1}
\]

For a fixed \(\nu\), a path would have to cover every arc with
\(\nu(a)<L(a)\) and avoid every thin arc with \(\nu(a)=1\).
Existence of \(\nu\) alone does not establish that path. This is not
just a logical gap: the exact deficit-three positive control has twenty
valid shifted residual path pairs, of which eight have no completing
\(t_3\)-path. In a stored bad pair, forced arcs 18 and 19 branch from
the same tail. The deterministic exact checker is
[`verification/pc2_residual_completion.py`](verification/pc2_residual_completion.py).
It also rechecks unrestricted Q2 feasibility on the same instance, so
the result refutes arbitrary residual completion, not Q2.

Minimum forced-arc cardinality is also insufficient as a selector. The
same checker constructs an exact five-vertex rational flow with exactly
two shifted residuals. Both force one arc, but only one completes. The
other forces arc \(0\to t_1\) while saturating a thin arc on its chosen
\(t_2\)-path. Unrestricted Q2 has an exact witness on that instance.
Thus any residual optimization requires a path-sensitive objective or a
proved tie-breaker.

## 5. New fixed-carrier reduction

For a fixed integral CAP-M1 carrier \(N\), define

\[
 \lambda_N(a)=
 \begin{cases}
   \max\{N(a)-1,0\},&a\text{ mid},\\
   0,&\text{otherwise},
 \end{cases}
\qquad
 u_N(a)=\min\{N(a),1\}.
\tag{5.1}
\]

If there is a real unit \(s\)-to-\(t_3\) flow \(r\) with

\[
 \lambda_N\le r\le u_N,
\tag{5.2}
\]

then integer bounded-flow rounding yields an integer flow \(z\) in the
same box. A nonnegative integer unit flow on a finite DAG is exactly one
path. The upper bound gives \(z\le N\), and the mid lower bound gives
\(N\le1+z\). Thus \(z=\mathbf1_{P_3}\) is the required path.

The converse is immediate by taking \(r=\mathbf1_{P_3}\). Therefore:

\[
\boxed{
 \text{for fixed integral }N,\quad
 \text{fractional labelability}\iff\text{path labelability}.
}
\tag{5.3}
\]

This is Q2-09b. Both directions are adversarially audited and exactly
Lean-verified in `FixedCarrier.lean`.

The exact remaining theorem is consequently:

> There exists an integral carrier \(N\) satisfying the CAP-M1 lower,
> thin, mid, and divergence rows for which the real bounded-flow fiber
> (5.2) is nonempty.

This is a projection/box-integrality problem. Integrality of each fixed
fiber does not imply integrality of the projection. A direct combined
matrix check found a determinant-\(2\) minor, so a naive
total-unimodularity proof is invalid. The explicit \(6\times6\) minor
and its four-vertex ordered DAG are recorded in
[`../../../proofs/Msverify/K3/Q2/FixedCarrier.md`](../../../proofs/Msverify/K3/Q2/FixedCarrier.md#4-what-remains).

### Current minimum-carrier lead

For an integral CAP-M1 carrier put

\[
 \Phi(N)=
 \sum_{a\ {\rm mid}}\max\{N(a)-1,0\}.
\tag{5.4}
\]

This counts doubled mid arcs and equals
\(\sum_a\lambda_N(a)\). The universal statement “every
\(\Phi\)-minimizer is labelable” is exactly false; see Section 6. The
weaker statement

> some \(\Phi\)-minimum CAP-M1 carrier is labelable

has survived the exact finite gates but is not proved.

The sharper surviving selector uses the normalized third flow
\(p_3=x^3/d_3\):

\[
 \Omega(N)=
 \sum_{N(a)>0}p_3(a)
 +\sum_{\substack{a\ {\rm mid}\\N(a)=2}}p_3(a).
\tag{5.5}
\]

Choose a \(\Phi\)-minimum carrier and, among those, maximize
\(\Omega\). This tie-break has an exact geometric meaning. Since
\(0\le p_3(a)\le1\),

\[
\begin{aligned}
 \operatorname{dist}_1
   \bigl(p_3,[\lambda_N,u_N]\bigr)
 &=\sum_{N(a)=0}p_3(a)
   +\sum_{\substack{a\ {\rm mid}\\N(a)=2}}(1-p_3(a))\\
 &=\sum_a p_3(a)+\Phi(N)-\Omega(N).
\end{aligned}
\tag{5.6}
\]

Thus, at fixed \(\Phi\), maximizing \(\Omega\) exactly selects a red box
closest to the already-feasible fractional \(t_3\)-flow \(p_3\).
Equation (5.6) is an identity, not a feasibility theorem.

The phrase “at fixed \(\Phi\)” is essential. Globally minimizing the
full right-hand side of (5.6) is exactly unsafe. A positive-support
seven-vertex certificate has 168 labelled routings and 48 distinct
carriers. Twenty carriers minimize the full distance: 18 are labelable
and two are not. In the same instance all 20 \(\Phi\)-minimum carriers
are labelable, and unrestricted Q2 is feasible. Hence the certificate
refutes only the shortcut that drops the primary \(\Phi\) objective; it
does not refute the lexicographic
\((\Phi\hbox{-minimum},\Omega\hbox{-maximum})\) selector. See
[`certificates/minimum-red-box-distance-tie-obstruction.json`](certificates/minimum-red-box-distance-tie-obstruction.json).

The missing exchange step can be stated exactly. If the red box of
\(N\) violates Hoffman on a vertex set \(S\), then

\[
 b_3(S)+
 |D_N\cap\delta^-(S)|
 >
 |\operatorname{supp}(N)\cap\delta^+(S)|,
\tag{5.7}
\]

where \(D_N\) is the set of doubled mid arcs. Using the balance of
\(p_3\), (5.7) is equivalent to

\[
\begin{aligned}
 &p_3\bigl((A\setminus\operatorname{supp}N)\cap\delta^+(S)\bigr)
 +\sum_{a\in D_N\cap\delta^-(S)}(1-p_3(a))\\
 &\qquad >
 \sum_{a\in\operatorname{supp}(N)\cap\delta^+(S)}(1-p_3(a))
 +p_3\bigl((A\setminus D_N)\cap\delta^-(S)\bigr).
\end{aligned}
\tag{5.8}
\]

This is precisely a boundary imbalance in the distance terms of
(5.6). The most concrete proof target is to turn such a violating cut
into another CAP-M1 carrier with smaller \(\Phi\), or equal \(\Phi\)
and larger \(\Omega\). No valid carrier exchange establishing that
conclusion is currently known.

### Additional structural lead: uncrossing

Let \(\mathcal F\) be the family of finite-cap vertex sets, namely sets
with no fat outgoing arc. Direct set algebra shows that
\(\mathcal F\) is closed under union and intersection. On this family,
the baseline deficit \(v_0\) is supermodular. For a fixed candidate red
flow or path \(r\), the unrelieved deficit \(v_0-R_r\) also admits a
supermodular arcwise decomposition:

- a thin arc contributes \(-(1-r)\) times its outgoing-cut indicator;
- a mid arc with \(L=0\) contributes minus its outgoing indicator;
- a mid arc with \(L=1\) contributes
  \((1-r)\) times its incoming indicator minus its outgoing indicator;
- a positive-lower fat entry contributes
  \((L-r)\) times its incoming indicator, which is modular on
  \(\mathcal F\).

This suggests an uncrossing/minimal-obstruction proof, but no theorem
currently turns it into one common \(t_3\)-path. Treat it as a derived
research lead, not as a proved Q2 implication.

### External integrality leads already checked

The following primary references may be relevant:

- [Kleer--Schäfer, common-source aggregation and integral-decomposition
  properties](https://ir.cwi.nl/pub/30170/30170.pdf);
- [Abdi--Cornuéjols--Zambelli, intersection of submodular-flow
  systems](https://www.andrew.cmu.edu/user/gc0v/webpub/connectedflip.pdf);
- [Lawler, polymatroidal-flow background and lower-bound
  cautions](https://ir.cwi.nl/pub/9611/9611D.pdf).

The ordinary common-source aggregation polytope has strong
box-TDI/integral-decomposition properties, but the inspected statement
does not encode Q2's terminal-labelled mid privilege. No valid mapping
from Q2 to an intersection-of-submodular-flows theorem has been proved.
Minkowski sums of integral or box-integral polytopes are not
automatically box-integral. Do not cite any of these references as
closing the projection step without an exact hypothesis-by-hypothesis
translation.

### Certified lower-deficit blue overlap

Write \(x'=cn^*\), where
\(n^*=p_1+p_2+p_3\).  The literal \(q=1\) lower window implies

\[
 x'<cL
 \quad\Longrightarrow\quad
 cL-x'<\rho _2p_2-\rho _1(1-p_1)
 \le\rho _1(p_1+p_2-1).
\tag{5.9}
\]

Since \(p_1,p_2\le1\), the right side of (5.9) is at most
\(\rho _1p_i\) for each \(i=1,2\).  In the open regime
\(\rho _1\ge\rho _2>0\), so every lower-deficient arc has positive
support in both blue normalized commodities and has
\(p_1+p_2>1\). The proof activates the positive branch of
\(\ell=\max\{\rho _2p_2-\rho _1(1-p_1),0\}\) and uses the strict
lower-support inequality.  It is formally verified in
`FractionalProjection.lean`.

For two distinct deficient arcs, their two blue masses sum to more than
two. Therefore one blue commodity has two-arc load greater than one, so
some positive-weight stored path uses both arcs. The arcs are pairwise
comparable by directed precedence. The witnessing commodity/path may
depend on the pair. This does not show that all deficient arcs lie on
one selectable path, that CAP can be repaired without creating a
mid-blue obstruction, or that a fractional labelled solution rounds
jointly to an integral carrier.

The normalized original blue/red pair already satisfies every thin and
mid upper row, so only lower rows can fail. Evaluating any aggregated
blue/red Farkas certificate on those normalized flows yields the exact
identity recorded in `FractionalProjection.md` §5. Every term is
nonnegative except the lower-deficit multipliers. The missing all-DAG
proof must use the dual column constraints and the ordering above to
dominate those negative terms; the pointwise inequalities alone do not
do so.

### Exact integral-projection cut reduction

Let

\[
 Q_M=\{g\ge0:Bg=b_{12},\ g_a\le1\ (a\in M)\},
 \qquad
 R=\{r\ge0:Br=b_3\},
 \qquad P_M=Q_M+R.
\]

The abstract implication is exactly that every nonempty intersection
of \(P_M\) with the lower/thin carrier box contains an integral total
carrier. For \(Bh=b_{\rm all}\) and \(h\ge0\), membership in \(P_M\)
is equivalent to

\[
 b_{12}(S)\le
 h(\delta^+(S)\setminus M)
 +\sum_{a\in M\cap\delta^+(S)}\min\{h_a,1\}
 \quad( S\subseteq V).
\tag{5.10}
\]

Linearizing the minima and using the terminal balances shows that every
row is automatic except

\[
 h(\delta^+(S)\setminus\{a\})\ge1
\tag{5.11}
\]

when \(s,t_3\in S\), \(t_1,t_2\notin S\), and
\(a\in M\cap\delta^+(S)\). For an integral carrier, failure is exactly
a sole load-two mid exit with no entering carrier load. The general
boxed-integrality theorem remains open.

Do not infer it by naive uncrossing. The combined function
\(h(\delta^+S)-\max_{a\in M\cap\delta^+S}h_a\) is not submodular even
on an integral labelled carrier; the corrected five-arc control and
the exact calculation \(1+1<2+1\) are in
`FractionalProjection.md` §6. The subcases \(M=\varnothing\),
\(T=\varnothing,L=0\), and any joint point with one of \(g,r\)
already integral are proved, but they do not cover Q2.

## 6. Falsification record

Exact counterexamples already rule out these shortcuts:

- uniform finite-cap deficit at most one;
- uniform finite-cap deficit at most two;
- restricting \(P_3\) to the support of the original \(x^3\);
- imposing the global cap
  \(N(a)\le\lceil x'_a/d_3\rceil\);
- choosing the normalized third-commodity flow as a universal relief
  selector;
- the stronger per-cut estimate
  \(R_{\max}(S)\ge E(S)-1\).
- completing every path-independent Q2-09a residual by a
  terminal-three path.
- asserting that every residual minimizing the number of forced arcs is
  completable.
- asserting that every CAP-M1 carrier minimizing the number of doubled
  mid arcs is labelable.
- asserting that every global minimizer of the full red-box distance in
  (5.6) is labelable, without first minimizing \(\Phi\).
- minimizing pointwise \(L^1\) distance from the carrier to
  \(p_1+p_2+p_3\), even if only existence of one labelable minimizer is
  claimed.
- freezing any one of the three original normalized marginals while
  repairing the deficient lower rows.

None of those certificates refutes Q2. The first deficit witness and
the support/box witness both retain an unrestricted weaving Q2 path.
The arbitrary-residual obstruction also has twelve completable
residual pairs and an unrestricted exact Q2 witness. The
minimum-deficiency tie obstruction has one good and one bad minimizer
and likewise retains Q2.

The frozen-marginal control is a six-vertex two-branch DAG with demands
\((9,8,5)\). Every normalized commodity places \(9/10\) on the first
branch and \(1/10\) on the second. The literal lower vector is
\((3,0,\ldots,0)\), so the unique feasible labelled routing moves all
three labels fully onto the first branch. `pc2_falsifier.py` reconstructs
\(x=99/5\), \(x'=27/2\), \(\ell=23/10\), the lower vector, and all
eight path triples exactly. It refutes frozen-marginal constructions,
not Q2.

The carrier obstruction is stronger than a zero-support artifact. Its
seven-vertex graph has positive aggregate flow on all 15 arcs, 504
labelled path routings, and eight distinct CAP carriers. The minimum
doubled-mid count is one; seven carriers attain it, six are labelable,
and one is not. Unrestricted Q2 is feasible. The exact certificate is
[`certificates/minimum-doubled-mid-tie-obstruction.json`](certificates/minimum-doubled-mid-tie-obstruction.json),
and `pc2_carrier_minimizer.py` reconstructs the complete census.

The global-distance obstruction is likewise positive-support. It has
14 arcs, 168 labelled routings, and 48 carriers. Of the 20 global
full-distance minimizers, 18 are labelable and two are not; all
\(\Phi\)-minimum carriers are labelable, and unrestricted Q2 is
feasible. Its exact certificate is
[`certificates/minimum-red-box-distance-tie-obstruction.json`](certificates/minimum-red-box-distance-tie-obstruction.json).

Pointwise proximity to the normalized total carrier is not a
replacement either. A third positive-support seven-vertex certificate
has 2,744 labelled routings and 38 carriers. The carrier minimizing
\[
 \sum_a\left|N(a)-
   \left(\frac{x^1(a)}{d_1}+
         \frac{x^2(a)}{d_2}+
         \frac{x^3(a)}{d_3}\right)\right|
\]
is unique and nonlabelable. All 27 \(\Phi\)-minimum carriers on that
instance are labelable, and unrestricted Q2 is feasible. See
[`certificates/nearest-normalized-aggregate-obstruction.json`](certificates/nearest-normalized-aggregate-obstruction.json).

The exact files are indexed in
[`certificates/README.md`](certificates/README.md). Preserve them as
positive controls for every new formulation.

## 7. Computational evidence

The direct exact real-flow/topology gate
`pc2_graph_smt.py` found no counterexample in the recorded canonical
eight-vertex run:

```sh
uv run --python 3.13 research/K3/Q2/verification/pc2_graph_smt.py \
  --nodes 8 --terminals 5,6,7 --demands 5,4,3 --timeout 600
```

That run has complete path counts \((16,32,64)\), exhausts 32,768 path
triples for that one ordered topology, and returned UNSAT. It is not an
all-graph theorem.

The weaker abstract gate
`q2_path_integrality_smt.py` synthesizes arc classes and lower counts
while assuming only fractional labelled-path feasibility. Freshly
reproduced results are:

- five vertices: all 12 terminal placements UNSAT;
- six vertices: all 30 terminal placements UNSAT;
- seven vertices: all 60 terminal placements UNSAT.

The canonical eight-vertex placement \((5,6,7)\) timed out with a
120-second limit but returned UNSAT when rerun with a 600-second limit.
Record both facts: the shorter run was inconclusive, and the longer
result is still only one bounded topology.

The sparse-topology companion
`q2_path_integrality_random.py` found no abstract gap on 100 seeded
nine-vertex ordered DAGs:

```sh
uv run --python 3.13 \
  research/K3/Q2/verification/q2_path_integrality_random.py \
  --graphs 100 --nodes 9 --timeout 10
```

These results support investigating a genuine integrality theorem, but
they prove nothing beyond their finite encodings.

Three direct fixed-graph campaigns using `pc2_smt.py`—the `standard`,
`design`, and `pathbuilt` suites—each completed 100 exact instances with
no SAT model or inconclusive solver result. These 300 fixed-graph
results include engineered gadgets and path-built graphs, but remain
finite evidence.

For the carrier selector, the deterministic stress campaign

```sh
uv run python research/K3/Q2/verification/pc2_carrier_minimizer.py \
  --stress --instances 80 --flows 2
```

checked 148 exact flow instances, explicitly skipped 18 routing
products above two million, and enumerated 65,517 distinct carriers.
Every checked instance had a labelable \(\Phi\)-minimum carrier, and
every \(\Omega\)-maximizing \(\Phi\)-minimum carrier was labelable.

The fixed five-vertex real-flow/window gate
`pc2_min_carrier_smt.py` was UNSAT for all 64 designated path triples.
The support-synthesis gate
`pc2_min_carrier_graph_smt.py` was also UNSAT over every support
subgraph of the complete forward ordered seven-vertex potential DAG,
with terminals \((4,5,6)\), demands \((9,8,5)\), path counts
\((8,16,32)\), and 4,096 path triples. The analogous eight-vertex run
with terminals \((5,6,7)\), demands \((9,8,5)\), and 32,768 path
triples timed out after 600 seconds and is inconclusive. These are
bounded results only.

The exact dual-certificate companion
`pc2_min_carrier_dual_smt.py` encodes selector optimality by
min-cost-flow potentials and nonlabelability by one Hoffman cut. Its
\(\Phi\)-only mode exactly reconstructs a SAT positive control, while
its lexicographic mode agrees with the seven-vertex UNSAT result. The
unfixed eight-vertex lexicographic run and a fixed-cut slice both timed
out, after 600 and 120 seconds respectively, and are inconclusive. The
same gate found and independently classified the exact
nearest-normalized-aggregate obstruction above.

The exact Farkas gate
`pc2_fractional_projection_dual_smt.py` directly synthesizes a real
three-commodity flow, its support, the literal lower window, and a
Farkas certificate that the fractional labelled Q2 system is
infeasible.  Current bounded results are:

- exact lower window, demands \((9,8,5)\): UNSAT on the canonical
  five-, six-, and seven-vertex topologies;
- exact eight-vertex canonical placement: timeout after 300 seconds,
  inconclusive;
- the free base lower/class rows plus an integral CAP carrier: SAT on
  five vertices;
- progressive local levels zero through three plus CAP: SAT on five
  vertices; levels four and five: UNSAT there;
- the older discounted support row plus CAP: SAT on six vertices, so
  that row alone does not imply fractional labelability;
- the strict blue-excess row (5.9) plus the base lower/class rows,
  **without** separately requiring a CAP carrier: UNSAT on the
  canonical five-, six-, and seven-vertex topologies for demands
  \((9,8,5)\);
- the strict blue-excess row (5.9), the base lower/class rows, and CAP:
  UNSAT through seven vertices for demands \((9,8,5)\), and UNSAT on
  seven vertices for \((5,4,3)\), \((7,5,4)\), and \((9,6,5)\);
- forcing every deficient lower to equal two, without a window
  consequence, is SAT on five vertices and reconstructs a nonliteral
  lower vector. Adding either the blue-excess row or the sharper
  asymmetric row makes that bounded slice UNSAT;
- the blue-excess eight-vertex canonical run timed out after 300
  seconds, and its at-most-twelve-enabled-arcs slice timed out after 180
  seconds. The asymmetric, lower-two-only, at-most-twelve-enabled-arcs
  slice timed out after 120 seconds. All are inconclusive.

Every relaxed SAT model is reconstructed with exact `Fraction`; its CAP
carrier, multiplier signs and class support, Farkas certificate, and
complete path census are independently checked. Its synthesized lower
vector is compared arcwise with the literal lower window before the
model is classified as hypothesis separation. The recorded SAT models
violate that literal window and refute only the named weakened
implications. Every UNSAT item is bounded computational evidence, not an
all-DAG theorem.

## 8. Best next actions

1. Prove or refute the fractional feasibility implication isolated by
   the new gate: a valid Q2 real flow with the literal lower window
   yields a feasible real labelled system. The bounded evidence suggests
   the base rows plus (5.9) may suffice even without separately invoking
   CAP, but this is not proved. A proof should establish the dual
   domination after (5.9), using the pairwise ordered deficient set,
   without silently turning pairwise comparability into one common path.
   The relaxed SAT witnesses and the all-marginals-must-move control are
   mandatory gates.
2. Independently prove or refute integral projection of the abstract
   fractional labelled system. Use the exact cut reduction (5.10)--(5.11):
   either prove the boxed total-flow system with all doubled-mid bridge
   rows is integral, or extract a rational gap. Do not infer it from
   Q2-09b, the determinant-\(2\) matrix, the false combined-submodularity
   route, or bounded path-integrality UNSAT runs.
3. Prove or refute the lexicographic carrier selector of
   (5.4)--(5.5). The precise proof target is the cut-to-carrier exchange
   after (5.8): a bad red Hoffman cut must yield smaller \(\Phi\), or
   equal \(\Phi\) and larger \(\Omega\). If that exchange fails, extract
   an exact flow counterexample. Do not infer the selector from the
   finite UNSAT campaigns.
4. The weaker existential claim—some \(\Phi\)-minimum carrier is
   labelable—also remains available, but do not use the false universal
   every-minimizer statement. Preserve the positive-support tie
   obstruction as a mandatory gate.
5. Do not use arbitrary Q2-09a residual selection or forced-arc
   cardinality alone: both are exactly refuted. A new residual objective
   must encode path compatibility and must first pass
   `pc2_residual_completion.py`.
6. If the projection theorem fails abstractly, convert the pattern into
   the full Q2 window system and verify an exact real-flow witness before
   calling it a Q2 counterexample.
7. If a candidate structural lemma is proposed, build its exact
   falsifier with the existing positive controls before proof investment.
   In particular, no construction may freeze any original marginal.
8. Only after Q2-09 is proved should Q2-10 be re-audited and Q2-11 be
   formalized.

## 9. Q2-09b and projection-auxiliary formal verification record

The exact definitions and main theorem are in
`proofs/Msverify/K3/Q2/FixedCarrier.lean`:

- `labelLower`;
- `labelUpper`;
- `FractionallyLabelable`;
- `fractionallyLabelable_to_carrierPath`;
- `carrierPath_to_fractionallyLabelable`;
- `fractionallyLabelable_iff_exists_carrierPath`.

The compiled proof:

1. unpack `RealBoxFlow` for \(r\);
2. prove
   \(\sum_v\operatorname{endpointBalance}(s,t_3,1)(v)=0\);
3. call `exists_integral_floor_ceil_flow`;
4. use `Int.le_floor.mpr` and `Int.ceil_le.mpr` to retain the integral
   bounds \(\lambda_N\le z\le u_N\);
5. derive \(z\ge0\);
6. call `exists_directedPath_eq_integerUnitFlow`;
7. construct `CarrierPathFeasible`, discharging `path_le` and
   `mid_path_cap` by integer arithmetic.

`proofs/Msverify/K3/Q2/FractionalProjection.lean` additionally proves:

- `lowerCount_deficit_lt_rawLower`;
- `lowerCount_deficit_lt_rho1_blueExcess`;
- `lowerCount_deficit_lt_each_blue_component`;
- `lowerCount_deficit_blue_sum_gt_one`;
- `lowerCount_deficit_blue_components_pos`;
- `exists_path_using_both_of_value_lt_two_loads`;
- `K3FractionalFlow.lower_deficit_lt_rawLower`;
- `K3FractionalFlow.lower_deficit_lt_blueExcess`;
- `K3FractionalFlow.lower_deficit_blue_support`;
- `K3FractionalFlow.lower_deficient_arcs_comparable`.

The last theorem is explicitly pairwise; its path witness may vary with
the deficient-arc pair.

Both the file-alone check and the full `lake build` pass. A resumed
current-tree build on 2026-08-10 also passed after importing
`FractionalProjection.lean`. The file is imported by
`proofs/Msverify.lean`. It contains no axiom, `sorry`,
`admit`, or `True` marker. This closes Q2-09b's audit/Lean gates and the
listed auxiliary lemmas only; fractional feasibility and integral
projection remain open.

## 10. Repository state

The migration worktree contains a large set of intentional staged and
unstaged reorganization changes from earlier stages. They belong to the
project and must be preserved. Do not reset, clean, or delete them.

The original checkout at `/Users/vxuaj/Documents/code/math-llm` is a
separate comparison copy and must not be deleted. Continue in the
`math-llm-migration` worktree on `repo-reorganization` unless the user
explicitly changes that instruction.

Python commands use UV. Lean commands run from `proofs/`.
