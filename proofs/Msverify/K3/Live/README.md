# Live \(k=3\) proof architecture

This package records the selected target-rooted route to Conjecture 1 for
three commodities. It is an index and logical assembly note, not a claim
that the route has been completed.

The route is:

1. The divisible case \(d_3\mid d_2\) is closed by the chain-tail theorem.
2. In the open regime \(d_3\nmid d_2\), general joint selection (JS)
   implies a final-good routing.
3. The selected program proposes to prove general JS by the four exhaustive
   parameter regimes
   \[
   (m,q)=(1,1),\quad m=1<q,\quad q=1<m,\quad 2\le m,\ 2\le q.
   \]
4. Only the first of these regimes currently has a conditional assembly:
   CAP-M1 + Q1 + Q2 implies JS at \(m=q=1\). Q1 is proved on paper,
   internally audited, and exactly Lean-verified, with external
   specialist review pending. Q2-01--Q2-04 are fully Lean-verified;
   Q2-09a and fixed-carrier Q2-09b are also Lean-verified. Q2-09 remains open at the
   joint carrier/projection step.

The other three JS regime statements are explicit open leaves. No edge
from the \(m=q=1\) result to general JS is asserted by itself.

Files:

- [`Proof.md`](Proof.md): exact logical architecture, theorem scopes, and
  current gaps.
- [`DependencyAssembly.lean`](DependencyAssembly.lean): the generic
  four-regime and binary case-split logic only.
- [`Formalization.md`](Formalization.md): exact paper-to-Lean boundary.
- [`../../../../REVIEW.md`](../../../../REVIEW.md): checklist for every
  node in the live dependency closure.
- [`../../../../docs/deps.json`](../../../../docs/deps.json):
  machine-readable graph for the same node set.
- [`../../../../research/K3/Q2/HANDOFF.md`](../../../../research/K3/Q2/HANDOFF.md):
  authoritative continuation packet for the open Q2 leaf.

The comprehensive all-results audit, including independent theorems,
refutations, and obsolete proof programs, is preserved under
[`../../../../audits/all-results/`](../../../../audits/all-results/).
