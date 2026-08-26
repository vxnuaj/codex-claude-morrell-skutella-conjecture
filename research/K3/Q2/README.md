# Q2 — PC2 multi-relief covering

**Status:** Q2/PC2 is open; Q2-01--Q2-04, the deficit auxiliary audit,
and the path-independent ENTRY-COUNT theorem Q2-09a are complete and
fully Lean-verified. Q2-09b, the fixed-carrier rounding reduction, is
adversarially audited and graph-level Lean-verified.
Q2 is the first mathematical leaf in the live roadmap and blocks only the
\(m=q=1\) JS branch, not the other three regimes or general JS by itself.

Q2 asks for one \(s\)-to-\(t_3\) path satisfying the exact relief
inequality on every finite-cap cut simultaneously. It is not enough to
assert that every positive-baseline cut has some lower-positive entry:
the one selected path must actually use enough such entries while paying
for its thin exits. Its earlier deficit-one lemma is false:
[`certificates/nu2-deficit2-cert.jsonl`](certificates/nu2-deficit2-cert.jsonl)
is an exact ordered-model certificate, and
[`certificates/nu3-deficit2-flow.jsonl`](certificates/nu3-deficit2-flow.jsonl)
is the realized flow witness. The PC2 conclusion survives that witness
through a weaving path, so these certificates refute the lemma, not
Q2.

The falsify-first audit also refuted two stronger substitutes for Q2.
There is an exact rational six-stage DAG-flow instance on which Q2 is
feasible, but:

1. no Q2 witness can keep its \(s\)-to-\(t_3\) path inside the support
   of the original commodity-three flow \(x^3\); and
2. no witness satisfies the experimental global cap
   \(\widetilde n(a)\le\lceil x'_a/d_3\rceil\) on every arc.

The unrestricted witness necessarily uses a fat connector with
\(x^3_a=0\), and its carrier has value three there although
\(\lceil x'_a/d_3\rceil=2\). Thus any proof of Q2 must permit graph
splicing outside commodity-three support and over-rounding on fat
arcs. The exact certificate is
[`certificates/support-box-obstruction.json`](certificates/support-box-obstruction.json);
the independent exhaustive checker is
[`verification/pc2_falsifier.py`](verification/pc2_falsifier.py).

An exact second DAG-flow witness has baseline deficit three, so the
uniform deficit-two replacement is false as well. It is a single
finite witness and does not imply that deficits are unbounded. The
formal note and Lean certificates are in
[`../../../proofs/Msverify/K3/Q2/`](../../../proofs/Msverify/K3/Q2/).
The certified Q2-01--Q2-04 note and formalization are
[`../../../proofs/Msverify/K3/Q2/Proof.md`](../../../proofs/Msverify/K3/Q2/Proof.md)
and
[`../../../proofs/Msverify/K3/Q2/Foundation.lean`](../../../proofs/Msverify/K3/Q2/Foundation.lean).

The strongest proved general auxiliary now says

\[
v_0(S)\le
\left|\{a\in\delta^-(S):\widetilde n_{\rm lo}(a)\ge1\}\right|
\]

for every finite-cap cut. Equivalently, an integral residual flow
exists with lower \((\widetilde n_{\rm lo}-1)^+\) and upper capacity
one on every thin or mid arc. The certification-grade proof and Lean
formalization are
[`../../../proofs/Msverify/K3/Q2/EntryCount.md`](../../../proofs/Msverify/K3/Q2/EntryCount.md)
and
[`../../../proofs/Msverify/K3/Q2/EntryCount.lean`](../../../proofs/Msverify/K3/Q2/EntryCount.lean).

This does not select the required \(s\)-to-\(t_3\) path. Given a
shifted residual \(\nu\), that path would have to cover every arc with
\(\nu(a)<\widetilde n_{\rm lo}(a)\) while avoiding every saturated
thin arc. Proving that \(\nu\) and the path can be chosen jointly—or
finding an exact flow counterexample—is the remaining Q2-09 problem.
The deficit-three positive control also shows exactly why the residual
cannot be chosen arbitrarily: eight of its twenty valid shifted
residual path pairs have no completing \(t_3\)-path, including one with
two forced arcs branching from the same tail. The exact checker
[`verification/pc2_residual_completion.py`](verification/pc2_residual_completion.py)
also rechecks that unrestricted Q2 is feasible on the same instance.
This is an obstruction to the shortcut, not to Q2.
Minimum forced-arc cardinality does not repair the shortcut. A separate
exact five-vertex rational flow has two shifted residuals, each forcing
one arc, but only one has a completing \(t_3\)-path. The same exact
checker verifies this tie obstruction and an unrestricted Q2 witness.
Thus a residual-first optimization needs a path-sensitive objective or
a proved tie-breaker.

The newest reduction changes the most useful formulation. For a fixed
integral absorbed carrier \(N\), the \(t_3\)-unit has integral lower and
upper bounds. Therefore any feasible *fractional* \(t_3\)-unit rounds to
an integral unit flow, hence to one path on the DAG. The audited paper
argument and Lean formalization are
[`../../../proofs/Msverify/K3/Q2/FixedCarrier.md`](../../../proofs/Msverify/K3/Q2/FixedCarrier.md)
and
[`../../../proofs/Msverify/K3/Q2/FixedCarrier.lean`](../../../proofs/Msverify/K3/Q2/FixedCarrier.lean).
What remains is to find an integral CAP-M1 carrier whose fractional
\(t_3\)-labeling fiber is nonempty. This is a joint projection problem;
integrality of each fixed-carrier fiber does not settle it.

A newly isolated exact lower-window consequence is now proved on paper
and Lean-verified in
[`../../../proofs/Msverify/K3/Q2/FractionalProjection.md`](../../../proofs/Msverify/K3/Q2/FractionalProjection.md)
and
[`../../../proofs/Msverify/K3/Q2/FractionalProjection.lean`](../../../proofs/Msverify/K3/Q2/FractionalProjection.lean).
Writing \(x'=cn^*\), every arc with \(x'<cL\) satisfies

\[
 cL-x'<\rho _2p_2-\rho _1(1-p_1)
   \le\rho _1(p_1+p_2-1)
   \le \rho _1p_i\qquad(i=1,2).
\]

Thus every lower-deficient arc has blue mass greater than one and
quantitatively positive support in both blue normalized commodities.
Moreover, any two distinct deficient arcs are comparable by directed
arc precedence: some positive-weight path from one of the two blue
decompositions uses both. The witnessing commodity/path may depend on
the pair; no common path through the deficient set is claimed. These
theorems do not choose a carrier, prove fractional labelled feasibility,
or prove integral projection.

The abstract integral-projection side now has an exact cut reduction.
If \(h=g+r\), where \(g\) is the two-terminal blue flow capped by one
on mid arcs and \(r\) is the red unit flow, projected membership is
equivalent to ordinary total balance plus one genuine family of rows:

\[
 h(\delta^+(S)\setminus\{a\})\ge1
\]

whenever \(s,t_3\in S\), \(t_1,t_2\notin S\), and the mid arc
\(a\) leaves \(S\). For an integral carrier, failure is exactly a sole
load-two mid exit with no entering carrier load. This identifies the
obstruction but does not prove the required boxed projection is
integral. A direct counterexample in the paper note shows that the
combined cut function is not submodular, so naive uncrossing is invalid.

The exact Farkas gate
[`verification/pc2_fractional_projection_dual_smt.py`](verification/pc2_fractional_projection_dual_smt.py)
now separates the two questions in this projection architecture. Exact
lower-window runs are
UNSAT through the canonical seven-vertex topology. Relaxed CAP runs are
SAT if only the base lower/class rows, the first three progressive local
rows, or the older discounted support bound are retained. The base
lower/class rows plus the strict blue-excess row are UNSAT for demands
\((9,8,5)\) on the canonical five-, six-, and seven-vertex topologies
even without separately requiring a CAP carrier. Adding CAP is likewise
UNSAT there and on seven vertices for \((5,4,3)\), \((7,5,4)\), and
\((9,6,5)\). The sharper asymmetric row remains UNSAT on the
five-vertex \(L=2\)-only slice, whereas the same slice without a window
consequence is SAT. Eight-vertex runs timed out and are inconclusive.
These are bounded computations, not a proof of fractional feasibility
or Q2.

The primary falsifier also preserves an exact six-vertex Q2-feasible
control in which every normalized marginal uses one branch with weight
\(9/10\), but the literal lower count three forces all three labels to
move fully onto that branch. Any construction that freezes even one
original marginal is therefore exactly refuted.

The current falsify-first carrier lead is to minimize

\[
 \Phi(N)=\sum_{a\ {\rm mid}}\max\{N(a)-1,0\},
\]

the number of doubled mid arcs, over integral CAP-M1 carriers. This is
also the total fixed-carrier red lower bound. The claim that **every**
minimum carrier is labelable is false. An exact seven-vertex instance
with positive aggregate flow on every graph arc has eight CAP carriers:
seven minimize \(\Phi\), six of those are labelable, and one is not.
Its unrestricted Q2 system is feasible. The certificate is
[`certificates/minimum-doubled-mid-tie-obstruction.json`](certificates/minimum-doubled-mid-tie-obstruction.json).
Thus the weaker existence claim—*some* \(\Phi\)-minimum carrier is
labelable—remains open.

A more precise surviving tie-break uses
\(p_3=x^3/d_3\) and

\[
 \Omega(N)=
 \sum_{N(a)>0}p_3(a)
 +\sum_{\substack{a\ {\rm mid}\\N(a)=2}}p_3(a).
\]

Among carriers with fixed \(\Phi\), maximizing \(\Omega\) exactly
minimizes the pointwise \(L^1\) distance from \(p_3\) to the
fixed-carrier red box \([\lambda_N,u_N]\). This selector is also
unproved. The qualifier “with fixed \(\Phi\)” is essential: a second
positive-support exact certificate has 20 global full-distance
minimizers, 18 labelable and two not, although all 20
\(\Phi\)-minimizers are labelable and unrestricted Q2 is feasible.
Thus globally minimizing the full distance is not a valid replacement
for the lexicographic selector. See
[`certificates/minimum-red-box-distance-tie-obstruction.json`](certificates/minimum-red-box-distance-tie-obstruction.json).
A different global-distance shortcut also fails exactly. A
positive-support instance has a unique carrier nearest in pointwise
\(L^1\) distance to the normalized aggregate
\(p_1+p_2+p_3\), and that carrier is nonlabelable. All 27
\(\Phi\)-minimum carriers in the same instance are labelable, and Q2 is
feasible. See
[`certificates/nearest-normalized-aggregate-obstruction.json`](certificates/nearest-normalized-aggregate-obstruction.json).

The exact finite gate
[`verification/pc2_carrier_minimizer.py`](verification/pc2_carrier_minimizer.py)
checked 148 flow instances, explicitly skipped 18 routing products
above two million, enumerated 65,517 distinct carriers, and found both
a labelable \(\Phi\)-minimum and no bad
\((\Phi\hbox{-minimum},\Omega\hbox{-maximum})\) carrier. The bounded
exact real-flow/window gate
[`verification/pc2_min_carrier_smt.py`](verification/pc2_min_carrier_smt.py)
was UNSAT for all 64 designated triples on one complete ordered
five-vertex topology. The support-synthesis companion
[`verification/pc2_min_carrier_graph_smt.py`](verification/pc2_min_carrier_graph_smt.py)
was UNSAT over all support subgraphs of the complete forward ordered
seven-vertex potential DAG with terminals \((4,5,6)\) and demands
\((9,8,5)\). These results are computational evidence only; both
surviving selector statements and Q2-09 remain open.

The dual-certificate companion
[`verification/pc2_min_carrier_dual_smt.py`](verification/pc2_min_carrier_dual_smt.py)
replaces routing comparisons with an exact separable min-cost-flow dual
and replaces decomposition enumeration with an exact bad Hoffman cut.
It reproduces the known-false \(\Phi\)-only rule as a SAT positive
control, agrees with the seven-vertex lexicographic UNSAT result, and
produced the nearest-normalized-aggregate certificate above. Its
eight-vertex lexicographic run timed out after 600 seconds and is
inconclusive.

The exact current continuation context, bounded search record, Lean
implementation notes, and worktree warning are in
[`HANDOFF.md`](HANDOFF.md).

The precise surrounding theorem and historical addenda are preserved
in [`../JointSelection.md`](../JointSelection.md). The live decision
procedure and next proof targets are in
[`../../../docs/ROADMAP.md`](../../../docs/ROADMAP.md).

Contents:

- [`OpenObligations.lean`](OpenObligations.lean): a Lean-checked
  registry of open propositions; it does not prove them;
- [`verification/`](verification/): deficit hunters and exact
  certificate/realization checks, including the Q2-foundation
  placement and relief-algebra gate, the arbitrary-residual completion
  obstruction, direct Q2 falsification, and bounded-topology and
  fixed-graph exact SMT searches;
- [`certificates/`](certificates/): the exact deficit-two and
  deficit-three witnesses and the refuted-selector/strengthening
  obstructions.

No finite computation in this package is an all-instance proof.
