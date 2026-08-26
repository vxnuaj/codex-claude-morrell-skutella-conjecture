# Formalization boundary for the live architecture

| Paper item | Lean declaration | Coverage |
|---|---|---|
| Four positive-\((m,q)\) regimes are exhaustive | `of_four_positive_regimes` | Full generic natural-number case split |
| Four scoped predicates imply the unrestricted positive-\((m,q)\) predicate | `of_four_regime_proofs` | Full generic logical assembly |
| Divisible/open cases cover an arbitrary instance | `of_binary_cases` | Full generic classical case split |
| Demand definitions and positivity of \(m,q\) | Foundation declarations linked from `../Core/Formalization.md` | Existing project formalization |
| Theorem B, chain-tail case | `conjectureOne_of_chainTail` | Existing full theorem with MS4 explicit |
| JS witness implies final-good routing | Core damage/lower-side/sufficiency declarations | Component theorems are Lean-verified; no single exact JS wrapper exists |
| Exact Conjecture JS statement | none | Markdown only; open |
| Q1 | `K3.Q1.lemmaOM` | Full graph-level S2X-q1 and PC1(d) carrier conjunction; pending external specialist review |
| Q2-01--Q2-04 and Q2-09a | Q2 package declarations | Full graph-level Lean verification |
| Q2-09b fixed-carrier rounding | `K3.Q2.FixedCarrier.fractionallyLabelable_iff_exists_carrierPath` | Exact fixed-carrier fractional/path-labelability equivalence |
| Q2-09 | none | Open joint carrier/projection theorem |
| Three non-\((1,1)\) JS regime leaves | none | Open |
| Conjecture 1 for \(k=3\) | none | Open |

`DependencyAssembly.lean` proves only the propositional and
natural-number assembly skeleton. It does not define or assume JS, Q2, or
Conjecture 1, and it exports no axiom standing for an open result.
