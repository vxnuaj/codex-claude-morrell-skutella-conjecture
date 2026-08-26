# Exact target-rooted architecture for \(k=3\)

## 1. Scope and notation

Fix the three-commodity instance and notation from
[`../Core/Proof.md`](../Core/Proof.md): a finite single-source DAG,
positive demands \(d_1\ge d_2\ge d_3\), a fixed fractional commodity
decomposition, and the derived integers \(m,q\). In the nondivisible
open regime, \(m,q\ge1\).

This note records implications only. It never replaces a sufficient
condition by an equivalent reformulation.

## 2. Divisible versus open regime

Exactly one of \(d_3\mid d_2\) and \(d_3\nmid d_2\) holds.

- If \(d_3\mid d_2\), Theorem B applies because the two smallest demands
  form a divisibility chain.
- If \(d_3\nmid d_2\), the instance is in the open regime treated by the
  JS program.

Therefore Theorem B together with a proof of the open-regime \(k=3\)
statement proves the unrestricted \(k=3\) theorem.

## 3. JS is sufficient in the open regime

Conjecture JS is stated exactly in
[`../../../../research/K3/JointSelection.md`](../../../../research/K3/JointSelection.md).
Its witness consists of an integral carrier and three labelled paths
satisfying the lower window, domination, and four sharing-threshold
conditions.

The damage characterization, units-of-\(n\), repaired lower-side theorem,
and raw sufficiency theorem prove:

> For each fixed open-regime instance and fractional flow, a JS witness
> yields a final-good unsplittable routing.

Thus universal open-regime JS implies Conjecture 1 for \(k=3\) in the
open regime. No converse is claimed.

## 4. Exhaustive JS regime split

For positive integers \(m,q\), exactly one of the following four
conditions holds:

1. \(m=1\) and \(q=1\);
2. \(m=1\) and \(2\le q\);
3. \(2\le m\) and \(q=1\);
4. \(2\le m\) and \(2\le q\).

Consequently, proving JS in all four regimes proves general open-regime
JS. The logical partition is Lean-verified in
[`DependencyAssembly.lean`](DependencyAssembly.lean). The connection
from the demand-derived values to positive \(m,q\) is part of the
foundation range lemmas.

This is an AND assembly: all four scoped theorems are required by this
selected case-split route.

## 5. Current status of the four leaves

### 5.1 \(m=q=1\)

The audited conditional implication is
\[
 \mathrm{CAP\!-\!M1}\land\mathrm{Q1}\land\mathrm{Q2}
 \Longrightarrow \mathrm{JS}(m=q=1).
\]

Q1 is proved on paper, internally audited, and exactly graph-level
Lean-verified; external specialist review remains pending. Q2-01--Q2-04
and Q2-09a are fully Lean-verified. Q2-09b is adversarially audited and
Lean-verified: fractional labelability of a fixed integral carrier
rounds to one path. The simultaneous Q2-09 theorem is still open because
existence of a suitable integral carrier is not proved. Hence
\(\mathrm{JS}(m=q=1)\) is open. The exact continuation
state is
[`../../../../research/K3/Q2/HANDOFF.md`](../../../../research/K3/Q2/HANDOFF.md).

### 5.2 \(m=1,\ q\ge2\)

The scoped JS theorem is open. The old S2X simultaneous-cap statement is
false and is not a dependency. No complete replacement assembly is
currently recorded.

### 5.3 \(m\ge2,\ q=1\)

The scoped JS theorem is open. The old simultaneous-cap extension
NEG-V1 is false and is not a dependency. K43--K45 are possible research
targets, not established prerequisites.

### 5.4 \(m\ge2,\ q\ge2\)

The scoped JS theorem is open. V1Q2 supplies a carrier cap theorem, but no
audited implication from that theorem to the full scoped JS statement is
present. It is therefore not inserted as a dependency.

## 6. Exact conclusion

The selected route is incomplete in four places:

1. Q2, which blocks the \(m=q=1\) leaf;
2. JS for \(m=1,\ q\ge2\);
3. JS for \(m\ge2,\ q=1\);
4. JS for \(m\ge2,\ q\ge2\).

Closing Q2 alone would prove only the first leaf. It would not prove
general JS or \(k=3\).
