# Q2 verification

These scripts preserve the Q2 falsification sequence:

- `nu2.py`: floating-point deficit-two hunter;
- `nu2_cert.py`: exact rational certification and positive control;
- `nu3.py`: exact flow-level realization;
- `nu3b.py`: exact PC2 decision on the ferry witness and the original
  floating-point deficit-three discovery hunt;
- `deficit_cluster_exact.py`: exact rational gate for the entire
  Q2-04--Q2-08 cluster, including an explicit PC2 certificate and the
  21-vertex deficit-three DAG realization;
- `q2_foundation_exact.py`: exact finite adversarial gate for Q2-01--Q2-04,
  including all sixteen source/terminal placements and every path/cut
  pair of the `nu3-ferry` positive control;
- `pc2_falsifier.py`: exact-rational, flow-level Q2 decision on finite
  DAG instances, with independent positive controls and the certified
  support/box obstruction. Its mandatory six-vertex frozen-marginal
  control has literal lower count three on one branch and verifies that
  every feasible labelled triple must move all three normalized
  marginals from `9/10` to one on that branch;
- `pc2_residual_completion.py`: exact reconstruction of two
  residual-first obstructions. The deficit-three positive control has
  valid Q2-09a residuals that no terminal-three path can complete, and
  a five-vertex rational flow has two minimum-forced-arc residuals of
  which only one completes. Unrestricted Q2 is rechecked feasible on
  both instances;
- `pc2_carrier_minimizer.py`: exact finite gate for the fixed-carrier
  candidate that *some* CAP-M1 carrier minimizing the number of doubled
  mid arcs has a nonempty \(t_3\)-labeling fiber. It also verifies the
  positive-support certificate refuting the stronger every-minimizer
  claim, verifies a second positive-support certificate refuting
  universal labelability of global full-red-box-distance minimizers,
  and tests the still-surviving red-box-overlap tie-break among
  \(\Phi\)-minimizers;
- `pc2_min_carrier_smt.py`: bounded exact real-flow/window SMT gate for
  the red-box-overlap selector on the complete ordered five-vertex
  topology, checking all 64 designated path triples;
- `pc2_min_carrier_graph_smt.py`: bounded exact support-synthesis gate
  for the same selector. It chooses the positive-flow support together
  with the exact real flow, so one UNSAT run exhausts every support
  subgraph of the selected complete forward ordered potential DAG;
- `pc2_min_carrier_dual_smt.py`: exact support-synthesis companion
  using separable min-cost-flow dual potentials for carrier optimality
  and one Hoffman cut for nonlabelability. Its `phi` mode is a SAT
  positive control, its default `lex` mode tests the surviving
  \(\Phi\)-then-\(\Omega\) selector, and its `nstar` mode generated the
  certified obstruction to nearest-normalized-aggregate selection;
- `pc2_fractional_projection_dual_smt.py`: exact support-synthesis
  Farkas gate for infeasibility of the literal *fractional* labelled Q2
  system.  Its exact mode uses the full real-flow lower window.  The
  `free` and progressive `local` modes are hypothesis-separation
  controls; `--require-cap-carrier` additionally requires an integral
  CAP-M1 carrier.  Exact relaxed SAT models are independently rebuilt
  and exhaustively classified.  `--blue-excess-lower` tests the
  formally verified strict deficit/blue-overlap row, while
  `--raw-excess-lower` retains the stronger asymmetric literal-window
  consequence and `--deficient-lower-two` isolates the unresolved
  lower-count-two case.  These are relaxed-model controls, not
  substitutes for the exact window.  The flag
  `--discounted-lower-support` shows that the older sharpened support
  row alone is insufficient.  UNSAT is bounded evidence only;
- `pc2_adversary.py`: numerical cutting-plane search for adversarial
  fractional flows on a fixed DAG; its output is only a candidate
  generator and must be independently checked exactly;
- `pc2_smt.py`: exact SMT encoding of the existential negation of Q2
  on a fixed finite DAG and its complete path system. SAT models are
  reconstructed with `Fraction` and exhaustively checked before being
  called counterexamples;
- `pc2_graph_smt.py`: exact direct three-path SMT exhaustion over the
  complete forward DAG of a bounded number of topologically ordered
  vertices; UNSAT is only a bounded-topology result. The canonical
  eight-vertex run with terminal ranks \((5,6,7)\) and demands
  \((5,4,3)\) exhausts \(16\cdot32\cdot64=32768\) path triples and
  returned UNSAT;
- `pc2_entry_smt.py`: exact bounded-topology search for violations of
  ENTRY-COUNT, the per-cut maximum-relief statement, and two more
  aggressive counting shortcuts. It found the exact
  `positive-e-minus-one-obstruction.json` certificate, which refutes
  only the shortcut \(R_{\max}(S)\ge E(S)-1\);
- `pc2_candidate_lemmas.py`: exact evaluation of candidate structural
  lemmas on realized flow instances, including the still-unproved
  SINGLE-CUT-MAX-RELIEF statement;
- `q2_path_integrality_smt.py`: exact bounded search for an abstract
  fractional/integral gap in the literal three-path system. Its UNSAT
  results are bounded evidence and not an integrality theorem. On
  2026-07-25, all terminal placements were freshly UNSAT for five
  vertices (12 placements), six vertices (30), and seven vertices (60).
  The canonical eight-vertex placement \((5,6,7)\) timed out at 120
  seconds and returned UNSAT when rerun with a 600-second limit;
- `q2_path_integrality_den2_smt.py`: exact support-synthesis companion
  restricted to denominator-two fractional path weights. It runs a
  mandatory nontrivial SAT/integral positive control, independently
  replays solver models with `int` and `Fraction`, prints
  certificate-ready JSON for any SAT gap, and reports routing limits or
  solver timeouts as `UNKNOWN`. Its UNSAT results are finite evidence
  only and do not prove the abstract projection theorem or Q2;
- `q2_path_integrality_random.py`: exact sparse-topology companion for
  the same abstract implication. A seeded run over 100 nine-vertex
  ordered DAGs returned no gap; this is finite evidence only;
- `pc2_abstract_smt.py` and `pc2_pattern_adversary.py`: abstract
  state-pattern stress tests used to reject insufficient purely
  combinatorial strengthenings;
- `pc2_design_search.py`: bounded witness/design search; timeouts are
  reported as inconclusive, never as survival.

Run from the repository root with UV, for example:

```sh
uv run python research/K3/Q2/verification/nu2_cert.py
uv run python research/K3/Q2/verification/nu3.py
uv run python research/K3/Q2/verification/q2_foundation_exact.py
uv run python research/K3/Q2/verification/deficit_cluster_exact.py
uv run python research/K3/Q2/verification/pc2_falsifier.py
uv run python research/K3/Q2/verification/pc2_residual_completion.py
uv run python research/K3/Q2/verification/pc2_carrier_minimizer.py
uv run --python 3.13 \
  research/K3/Q2/verification/pc2_min_carrier_smt.py
uv run --python 3.13 \
  research/K3/Q2/verification/pc2_min_carrier_graph_smt.py \
  --nodes 7 --terminals 4,5,6 --demands 9,8,5 --timeout 600
uv run --python 3.13 \
  research/K3/Q2/verification/pc2_min_carrier_dual_smt.py \
  --nodes 7 --terminals 4,5,6 --demands 9,8,5 \
  --selector lex --timeout 600
uv run --python 3.13 \
  research/K3/Q2/verification/pc2_fractional_projection_dual_smt.py \
  --nodes 7 --terminals 4,5,6 --demands 9,8,5 \
  --lower-model exact --timeout 120
uv run --python 3.13 \
  research/K3/Q2/verification/pc2_fractional_projection_dual_smt.py \
  --nodes 7 --terminals 4,5,6 --demands 9,8,5 \
  --lower-model free --blue-excess-lower \
  --require-cap-carrier --timeout 240
uv run --python 3.13 \
  research/K3/Q2/verification/pc2_fractional_projection_dual_smt.py \
  --nodes 5 --terminals 2,3,4 --demands 9,8,5 \
  --lower-model free --raw-excess-lower \
  --deficient-lower-two --timeout 30
uv run --python 3.13 research/K3/Q2/verification/pc2_smt.py \
  --suite standard --instances 20
uv run --python 3.13 research/K3/Q2/verification/pc2_graph_smt.py \
  --nodes 8 --terminals 5,6,7 --demands 5,4,3 --timeout 600
uv run --python 3.13 research/K3/Q2/verification/pc2_entry_smt.py \
  --nodes 6 --all-terminal-ranks --demands 5,4,3 \
  --candidate single-cut
uv run --python 3.13 \
  research/K3/Q2/verification/q2_path_integrality_smt.py \
  --nodes 7 --all-terminal-placements --timeout 120
uv run --python 3.13 \
  research/K3/Q2/verification/q2_path_integrality_den2_smt.py \
  --nodes 6 --terminals 3,4,5 --timeout 30
uv run --python 3.13 \
  research/K3/Q2/verification/q2_path_integrality_random.py \
  --graphs 100 --nodes 9 --timeout 10
```

The outputs are computational evidence or exact counterexamples to
specific auxiliary lemmas. An `unsat` SMT result proves Q2 only for
the one fixed finite path system encoded in that run; a collection of
such results is not an all-DAG proof. No zero-failure campaign proves
Q2 itself.
