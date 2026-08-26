# Q2 exact certificates

- `nu2-deficit2-cert.jsonl`: exact certificate refuting the ordered
  deficit-one lemma;
- `nu3-deficit2-flow.jsonl`: exact flow realization of that
  configuration;
- `nu3-deficit3-flow.jsonl`: exact rational ordered certificate for
  deficit three, together with the data used by the deterministic
  two-track DAG realization;
- `support-box-obstruction.json`: exact rational six-stage DAG-flow
  certificate showing that two tempting strengthenings of Q2 are
  false: the \(t_3\)-path cannot always be confined to the support of
  \(x^3\), and the carrier cannot always be capped globally by
  \(\lceil x'/d_3\rceil\).
- `normalized-third-relief-obstruction.json`: exact obstruction to using
  the normalized commodity-three flow as a universal relief selector;
  it is not a Q2 counterexample.
- `positive-e-minus-one-obstruction.json`: exact six-vertex DAG-flow
  certificate refuting the proposed shortcut that every
  baseline-positive finite-cap cut has a path of relief at least
  \(E(S)-1\). Here \(E(S)=3\), the maximum path relief is \(1\), and
  \(v_0(S)=1\), so the actual single-cut requirement still holds.
- `minimum-doubled-mid-tie-obstruction.json`: exact seven-vertex
  rational DAG-flow certificate refuting the claim that every CAP-M1
  carrier minimizing its number of doubled mid arcs is labelable. Every
  graph arc has positive aggregate flow. It has seven minimum carriers
  of cost one: six labelable and one not. Unrestricted Q2 remains
  feasible.
- `minimum-red-box-distance-tie-obstruction.json`: exact seven-vertex
  rational DAG-flow certificate refuting the claim that every global
  minimizer of the full \(L^1\) distance from \(x^3/d_3\) to the
  fixed-carrier red box is labelable. All 14 graph arcs have positive
  aggregate flow. Among 168 labelled routings and 48 distinct
  carriers, 20 minimize the full distance: 18 are labelable and two
  are not. All 20 minimum-doubled-mid carriers are labelable, and
  unrestricted Q2 remains feasible.
- `nearest-normalized-aggregate-obstruction.json`: exact seven-vertex
  rational DAG-flow certificate refuting even the existence of a
  labelable carrier minimizing pointwise \(L^1\) distance to
  \(p_1+p_2+p_3\). All 20 graph arcs have positive aggregate flow.
  Among 2,744 labelled routings and 38 carriers, the nearest carrier is
  unique and nonlabelable. In contrast, all 27
  minimum-doubled-mid carriers are labelable, and unrestricted Q2
  remains feasible.

The distinction between the refuted auxiliary lemma and still-open Q2
is stated in [`../README.md`](../README.md). The complete graph tables
and proof are in
[`../../../../proofs/Msverify/K3/Q2/DeficitBounds.md`](../../../../proofs/Msverify/K3/Q2/DeficitBounds.md).
The support/box obstruction does **not** refute Q2: unrestricted Q2 is
feasible on that same instance, through a path that uses an
\(x^3\)-zero fat connector and a carrier value three where
\(\lceil x'/d_3\rceil=2\).
The normalized-third obstruction refutes only that prescribed
fractional selector; another path or another jointly selected carrier
may still satisfy Q2.
The positive-\(E-1\) obstruction likewise does not refute Q2 or the
weaker SINGLE-CUT-MAX-RELIEF candidate.
The minimum-doubled-mid tie obstruction refutes only universal
labelability of all minimizers. It does not refute the weaker candidate
that at least one minimum carrier is labelable.
The minimum-red-box-distance obstruction refutes only the shortcut that
globally minimizes the full distance without first minimizing
doubled-mid count. It does not refute existence of a labelable global
distance minimizer, the lexicographic
\((\Phi\hbox{-minimum},\Omega\hbox{-maximum})\) selector, or Q2.
The nearest-normalized-aggregate obstruction refutes that selector even
in its existential form. It likewise does not refute the primary
minimum-doubled-mid candidate, its lexicographic red-box-overlap
tie-break, or Q2.
