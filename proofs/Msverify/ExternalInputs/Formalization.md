# External-input paper/Lean correspondence

Lean file: [`ExternalInputs.lean`](ExternalInputs.lean)

The file contains no `axiom`, `sorry`, or theorem whose conclusion is one
of the unproved published results. A definition of a proposition is an
interface, not a proof of that proposition.

| Review entry | Lean declaration | Exact coverage |
|---|---|---|
| E01 integral max-flow/min-cut | `STCutCondition`, `stCutCondition_of_flow`, `stFlow_of_galeHoffman` | exact finite integer decision form; necessity is proved; sufficiency is proved only *from* the explicit E02 sufficiency hypothesis |
| E02 Gale--Hoffman | `BoundedTransshipment`, `HoffmanCutCondition`, `boundedTransshipment_implies_cutCondition`, `GaleHoffmanSufficiency` | exact finite-upper-bound statement and proved necessity; `GaleHoffmanSufficiency` is a proposition, not a theorem |
| E03 Morell--Skutella Theorem 4 | `MorellSkutella4` | exact load/convex-combination conclusion for a supplied finite route family; the common-DAG/path-validity hypothesis and universal graph theorem are not encoded, and no proof is supplied |
| E04--E09 | `UpperError`, `StrictUpperError`, `LowerError`, `StrictLowerError`, `TwoSidedError`, `StrictTwoSidedError`, `FactorTwoError`, `CostNoMore` | exact weak/strict error and cost conclusion predicates only; graph-class and universal-existence theorems are not formalized |
| E10 Liu--Reis | `LiuReisStatement` | exact finite existential weighted-chairman conclusion, including assignment constraints, absolute prefix discrepancy, and the sharp constant; the linear-time claim is not encoded and no proof is supplied |
| E11 | `StrictUpperError`, `StrictLowerError` | exact separate strict conclusion predicates only; the transshipment/path-decomposition existence theorems are not formalized |
| E12 | `CapacityViolation` | conclusion predicate only; outerplanarity, cut sufficiency, and unsplittable multicommodity routing are not formalized |

The finite-upper E02 interface omits \(+\infty\) as a Lean value. The
project proof in [`Proof.md`](Proof.md#e02-gale--hoffman-integral-bounded-transshipment)
proves the exact \(+\infty\) extension by a finite big-\(M\) reduction.
The K3 manuscript may therefore use infinite upper bounds on selected arcs,
but this extension is still paper-only.

Consequently none of E01--E12 satisfies the ledger's full-`L` gate. In
particular, `stFlow_of_galeHoffman` does not prove E01 unconditionally, and
the proposition names `GaleHoffmanSufficiency`, `MorellSkutella4`, and
`LiuReisStatement` are not custom axioms or hidden assumptions.
