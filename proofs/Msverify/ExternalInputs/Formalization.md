# External-input paper/Lean correspondence

Lean file: [`ExternalInputs.lean`](ExternalInputs.lean)

The file contains no `axiom`, `sorry`, or theorem whose conclusion is one
of the unproved published results. A definition of a proposition is an
interface, not a proof of that proposition.

| Review entry | Lean declaration | Exact coverage |
|---|---|---|
| E01 integral max-flow/min-cut | `STCutCondition`, `IntegralSTFlow`, `stCutCondition_of_flow`, `stFlow_of_cut`, `integralSTFlow_iff_cut` | **full exact verification** of the finite integer decision form: necessity and unconditional sufficiency |
| E02 Gale--Hoffman | `BoundedTransshipment`, `HoffmanCutCondition`, `boundedTransshipment_iff_cutCondition`, `ExtendedHoffmanCutCondition`, `extendedBoundedTransshipment_iff_cut` | **full exact verification** of the finite-upper equivalence and the `+∞` extension |
| E03 Morell--Skutella Theorem 4 | `MorellSkutella4` | exact load/convex-combination conclusion for a supplied finite route family; the common-DAG/path-validity hypothesis and universal graph theorem are not encoded, and no proof is supplied |
| E04--E09 | `UpperError`, `StrictUpperError`, `LowerError`, `StrictLowerError`, `TwoSidedError`, `StrictTwoSidedError`, `FactorTwoError`, `CostNoMore` | exact weak/strict error and cost conclusion predicates only; graph-class and universal-existence theorems are not formalized |
| E10 Liu--Reis | `LiuReisStatement` | exact finite existential weighted-chairman conclusion, including assignment constraints, absolute prefix discrepancy, and the sharp constant; the linear-time claim is not encoded and no proof is supplied |
| E11 | `StrictUpperError`, `StrictLowerError` | exact separate strict conclusion predicates only; the transshipment/path-decomposition existence theorems are not formalized |
| E12 | `CapacityViolation` | conclusion predicate only; outerplanarity, cut sufficiency, and unsplittable multicommodity routing are not formalized |

The E02 extended interface represents \(+\infty\) by `none` in
`ExtendedUpper = Option ℤ`. A cut with an infinite-upper outgoing arc is
automatic; every other cut sums its finite upper bounds.
`extendedBoundedTransshipment_iff_cut` proves the finite big-\(M\) reduction
and the converse, so the K3 manuscript's use of infinite uppers is no
longer paper-only.

E01 satisfies the ledger's full `L` and `C` gates. Its proof is implemented
in `../Shared/FiniteRelation.lean` and
`../Shared/IntegralMaxFlow.lean`: finite capacity-box maximization, simple
residual-chain augmentation, and extraction of the saturated reachable cut
are all proved in Lean. `#print axioms` for `integralSTFlow_iff_cut` reports
exactly `propext`, `Classical.choice`, and `Quot.sound`.

E01 and E02 satisfy the full `L` and `C` gates. E03--E12 do not yet satisfy
the full-`L` gate. `MorellSkutella4` and `LiuReisStatement` remain
interfaces, not custom axioms or hidden assumptions.
