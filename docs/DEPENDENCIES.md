# Live \(k=3\) dependency graph

Machine-readable form: [`deps.json`](deps.json).

Checklist with the same node set: [`../REVIEW.md`](../REVIEW.md).

Comprehensive former graph:
[`../audits/all-results/deps-all-results.json`](../audits/all-results/deps-all-results.json).

## Semantics

The root is Q2-14, Conjecture 1 for \(k=3\). An edge
\([X,Y]\) means that discharging \(X\) in the selected proof route
requires \(Y\). Every dependency group currently has `kind: "all"`.

Alternative sufficient routes are deliberately not unioned into this
graph: doing so would incorrectly make every alternative look necessary.
They are indexed in
[`../audits/all-results/ALTERNATIVE-ROUTES.md`](../audits/all-results/ALTERNATIVE-ROUTES.md).

The graph contains 64 nodes and 139 distinct edges. Every node is reachable
from the root, the graph is acyclic, and its maximum dependency depth is
15. “Fifteenth-order” here is an observed graph depth, not a cutoff:
future dependencies are included regardless of depth.

## Top-level architecture

```text
Q2-14  Conjecture 1 for k=3
├── A01  divisible/nondivisible partition
├── B05  chain-tail/open-regime reduction
│   └── B04 ─ B02 ─ {B01, E03}
├── A02  JS witness implies final-good routing
│   └── K10 ─ {K08, K09 ─ K13}
└── Q2-12  general open-regime JS
    ├── A03  four-regime logical assembly
    ├── Q2-11   JS(m=1,q=1)
    │   ├── Q2-10  conditional assembly
    │   ├── K37    CAP-M1
    │   ├── Q1-24  Q1
    │   └── Q2-09  Q2/PC2 carrier/labeling selection
    │       ├── Q2-09a  ENTRY-COUNT + shifted residual     LEAN-VERIFIED
    │       └── Q2-09b  fixed-carrier path rounding        LEAN-VERIFIED
    ├── Q2-11b  JS(m=1,q≥2)       OPEN, no assembly
    ├── Q2-11c  JS(m≥2,q=1)       OPEN, no assembly
    └── Q2-11d  JS(m≥2,q≥2)       OPEN, no assembly
```

The three rightmost open leaves are not consequences of Q2-11. Closing Q2
would close only the first scoped branch.

## Conditional-theorem convention

Q2-10 is the proved-on-paper implication
\[
\mathrm{CAP\!-\!M1}\land\mathrm{Q1}\land\mathrm{Q2}
\Longrightarrow\mathrm{JS}(m=q=1).
\]

Its proof dependencies are K11, K12, K19, and K21. The node Q2-11 depends
on Q2-10 plus the three antecedents K37, Q1-24, and Q2-09. This separation
prevents a proved conditional implication from being mislabeled as
depending for its own proof on an open theorem.

The same principle applies to A02 and A03:

- A02 proves the implication from a JS witness to final-goodness; Q2-14
  separately requires the truth of general JS.
- A03 proves the four-regime logical assembly; Q2-12 separately requires
  all four scoped JS statements.

## Exact open frontier

The selected route has four mathematical leaves:

1. Q2-09: multi-relief covering at \(m=q=1\);
2. Q2-11b: JS at \(m=1,q\ge2\);
3. Q2-11c: JS at \(m\ge2,q=1\);
4. Q2-11d: JS at \(m\ge2,q\ge2\).

Q1 is not an open mathematical leaf: its paper proof is internally
audited and its exact graph-level all-length statements now close the
`L` and `C` gates in Lean. External specialist review remains pending
and is not claimed. Q2-01--Q2-04 and Q2-09a are certified:
their fixed-path equivalence quantifies every finite-cap cut, and Q2-03's
sixteen source/terminal placements are graph-level Lean-verified.
Q2-09a supplies an integral path-independent residual flow after
reserving one lower unit on every positive-lower arc. Q2-09b is
adversarially audited and Lean-verified: a fixed integral carrier with a
nonempty fractional \(t_3\)-labeling fiber already admits one integral
path. The remaining Q2-09 gap is existence of such an
integral carrier. The exact asymmetric and symmetric lower-deficit
blue-overlap inequalities, blue mass/support consequences, and pairwise
directed comparability of deficient arcs are also paper-proved and
Lean-verified inside the Q2-09 research package. The witnessing blue
commodity/path may depend on the arc pair. These are internal
auxiliaries, not new dependency nodes, because they do not discharge
fractional labelled feasibility or integral projection. The latter now
has an exact projected cut description whose only genuine rows exclude
a sole load-two mid exit across a special terminal cut, but boxed
integrality remains unproved and the combined cut function is not
submodular.
Exact positive controls also refute arbitrary
Q2-09a-residual completion and forced-arc cardinality as a complete
tie-breaking rule. A positive-support control refutes the stronger
claim that every minimum-doubled-mid carrier is labelable; existence of
some labelable minimizer and the lexicographic red-box-overlap tie-break
remain open. Another positive-support control refutes universal
labelability when the full red-box distance is minimized globally
without first minimizing doubled-mid count.
Another exact control refutes minimizing distance to the normalized
aggregate \(p_1+p_2+p_3\), even in the existential form.
An exact Q2-feasible control also refutes any construction that freezes
even one original normalized marginal. Relaxed CAP/Farkas controls
further refute deriving fractional
labelability from only the base lower/class rows, the first three
progressive local rows, or the older discounted support row. Bounded
UNSAT support for the base rows plus the stronger blue-excess row, even
without separately requiring CAP on the canonical topologies through
seven vertices, is computational evidence only and adds no dependency
edge.
See the exact continuation packet
[`../research/K3/Q2/HANDOFF.md`](../research/K3/Q2/HANDOFF.md).

## Machine invariants

[`../tools/validate_live_dependency_graph.py`](../tools/validate_live_dependency_graph.py)
checks:

- valid JSON and declared root;
- every edge endpoint exists;
- dependency groups and edges encode exactly the same pairs;
- no duplicate edges or duplicate group targets;
- acyclicity;
- every node is reachable from Q2-14;
- every live graph ID appears in `REVIEW.md`;
- no archived H-node, false node, or obsolete node enters the graph;
- all referenced Markdown/Lean paths exist.
