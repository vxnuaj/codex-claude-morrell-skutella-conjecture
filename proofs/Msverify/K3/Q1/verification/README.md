# Q1 exact verification

These programs preserve the exact finite falsifiers, certificate
reconstruction, state recurrences, and earlier dual-discovery tools
used by the Q1 proof program.

The principal reproducible gates are:

```sh
uv run python proofs/Msverify/K3/Q1/verification/ordered_twoledger.py 5
uv run python proofs/Msverify/K3/Q1/verification/ordered_twoledger.py 6 formula
uv run python proofs/Msverify/K3/Q1/verification/pc1d_coverage.py 5
uv run python proofs/Msverify/K3/Q1/verification/pc1d_coverage.py 6 formula
uv run python proofs/Msverify/K3/Q1/verification/pc1d_states.py 6
```

Every finite result is computational evidence, not a proof of the
all-length statement.
