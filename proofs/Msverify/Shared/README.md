# Shared formal foundation

These modules provide definitions and small general lemmas reused by
the proof packages:

- `Basic.lean`: divergence of an arc function;
- `DirectedCuts.lean`: directed cut definitions and the crossing
  identity;
- `FiniteSumEquality.lean`: equality from pointwise and summed
  inequalities;
- `FiniteRelation.lean`: cycle erasure for relation chains, preserving
  endpoints and consecutive edges;
- `FiniteProbability.lean`: explicit finite convex combinations and their
  composition;
- `IntegralMaxFlow.lean`: the unconditional finite integral
  max-flow/min-cut sufficiency theorem, including residual augmentation;
- `IntegralTransshipment.lean`: finite and \(+\infty\)-upper
  Gale--Hoffman equivalences via an explicit auxiliary network and big-\(M\)
  reduction;
- `SSUF.lean`: finite DAG, directed-path, multiflow, routing, and load
  definitions with parallel-arc identity;
- `IntegralFlowDecomposition.lean`: explicit floor/ceiling convex
  decomposition derived from integral Gale--Hoffman;
- `DAGPathExtraction.lean`: positive-flow path extraction and peeling in a
  ranked DAG.

The declarations remain in namespace `Msverify`; only their module
paths changed during repository organization.

The K3-specific Stage 1 definitions and theorems built on this shared
layer are packaged in [`../Foundations/`](../Foundations/).
