# Repository regression gates

These five baseline programs are the small, reusable repository-level
checks. Their shared implementation modules remain in
[`../experiments/legacy/code/`](../experiments/legacy/code/).

Run the required suite with UV:

```sh
uv run python verification/verify_appendix.py
uv run python verification/test_controls.py
uv run python verification/test_k2_theorem.py 3 40
uv run python verification/test_k3_bound.py 2 40
```

`verify_counterexample.py <instance.json>` is the standalone exact
checker for a proposed counterexample.

The exact Q2 deficit-cluster regression is package-specific:

```sh
uv run python research/K3/Q2/verification/deficit_cluster_exact.py
```

It checks the finite deficit-two and deficit-three graph certificates
and the explicit `nu3-ferry` PC2 decomposition. It does not prove
general Q2.

The closed Stage 4 historical audit has its own exact rational replay:

```sh
uv run python proofs/Msverify/K3/Historical/verification/stage4_exact.py
```

It independently checks H04, H06, H07, H16, H18/H21, and H28. It
certifies those finite witnesses only; it proves no all-instance K3
statement.

The live dependency/checklist split has a structural gate:

```sh
uv run python tools/validate_live_dependency_graph.py
```

It checks root reachability, acyclicity, exact edge/group agreement,
absence of historical/false nodes, source-file existence, and the
byte-identical hashes of the preserved comprehensive ledger, graph,
dependency narrative, status, and prior roadmap.
