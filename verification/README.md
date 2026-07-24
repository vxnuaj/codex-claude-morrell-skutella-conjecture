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
