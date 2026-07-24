# Q2 deficit auxiliary package

The general Q2/PC2 multi-relief covering theorem remains open. This
package closes the finite deficit-bound audit around it:

- [`DeficitBounds.md`](DeficitBounds.md) is the self-contained formal
  paper note for Q2-04--Q2-08;
- [`DeficitBounds.lean`](DeficitBounds.lean) checks the exact finite
  counterexamples and certificates, and the arithmetic core of the
  corrected finite-cap Q2-04 bound;
- [`Formalization.md`](Formalization.md) states the exact paper/Lean
  boundary.

The exact data and independent UV/Python gate are retained under
[`../../../../research/K3/Q2/`](../../../../research/K3/Q2/).

Nothing here proves \(m=q=1\), \(k=3\), or Conjecture 1.

## Verification

```sh
cd proofs
lake env lean Msverify/K3/Q2/DeficitBounds.lean

cd ..
uv run python research/K3/Q2/verification/deficit_cluster_exact.py
```
