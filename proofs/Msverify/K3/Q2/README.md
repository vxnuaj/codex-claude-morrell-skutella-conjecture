# Q2 foundation and deficit package

The general Q2/PC2 multi-relief covering theorem Q2-09 remains open.
The complete pre-Q2 foundation Q2-01--Q2-04 and the
path-independent ENTRY-COUNT auxiliary Q2-09a are certified. A further
fixed-carrier reduction Q2-09b is adversarially audited and
Lean-verified:

- [`Proof.md`](Proof.md) is the rigorous formal note for the exact
  change of variables, all-cut relief equivalence, complete
  source/terminal placement proof, and graph-level finite-cap bound;
- [`Foundation.lean`](Foundation.lean) fully formalizes Q2-01--Q2-04,
  including the connection to Gale--Hoffman and the graph-level CAP-M1
  theorem;
- [`DeficitBounds.md`](DeficitBounds.md) is the self-contained formal
  paper note for Q2-04--Q2-08;
- [`DeficitBounds.lean`](DeficitBounds.lean) checks the exact finite
  counterexamples and certificates, plus an independent arithmetic core
  of Q2-04;
- [`EntryCount.md`](EntryCount.md) proves that every finite-cap
  baseline deficit is bounded by the number of lower-positive entries,
  and derives a shifted residual transshipment;
- [`EntryCount.lean`](EntryCount.lean) fully verifies that all-graph
  theorem, all sixteen source/terminal placements, and the extended
  Gale--Hoffman existence argument;
- [`FixedCarrier.md`](FixedCarrier.md) proves on paper that fractional
  \(t_3\)-labelability of a fixed integral carrier rounds to one path;
  [`FixedCarrier.lean`](FixedCarrier.lean) verifies both directions of
  the exact fixed-carrier equivalence;
- [`FractionalProjection.md`](FractionalProjection.md) proves the exact
  asymmetric and symmetric deficit inequalities, the exact dual target,
  and the integral cut-projection reduction;
  [`FractionalProjection.lean`](FractionalProjection.lean) verifies the
  scalar inequalities, blue mass/support consequences, and pairwise
  directed comparability of deficient arcs. The witnessing blue
  commodity/path may vary by pair. It does not prove fractional labelled
  feasibility, a common deficient-arc path, or integral projection;
- [`Formalization.md`](Formalization.md) states the exact paper/Lean
  boundary.

Q2-09a does not choose the common \(s\)-to-\(t_3\) path. Q2-09b shows
that fractional and integral labelability agree after the carrier has
been fixed. The remaining Q2-09 problem is to choose an integral carrier
whose fractional \(t_3\)-labeling fiber is nonempty.
The projected integral obstruction is exactly a sole load-two mid exit
across one special terminal cut family, but the corresponding boxed
integrality theorem remains open and the combined cut function is not
submodular. An exact Q2-feasible control also forces all three labels to
move from their original normalized marginals, ruling out any frozen-
marginal construction.
An exact positive-support tie obstruction shows that not every carrier
minimizing the number of doubled mid arcs is labelable. The weaker
existence of some labelable minimizer and the red-box-overlap tie-break
remain open research leads, not consequences of Q2-09b. A second exact
positive-support obstruction shows that globally minimizing the full
red-box distance has bad tied minimizers; it does not refute the
lexicographic tie-break among minimum-doubled-mid carriers.
Another exact positive-support obstruction has a unique nonlabelable
carrier nearest to \(p_1+p_2+p_3\), while all of its
minimum-doubled-mid carriers are labelable.

The exact data and independent UV/Python gates are retained under
[`../../../../research/K3/Q2/`](../../../../research/K3/Q2/).
The authoritative continuation packet is
[`../../../../research/K3/Q2/HANDOFF.md`](../../../../research/K3/Q2/HANDOFF.md).

Nothing here proves \(m=q=1\), \(k=3\), or Conjecture 1.

## Verification

```sh
cd proofs
lake env lean Msverify/K3/Q2/Foundation.lean
lake env lean Msverify/K3/Q2/DeficitBounds.lean
lake env lean Msverify/K3/Q2/EntryCount.lean
lake env lean Msverify/K3/Q2/FixedCarrier.lean
lake env lean Msverify/K3/Q2/FractionalProjection.lean

cd ..
uv run python research/K3/Q2/verification/q2_foundation_exact.py
uv run python research/K3/Q2/verification/deficit_cluster_exact.py
```
