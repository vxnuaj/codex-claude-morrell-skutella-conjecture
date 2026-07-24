# Q2 verification

These scripts preserve the Q2 falsification sequence:

- `nu2.py`: floating-point deficit-two hunter;
- `nu2_cert.py`: exact rational certification and positive control;
- `nu3.py`: exact flow-level realization;
- `nu3b.py`: exact PC2 decision on the ferry witness and the later
  deficit-three hunt.

Run from the repository root with UV, for example:

```sh
uv run python research/K3/Q2/verification/nu2_cert.py
uv run python research/K3/Q2/verification/nu3.py
uv run python research/K3/Q2/verification/nu3b.py
```

The outputs are computational evidence or exact counterexamples to
specific auxiliary lemmas. They do not prove or refute Q2 itself.
