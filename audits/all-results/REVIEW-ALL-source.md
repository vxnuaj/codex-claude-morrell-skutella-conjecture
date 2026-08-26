# Mathematical review and formalization ledger

Snapshot: 2026-07-24, branch `repo-reorganization`, base commit
`69ddd69`.

This is the canonical work queue for reviewing the mathematics in this
repository. It does **not** promote computational evidence to proof and it
does **not** claim that the \(k=3\) case or Conjecture 1 is solved.

## Executive verdict

- **Conjecture 1 for \(k=2\)** is proved on paper with sufficient
  confidence, conditional only on the published Morell--Skutella Theorem 4.
  `conjectureOne_k2` now verifies the complete finite ranked-DAG theorem
  from explicit commodity path decompositions; MS4 remains an explicit
  theorem premise.
- **Stage 0 (E01--E12) is certified.** E01 and E02 are both
  externally certified classical results and self-containedly proved and
  fully Lean-verified here. E03--E12 are accepted as externally certified
  published research: their exact statements, hypotheses, scopes, sources,
  and downstream uses have been checked.
  Reproducing or Lean-formalizing those published proofs is deliberately
  outside this repository's action queue. The canonical boundary package is
  [`proofs/Msverify/ExternalInputs/`](proofs/Msverify/ExternalInputs/).
- **The external-literature audit covers every stage, not just Stage 0.**
  F02 (DAG flow decomposition) and B15a (the cost/convex-hull separation
  equivalence) are the exact published matches outside Stage 0. No other
  Stage 2--6 result has an exact published proof or refutation in the
  checked local or online literature; related, weaker, stronger,
  conditional, or merely announced results do not receive external
  certification.
- **Stage 1 is closed.** F01 and F03--F11 now have complete formal
  Markdown proofs and exact full Lean formalizations; F02 is the
  action-closed published path-decomposition input and remains an explicit
  theorem argument. Dependency recomputation retires obsolete F12--F14 as
  N/A rather than treating dead machinery as missing formalization.
- **Stage 2 is closed.** Every B01--B17 entry has been audited
  sequentially. Each closed project-owned result has a formal Markdown
  proof/refutation and exact full Lean verification, including the general
  residual formula, literal strict Corollary D, the full \(q\)-parameter
  and sharp floor estimate in D′, an honest transition-DAG proof of B09,
  the feasible fractional cost instance, and B15's literal convex-hull
  refutation. B09a and B11a remain open; B15a is externally certified and
  action-closed.
- **Stage 4 is closed as a historical audit.** H01--H29 have been
  reviewed sequentially. Every surviving true lemma and every precisely
  stated false claim has a self-contained Markdown proof or exact
  refutation, a zero-`sorry` Lean verification, and an independent exact
  arithmetic gate where a finite certificate is involved. Under-specified
  algorithms and abandoned proof architectures are retired with explicit
  N/A gates; none is a dependency of the live joint-selection program.
  The canonical package is
  [`proofs/Msverify/K3/Historical/`](proofs/Msverify/K3/Historical/).
- **Corrected Theorem F′ is formally Lean-verified.** The fresh audit found
  that the original theorem was false as written, not merely underproved:
  its unconditional \(w+\ell\) bound, width lower bound, “nearest grid”
  gloss, and joint-gap/fixed-peel interpretation all fail. The replacement
  proves every upper/lower membership case from
  \(w+\ell\le\rho _2<e_3\). Its conditional constrained-rounding
  implication is also verified; universal coupled feasibility remains
  open.
- **The core \(k=3\) support layer contains many sound paper lemmas.**
  FINAL-CAP and its thin co-location corollary are now fully
  graph-level Lean-verified in both carrier regimes, after the earlier
  independent adversarial reviews. These results do not prove joint path
  selection.
- **Q1 (S2X-\(q=1\) plus PC1(d)) is proved on paper and internally
  audited, but still needs external specialist review and full Lean
  formalization.**
- **Q2/PC2 is open.** It is the only open dependency in the present
  \(m=q=1\) conditional assembly, but it may contain the full difficulty.
- The exact `nu3-ferry` witness refutes the proposed **deficit-one** lemma.
  A newly rationalized 21-vertex DAG-flow witness exactly refutes the
  **deficit-two** replacement as well. Neither finite witness proves the
  repository's stronger sentence “no constant deficit bound exists”; the
  precisely quantified absolute-constant question remains open.
- **\(k=3\) is open; the general conjecture is open.** Native no-gap and
  joint selection are sufficient routes only. Their converses are not known.
- The Lean project compiles without `sorry` or project-defined axioms. It
  fully verifies the live Stage 1 foundations, every closed
  project-owned Stage 2 result, and all 34 Stage 3 entries classified
  proven or false through K42. Obsolete Stage 3 items are explicitly N/A.
  It also verifies every applicable Stage 4 historical lemma or exact
  refutation, and the finite-graph
  Q2-04x/Q2-05/Q2-06/Q2-07 certificates, but remains deliberately
  partial for the later K3/Q1/Q2 program. K43--K45 have exact
  definition-only Lean encodings and no proof declarations; K46 is
  unformulated history. `OpenObligations.lean` proves only a registry
  marker `True`; it does not prove any open proposition.

Ledger primary-status count: **179 distinct results** after
deduplication—67 project results proven with sufficient confidence, 12
results accepted primarily through external certification, 16 requiring
fresh review, 18 open, 24 false, and 42 obsolete. Separately, **14 entries
carry external certification**: E01 and E02 are counted among the 67
project results because they are also fully proved and Lean-verified here;
E03--E12, F02, and B15a are the 12 external-action-closed entries. These
counts classify mathematical statements, not files; different write-ups
of the same theorem are intentionally one result. The former 178 count
incorrectly bundled B15a's true published equivalence with B15's
repository-certified refutation.

## How to read every checklist

Every distinct mathematical result is listed once even when it occurs in
several documents. Aliases and duplicate write-ups are named in the result's
source line.

- `S` — the exact quantified statement and hypotheses are fixed.
- `D` — dependencies and downstream uses have been audited.
- `A` — an adversarial proof review or a genuine falsification attempt has
  been performed. Finite computation may satisfy this review gate but never
  the proof gate.
- `M` — a rigorous, self-contained proof or refutation exists in a Markdown
  proof note. A complete section in a canonical proof compendium counts;
  an inventory label, proof sketch, code-only certificate, or historical
  assertion does not.
- `L` — Lean proves the exact full mathematical statement. A scalar body,
  one direction, one part, an explicit theorem hypothesis, or a `True`
  registry marker does not count.
- `C` — final repository certification. For a true claim this requires all
  applicable proof gates, including exact full Lean; for a false claim it
  requires a fully documented and Lean-checked counterexample/refutation.
- `X` — external certification. The exact statement, hypotheses, scope,
  source location, and dependency use have been checked against an
  identified published research source. For an external-only result, `X`
  replaces the project-owned `M`/`L`/`C` gates; a result may carry both
  `X` and the project gates when it was independently proved here. `X`
  alone does **not** claim that this repository reproduces the proof or
  that Lean verifies it.

Thus “proved with sufficient confidence” is an internally audited,
paper-level mathematical judgment, while an unchecked `C` records remaining
project work. For a false claim, `M` means a standalone formal refutation
rather than a proof of the false statement. A blue `🔵` header identifies an
externally certified published result that is retained as a dependency or
boundary fact but is not an action item. A combined `🟢🔵` header means the
result is both externally certified and completely certified by this
repository.

Status vocabulary used below is exactly:

- **Proven with sufficient confidence** — complete paper argument audited,
  or a project-owned theorem whose complete proof has been audited.
- **Externally certified (published research)** — an explicitly identified
  published theorem whose exact statement and scope have been checked and
  which is accepted as an external input without project reproduction.
- **Requires fresh review** — a plausible complete argument exists, but a
  defect, compression, or unmet review gate prevents the stronger label.
- **Open** — no complete proof or exact refutation is present.
- **False** — an exact counterexample or a direct logical counterexample is
  present.
- **Obsolete** — superseded or withdrawn; truth is stated separately where
  useful, but the claim must not be used as a live dependency.

## External-literature certification audit — all stages

Every stage was screened against the directly inspected reference corpus
and the reconciled literature sweeps in
[`docs/LITERATURE.md`](docs/LITERATURE.md). On 2026-07-24 that audit was
expanded beyond the repository: current arXiv and publisher records,
distinctive statement/formula searches, author publication lists, the
Morell thesis repository, and citation trails from the principal papers
were checked online. Certification requires an exact implication with
matching hypotheses; resemblance, use of a classical technique,
computational support, an internal/external model review, or a public
announcement is insufficient. A negative search result is not a proof that
no paper exists, so every “no match” below is a dated literature-audit
conclusion rather than a mathematical theorem.

| Stage | Externally certified IDs | Audit disposition |
|---|---|---|
| 0 | E01--E12 | Twelve exact classical or published boundary results; E01/E02 are also fully proved in this repository. |
| 1 | F02 | Classical directed-flow decomposition specializes exactly to the finite-DAG single-\(s\), single-\(t\) statement and its arc-load corollary. The checked source is outside the repository corpus. |
| 2 | B15a | The finite-dimensional separation equivalence is published. B01--B13 and B17 otherwise remain repository-specific with no exact match found. B14--B16's refutation/finite-instance claims arise from a public announcement and direct repository verification, not a paper or peer-reviewed source. |
| 3 | none | The carrier, safety, cap, and selection statements are repository-specific refinements or open/false variants. |
| 4 | none | These are project proof attempts, local lemmas, and refutations, not published theorems. |
| 5 | none | Q1 is an internally audited paper proof pending external specialist review; review is not publication or external certification. |
| 6 | none | Q2/PC2 and the conjectures are internal reductions, finite certificates, or open statements. |

The online expansion found Khan--Tomescu's
[published DAG flow-decomposition statement](https://doi.org/10.4230/LIPIcs.ESA.2022.72)
for F02 and the Martens--Salazar--Skutella
[separation argument](https://doi.org/10.1007/978-3-540-75520-3_36)
used in B15a. The latter paper's rounded-demand theorem is not an exact
match for B01--B09. The
[2025 Morell thesis](https://depositonce.tu-berlin.de/items/5fc68eb8-19cb-424b-938d-81eb70ac2501)
repeats the published one-sided, divisibility-chain, and factor-two results
already covered by E03--E06; it supplies no further exact match. Current
official author/publication pages and the located 2025--2026 papers
likewise led only to E07--E12, not to the repository's Theorems A--F′ or
its \(k=3\)/Q1/Q2 claims.

For B14 and B15, the *formulations* of the Goemans cost conjecture and
Morell--Skutella Conjecture 2 occur in published literature. B15a now
separately records the true published convex-separation equivalence. The
**refutations** classified by B14 and B15 do not yet have a qualifying
published source and therefore receive no `X`. Likewise, a published
theorem used as a dependency does not externally certify a new theorem
derived from it: in particular, E03 does not certify B02--B08.

## Dependency-ordered result ledger

### Stage 0 — external inputs and published boundary results

Stage 0 is closed. E01 and E02 are green-and-blue because both their
external sources and their project proofs/exact full Lean gates are
certified. E03--E12 are blue because their published statements are
externally certified. They are documentation and dependency records, not
pending proof or formalization tasks.

#### 🟢🔵 E01. Integral max-flow/min-cut

**Status:** Proven with sufficient confidence, formally Lean-verified, and
externally certified (published research).
The exact finite integer-capacity decision form used by two-path selection
has a self-contained augmenting-path proof and an unconditional exact Lean
proof.

**Sources/dependencies:** cited by Theorem TP in
[`proofs/Msverify/K3/Core/Proof.md`](proofs/Msverify/K3/Core/Proof.md);
formal statement, proof, and scope audit in
[`proofs/Msverify/ExternalInputs/Proof.md`](proofs/Msverify/ExternalInputs/Proof.md#e01-integral-max-flowmin-cut).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C · [x] X

**Lean:** `STCutCondition` and `IntegralSTFlow` are the exact finite
interfaces. `stCutCondition_of_flow` proves necessity; `stFlow_of_cut`
proves sufficiency without E02; and `integralSTFlow_iff_cut` proves the
exact equivalence. The underlying finite maximal-flow, simple residual-chain
augmentation, and saturated-cut arguments are in
`Shared/IntegralMaxFlow.lean`; cycle erasure is in
`Shared/FiniteRelation.lean`. `#print axioms` reports only `propext`,
`Classical.choice`, and `Quot.sound`.
**Missing:** none.

#### 🟢🔵 E02. Gale--Hoffman integral transshipment feasibility

**Status:** Proven with sufficient confidence, formally Lean-verified, and
externally certified (published research).
For integral lower/upper
bounds and integral supplies, the exact cut conditions are necessary and
sufficient and admit an integral solution. The project note includes a
sign-checked proof and the finite big-\(M\) reduction for \(+\infty\) upper
bounds.

**Sources/dependencies:** Theorem H in
[`proofs/Msverify/K3/Core/Proof.md`](proofs/Msverify/K3/Core/Proof.md);
used by L1, L1′, M, FC, V1Q2, CAP-M1, and the PC2 fixed-path reduction.
The exact source is Schrijver (2003), Theorem 11.2 and Corollary 11.2f;
formal note in
[`proofs/Msverify/ExternalInputs/Proof.md`](proofs/Msverify/ExternalInputs/Proof.md#e02-gale--hoffman-integral-bounded-transshipment).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C · [x] X

**Lean:** `BoundedTransshipment`, `HoffmanCutCondition`, and
`boundedTransshipment_implies_cutCondition` are exact for finite upper
bounds. `galeHoffmanSufficiency` inhabits the formerly bare proposition,
and `boundedTransshipment_iff_cutCondition` proves the exact finite
equivalence. `ExtendedUpper` represents \(+\infty\) by `none`;
`extendedBoundedTransshipment_iff_cut` proves the exact extension using the
verified finite big-\(M\) reduction. The reduction and every augmented-cut
case are in `Shared/IntegralTransshipment.lean`. `#print axioms` reports
only `propext`, `Classical.choice`, and `Quot.sound`.
**Missing:** none.

#### 🔵 E03. Morell--Skutella Theorem 4 (MS4)

**Status:** Externally certified (published research).
For a real divisibility chain of demands, the cited theorem supplies a convex
combination of unsplittable flows within the two-sided largest-chain-demand
box.

**Sources/dependencies:** exact statement transcribed in
[`proofs/Msverify/EstablishedBounds/Proof.md`](proofs/Msverify/EstablishedBounds/Proof.md)
and [`proofs/Msverify/K2/Proof.md`](proofs/Msverify/K2/Proof.md); the project
records direct verification against the published PDF. It is the external
input to the residual-riding construction and hence Theorems A--D′. The
exact scope audit is
[`proofs/Msverify/ExternalInputs/Proof.md`](proofs/Msverify/ExternalInputs/Proof.md#e03-morell--skutella-theorem-4).

**External certification:** [x] S · [x] D · [x] A · [x] X

**Lean:** `MorellSkutella4` records the exact load/convex-combination
conclusion for a supplied finite route family. It does not encode the
common-DAG/path-validity hypothesis or the universal graph theorem, and K2
still supplies its per-arc consequence as an explicit hypothesis.
**Project action:** none. MS4 remains an explicit published dependency;
the interface is not represented as an internal Lean proof.

#### 🔵 E04. Dinitz--Garg--Goemans one-sided upper theorem

**Status:** Externally certified (published research).
The published background result states that
an unsplittable flow satisfies \(y_a\le x_a+d_{\max}\) on every arc.

**Sources/dependencies:** [`docs/PROBLEM.md`](docs/PROBLEM.md) §5.1 and the
reference ledger. The exact strict source theorem and its weaker repository
form are distinguished in the
[`external-input note`](proofs/Msverify/ExternalInputs/Proof.md#e04-dinitz--garg--goemans-upper-side-theorem).
It is contextual, not a dependency of the new proofs.

**External certification:** [x] S · [x] D · [x] A · [x] X
**Project action:** none. The Lean package records only the exact
upper-error predicate, by design.

#### 🔵 E05. Morell--Skutella one-sided lower theorem and essential tightness

**Status:** Externally certified (published research).
The published background result states that
there is an unsplittable \(y\) with \(y_a\ge x_a-d_{\max}\), and the
one-sided error is essentially tight.

**Sources/dependencies:** [`docs/PROBLEM.md`](docs/PROBLEM.md) §5.2 and the
[`external-input note`](proofs/Msverify/ExternalInputs/Proof.md#e05-morell--skutella-lower-side-theorem-and-tightness).

**External certification:** [x] S · [x] D · [x] A · [x] X
**Project action:** none. The theorem and tightness construction are
accepted from the cited publication.

#### 🔵 E06. Morell--Skutella simultaneous factor-two theorem

**Status:** Externally certified (published research).
The published background result states that
\(x_a/2-d_{\max}\le y_a\le2x_a+d_{\max}\).

**Sources/dependencies:** [`docs/PROBLEM.md`](docs/PROBLEM.md) §5.3 and the
[`external-input note`](proofs/Msverify/ExternalInputs/Proof.md#e06-morell--skutella-simultaneous-factor-two-theorem).

**External certification:** [x] S · [x] D · [x] A · [x] X
**Project action:** none. The result is accepted from the cited
publication.

#### 🔵 E07. Planar single-source theorem

**Status:** Externally certified (published research).
Conjecture 1 holds on planar single-source DAGs; the cost-preserving planar
variant uses \(2d_{\max}\) additive error.

**Sources/dependencies:** [`docs/PROBLEM.md`](docs/PROBLEM.md) §5.5 and
[`docs/LITERATURE.md`](docs/LITERATURE.md). It justifies the necessary
nonplanarity of any counterexample. Exact rational/real and cost scopes are
in the
[`external-input note`](proofs/Msverify/ExternalInputs/Proof.md#e07-planar-single-source-theorem).

**External certification:** [x] S · [x] D · [x] A · [x] X
**Project action:** none. The planar theorems are accepted from the cited
publication.

#### 🔵 E08. Series-parallel multiflow theorem

**Status:** Externally certified (published research).
Every fractional multiflow on a series-parallel digraph is a convex
combination of unsplittable multiflows with strict error below
\(d_{\max}\).

**Sources/dependencies:** [`docs/PROBLEM.md`](docs/PROBLEM.md) §5.6 and
[`docs/LITERATURE.md`](docs/LITERATURE.md). It excludes
series-parallel counterexamples. The aggregate-load/strict-inequality scope
is fixed in the
[`external-input note`](proofs/Msverify/ExternalInputs/Proof.md#e08-series-parallel-multiflow-theorem).

**External certification:** [x] S · [x] D · [x] A · [x] X
**Project action:** none. The directed series-parallel result is accepted
from the cited publication.

#### 🔵 E09. Cost transfer from Conjecture 1

**Status:** Externally certified (published research).
This is a published conditional theorem: Conjecture 1 would imply a
cost-preserving result with two-sided additive error \(2d_{\max}\). It does
not assert that Conjecture 1 itself is true.

**Sources/dependencies:** [`docs/PROBLEM.md`](docs/PROBLEM.md) §5.7 and
[`docs/LITERATURE.md`](docs/LITERATURE.md); exact algorithmic hypothesis,
nonnegative-cost scope, and conclusion in the
[`external-input note`](proofs/Msverify/ExternalInputs/Proof.md#e09-conditional-cost-transfer).

**External certification:** [x] S · [x] D · [x] A · [x] X
**Project action:** none. The conditional implication is accepted from the
cited publication.

#### 🔵 E10. Liu--Reis parallel-prefix bound

**Status:** Externally certified (published research).
The exact scope is the weighted-chairman/parallel-prefix family, not the
general DAG conjecture.

**Sources/dependencies:** [`docs/LITERATURE.md`](docs/LITERATURE.md). It
inspired the historical EDF and ordered-prefix architectures but is not a
logical input to the current Q1 proof. Exact assignment constraints and the
sharp constant are in the
[`external-input note`](proofs/Msverify/ExternalInputs/Proof.md#e10-liu--reis-weighted-chairman--parallel-prefix-theorem).

**External certification:** [x] S · [x] D · [x] A · [x] X

**Lean:** `LiuReisStatement` records the exact finite theorem statement but
has no proof.
**Project action:** none. The theorem is accepted from the cited
publication; its Lean declaration is a statement interface only.

#### 🔵 E11. Unsplittable transshipment one-sided theorems

**Status:** Externally certified (published research).
Direct PDF inspection verifies an upper routing
\(y^+_a<x_a+d_{\max}\) and a generally different lower routing
\(y^-_a>x_a-d_{\max}\). They are not a simultaneous two-sided theorem.

**Sources/dependencies:** [`docs/LITERATURE.md`](docs/LITERATURE.md),
Debgupta--Morell--Skutella, ICALP 2026, Theorems 3 and 6 and Remark 5;
exact note
[`here`](proofs/Msverify/ExternalInputs/Proof.md#e11-unsplittable-transshipment-one-sided-theorems).
This is contextual and unused downstream.

**External certification:** [x] S · [x] D · [x] A · [x] X
**Project action:** none for these published one-sided results.
Simultaneous two-sided transshipment rounding is a different statement and
remains open.

#### 🔵 E12. Outerplanar cut-condition congestion bounds

**Status:** Externally certified (published research).
The current bound is \(2d_{\max}\). The earlier \(18d_{\max}/5\) theorem is
valid but superseded, not the current frontier. The current paper also
proves the lower bound \(4/3-\varepsilon\).

**Sources/dependencies:** [`docs/LITERATURE.md`](docs/LITERATURE.md),
Alemán Espinosa--Schlomberg, ICALP 2026, Theorems 1 and 2; predecessor
Alemán-Espinosa--Kumar, IPCO 2025, Theorem 3.1. Exact statements and scope
are in the
[`external-input note`](proofs/Msverify/ExternalInputs/Proof.md#e12-outerplanar-cut-condition-congestion-bounds).
The result is orthogonal and unused.

**External certification:** [x] S · [x] D · [x] A · [x] X
**Project action:** none. The outerplanar bounds are accepted from the
cited publications.

### Stage 1 — definitions and elementary flow infrastructure

Stage 1 is closed. F01 and F03--F11 have complete formal Markdown proofs
and exact full Lean formalizations. F02 remains a blue, action-closed
published input whose exact witness is passed explicitly to Lean theorems.
The dependency audit retires F12--F14 as N/A—obsolete; their paper and
review history remains intact, but empty Lean gates are no longer shown as
work items. A green `🟢` header marks a project-certified live result, and
`🗃️` marks a dependency-audited retirement.

The canonical package is
[`proofs/Msverify/Foundations/`](proofs/Msverify/Foundations/).

#### 🟢 F01. D0 definitions and the fixed-decomposition convention

**Status:** Proven with sufficient confidence and fully Lean-verified as
definitions and their required range lemmas. This includes the exact finite
multigraph/DAG/path model, cuts, divergence, the floor chain,
\(c,q,m,\rho_1,\rho_2\), the fixed commodity decomposition, \(p_i\),
\(x'\), \(w,\ell\), discounted and undiscounted integer windows, supplies,
thinness, routed loads, and final-goodness. Every window uses the same fixed
decomposition.

**Sources/dependencies:** Core §0,
[`audits/global/INVENTORY.md`](audits/global/INVENTORY.md) D0, and
[`Foundations/Proof.md` §1](proofs/Msverify/Foundations/Proof.md#1-f01-finite-model-and-fixed-decomposition).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `Shared/SSUF.lean`, `Foundations/Definitions.lean`, and
`K3FractionalFlow.discountedLower_le_undiscountedLower` encode the complete
D0 block and all floor/range facts used downstream.
**Missing:** none.

#### 🔵 F02. Path decomposition and the arc-load bound (F1 / K2 Lemma 2.1)

**Status:** Externally certified (published research), and independently
reproved on paper in this repository. For distinct source and sink, every
nonnegative conservative single-source/single-sink flow on a finite DAG
decomposes into weighted directed paths; hence an arc load is at most the
flow value. F01 supplies \(s\ne t_i\) in every K3 use.

**Sources/dependencies:** Core Lemma F1 and K2 Lemma 2.1. This supplies
\(0\le p_i(a)\le1\) throughout the project. The external source is the
classical directed flow-decomposition theorem; an exact finite-DAG
statement appears in Khan--Tomescu, *Optimizing Safe Flow Decompositions in
DAGs*, ESA 2022, DOI
[`10.4230/LIPIcs.ESA.2022.72`](https://doi.org/10.4230/LIPIcs.ESA.2022.72).
For one supply \(s\), one demand \(t\), and an acyclic graph, the general
path/cycle decomposition has only \(s\)-\(t\) paths; their weights sum to
the flow value, and exact nonnegative reconstruction gives the stated
arc-load bound.

**External certification:** [x] S · [x] D · [x] A · [x] X
**Internal reproduction:** [x] M.
**Project action:** none. Downstream Lean theorems may state F02 as an
explicit imported hypothesis; reproducing the published decomposition
proof in Lean is not a certification requirement.
**Missing:** none under the external-certification policy.

#### 🟢 F03. Scaling and sums of flows (K2 Lemma 2.2)

**Status:** Proven with sufficient confidence and fully Lean-verified.
Nonnegative scaling and finite sums preserve nonnegativity, the stated
divergence, and flow values.

**Sources/dependencies:**
[`proofs/Msverify/K2/Proof.md`](proofs/Msverify/K2/Proof.md) and
[`Foundations/Proof.md` §3](proofs/Msverify/Foundations/Proof.md#3-f03-scaling-and-finite-sums).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `RealSTFlow.scale`, `realSTFlow_sum`, and
`K3FractionalFlow.isFractional` in `Foundations/FlowBasics.lean`.
**Missing:** none.

#### 🟢 F04. Crossing identity (F2)

**Status:** Proven with sufficient confidence and fully Lean-verified. For
every vertex set, outflow minus inflow equals the summed divergence; the
successor-closed specialization is also exact.

**Sources/dependencies:** Core Lemma F2 and
[`proofs/Msverify/Shared/DirectedCuts.lean`](proofs/Msverify/Shared/DirectedCuts.lean).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `crossing_identity` and
`inCut_sum_of_successor_closed` in `Shared/DirectedCuts.lean`.
**Missing:** none.

#### 🟢 F05. Path crossing bounds (F3)

**Status:** Proven with sufficient confidence and fully Lean-verified. The
exact crossing-count identity and all three successor-closed/unique-exit
consequences include their source and terminal corrections.

**Sources/dependencies:** Core Lemma F3,
[`Foundations/Proof.md` §5](proofs/Msverify/Foundations/Proof.md#5-f05-exact-path-crossing-bounds);
used by L1/L1′, M, ASH, and bridge arguments.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `DirectedPath.crossing_count`,
`inCount_of_successorClosed`, and both unique-exit theorems in
`Foundations/FlowBasics.lean`.
**Missing:** none.

#### 🟢 F06. Successor-closed unreachability (U)

**Status:** Proven with sufficient confidence and fully Lean-verified. If a
successor-closed set contains \(s\), no outside vertex is reachable from
\(s\). All three terminals lie inside; on every entering arc all commodity
loads, normalized loads, aggregate/rounded/discounted loads, the lower
window, the fixed \(P_3\) indicator, and both lower integer windows vanish.
Both \(b(S)\) and \(\widetilde b(S)\) are zero.

**Sources/dependencies:** Core Lemma U and
[`Foundations/Proof.md` §6](proofs/Msverify/Foundations/Proof.md#6-f06-successor-closed-unreachability);
repairs the omitted \(s\in S\) Hoffman cases in L1 and L1′. F02 is an
explicit premise.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** the reachability core is in `Foundations/FlowBasics.lean`;
`K3FractionalFlow.successor_closed_certificate` in
`Foundations/SuccessorClosed.lean` packages every listed conclusion.
**Missing:** none.

#### 🟢 F07. Equality from pointwise domination and equality of sums

**Status:** Proven with sufficient confidence and fully Lean-verified. If
finite families satisfy pointwise \(f\le g\) and the required sum
inequality/equality, equality holds pointwise.

**Sources/dependencies:**
[`proofs/Msverify/Shared/FiniteSumEquality.lean`](proofs/Msverify/Shared/FiniteSumEquality.lean);
formal paper proof in
[`Foundations/Proof.md` §7](proofs/Msverify/Foundations/Proof.md#7-f07-equality-from-domination-and-summed-equality);
used in UN(1).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `eq_of_pointwise_le_of_sum_le` in
`Shared/FiniteSumEquality.lean`.
**Missing:** none.

#### 🟢 F08. Scalar window algebra (AL.1--AL.7)

**Status:** Proven with sufficient confidence and fully Lean-verified. The
seven pointwise window, load, and ceiling statements in Core Lemma AL are
assembled into one certificate quantified over every graph arc. It includes
both the ordinary and sharper support bounds.

**Sources/dependencies:** Core §2 and
[`Foundations/Proof.md` §8](proofs/Msverify/Foundations/Proof.md#8-f08-scalar-window-algebra).
F02 is an explicit premise supplying \(0\le p_i\le1\).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** scalar lemmas and the exact all-arcs
`k3_window_certificate` are in `Foundations/WindowAlgebra.lean`.
**Missing:** none.

#### 🟢 F09. Ultrathin lemma (AL8)

**Status:** Proven with sufficient confidence and fully Lean-verified.
Lean proves the complete equivalence
\(n^0_{\rm hi}=0\iff x'<w\iff x<\rho_2\) and the stronger conclusion
\[
x_a<d_3\Longrightarrow n^0_{\rm lo}(a)=0
\]
for every \(m\ge1\).

**Audit note:** the later review proves the stronger \(m=1\) conclusion
\(x_a<d_3=c\Rightarrow n^0_{\mathrm{lo}}(a)=0\) directly from
\(x'+\ell\le x<c\). The canonical AL8(c) still states only
\(\le1\); the new theorem formally verifies that synchronization
improvement and strictly strengthens both historical cases.

**Sources/dependencies:** Core Lemma AL8, the post-review note in Core §12,
and [`Foundations/Proof.md` §9](proofs/Msverify/Foundations/Proof.md#9-f09-ultrathin-identities).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `upperCount_eq_zero_iff`, both `ultrathin` directions,
`thin_lowerCount_eq_zero`, and the corresponding fields of
`K3WindowCertificate` in `Foundations/WindowAlgebra.lean`.
**Missing:** none.

#### 🟢 F10. Prefix crossing inequalities (PRE)

**Status:** Proven with sufficient confidence and fully Lean-verified. All
four weak/strict prefix inequalities for \(s\in S\) and \(s\notin S\)
hold at every threshold of one injective topological total arc order. The
proof treats each path's alternating crossings, including the strict
predecessor pairing, and then sums the inequalities through F02. A
separate direct conservation theorem verifies the rank-block
specialization but is not used as a replacement for a total-order prefix
that cuts through a tail-rank tie.

**Sources/dependencies:** Core Lemma PRE,
[`Foundations/Proof.md` §10](proofs/Msverify/Foundations/Proof.md#10-f10-prefix-crossing-inequalities);
independently reviewed in the Q1 audit and used by REL, S2X, and PC1D.
The exact total-order formal proof has F02 as an explicit premise; the
supplemental rank-block proof depends on F04 and flow conservation.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `topologicalArcPosition`,
`ordered_arc_list_crossing`,
`ordered_prefix_crossing_inequalities`, and
`K3FractionalFlow.prefix_crossing` in
`Foundations/PrefixCrossing.lean`; `prefix_crossing_inequalities` is the
separately named rank-block theorem.
**Missing:** none.

#### 🟢 F11. \(t_3\)-unreachable region (Z-REGION)

**Status:** Proven with sufficient confidence and fully Lean-verified. The region
\(U_3=\{v:v\not\rightsquigarrow t_3\}\) is successor-closed and commodity
3 has zero load on every arc whose head lies in \(U_3\).

**Sources/dependencies:** Core Lemma Z-REGION,
[`Foundations/Proof.md` §11](proofs/Msverify/Foundations/Proof.md#11-f11-the-target-unreachable-region);
used in PC1 and REL-PC1D. F02 is an explicit premise for the flow-support
clause.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `unreachableRegion_successorClosed` and
`flow_zero_of_head_unreachable` in `Foundations/FlowBasics.lean`.
**Missing:** none.

#### 🗃️ F12. Buffer caps (BUF) — N/A, obsolete

**Status:** Obsolete (locally proved). The in-transit buffer inequalities
are valid, but the BUF/GAP architecture is superseded by the enhanced-run
Q1 proof and is not a live dependency.

**Sources/dependencies:** Core Lemma BUF; round-5 review recorded it sound.
The recomputed graph has no live theorem depending on F12.

**Applicable checklist:** [x] S · [x] D · [x] A · [x] M · L: N/A · C: N/A
**Retirement:** [x] history retained · [x] no live downstream edge ·
[x] removed from action queue.
**Missing:** none under the current dependency graph. Re-audit before any
revival.

#### 🗃️ F13. Gap telescope (GAP/GAP+) — N/A, obsolete

**Status:** Obsolete (locally proved after correction). The coordinatewise
positive-part and interval/prefix forms survived review, but the proof route
they served is superseded.

**Sources/dependencies:** Core Lemma GAP and the round-5 correction. The
recomputed graph has no live theorem depending on F13.

**Applicable checklist:** [x] S · [x] D · [x] A · [x] M · L: N/A · C: N/A
**Retirement:** [x] history retained · [x] no live downstream edge ·
[x] removed from action queue.
**Missing:** none under the current dependency graph. Re-audit before any
revival.

#### 🗃️ F14. Ordered-model pump bounds (OM-M) — N/A, obsolete

**Status:** Obsolete (locally proved). The joint-pump, commodity-3 cascade,
and shared exit-budget facts are true paper lemmas, but the final Q1 proof
does not rely on this historical aggregate route.

**Sources/dependencies:** Core Lemma OM-M. The recomputed graph has no live
theorem depending on F14.

**Applicable checklist:** [x] S · [x] D · [x] A · [x] M · L: N/A · C: N/A
**Retirement:** [x] history retained · [x] no live downstream edge ·
[x] removed from action queue.
**Missing:** none under the current dependency graph. Re-audit before any
revival.

### Stage 2 — established global bounds and reformulations

#### 🟢 B01. Floor-chain properties (Lemma 1 / K2 Lemma 4.2)

**Status:** Proven with sufficient confidence and formally Lean-verified.
The reverse-induction proof establishes divisibility, monotonicity, and
residual bounds for general finite \(k\).

**Sources/dependencies:**
[`proofs/Msverify/EstablishedBounds/Proof.md`](proofs/Msverify/EstablishedBounds/Proof.md)
and the expanded K2 note.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `floorChain_properties` and `bottomUpRounded_properties` prove
the general finite result; `K2.chain_facts` is only the older \(k=2\)
specialization.
**Missing:** none.

#### 🟢 B02. Residual-riding bound (Lemma 2 / K2 Lemma 5.2)

**Status:** Proven with sufficient confidence and formally Lean-verified,
conditional on the explicit published-MS4 premise. Routing the original
residuals on the MS4 paths changes each arc by at most
\(e_1+\sum_i\rho_i\).

**Sources/dependencies:** EstablishedBounds Lemma 2 and K2 Lemma 5.2.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `residualRiding_bound`, `residualRiding_of_ms4`, and
`graphResidualRiding` prove the general finite-sum and graph-level forms.
`K2.residual_riding_arc` is only the older \(k=2\) specialization.
**Missing:** none.

#### 🟢 B03. Theorem A — Conjecture 1 for \(k=2\)

**Status:** Proven with sufficient confidence and formally Lean-verified,
conditional on published MS4.
This is the same mathematical theorem in the EstablishedBounds and K2
notes, not two separate results.

**Sources/dependencies:** B01, B02, E03; full paper proof in
[`proofs/Msverify/K2/Proof.md`](proofs/Msverify/K2/Proof.md).
`K2.k2_arc` proves only the per-arc reduction with MS4 supplied as a
hypothesis.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `conjectureOne_k2` includes the actual graph, full commodity
decomposition, normalized rounded flow, and routing conclusion.
**Missing:** none.

#### 🟢 B04. Theorem B — divisibility chain on the \(k-1\) smallest demands

**Status:** Proven with sufficient confidence and formally Lean-verified,
conditional on MS4.

**Sources/dependencies:** B02 and E03; canonical proof in
EstablishedBounds. It supplies the \(d_3\mid d_2\) complement of the open
\(k=3\) regime.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `roundOnlyHead_properties` and `conjectureOne_of_chainTail`.
**Missing:** none.

#### 🟢 B05. Lemma R — open-regime reduction

**Status:** Proven with sufficient confidence and formally Lean-verified.
For \(k=3\),
\(d_3\mid d_2\) is already settled by B04, so the remaining program may
assume \(d_3\nmid d_2\).

**Sources/dependencies:** Core Lemma R.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `openRegime_not_dvd`.
**Missing:** none.

#### 🟢 B06. Theorem C — general additive two-sided bound

**Status:** Proven with sufficient confidence and formally Lean-verified,
conditional on MS4:
\[
 |y_a-x_a|\le d_{\max}+\sum_{i=3}^k d_{(i)},
\]
with the sharper residual formula stated in the proof.

**Sources/dependencies:** B01, B02, E03.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `bottomUp_error_eq`, `generalResidualBound`, and
`generalAdditiveBound`.
**Missing:** none.

#### 🟢 B07. Corollary D — \(k=3\) within \(d_{\min}\)

**Status:** Proven with sufficient confidence and formally Lean-verified as
an immediate specialization of B06.

**Sources/dependencies:** EstablishedBounds Corollary D.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `k3WithinDmin`, `k3WithinFloorRemainder`, and
`k3StrictlyWithinDmin` separately verify the weak, exact-remainder, and
literal strict forms.
**Missing:** none.

#### 🟢 B08. Corollary D′ — \(k=3\) within \(d_{\min}/3\)

**Status:** Proven with sufficient confidence and formally Lean-verified,
conditional on MS4. The two neighboring choices of the real chain base
and the floor-remainder dichotomy are verified exactly.

**Sources/dependencies:** B02, E03; EstablishedBounds Corollary D′.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `k3ParameterizedBound`, `k3ForEveryQ`,
`neighboringFloorRemaindersSharp`, `k3WithinSharpFloor`,
`neighboringFloorRemainders`, and `k3WithinDminThird`.
**Missing:** none.

#### 🟢 B09. Theorem E — ordered splice-closed path-system equivalence

**Status:** Proven with sufficient confidence and formally Lean-verified.
The DAG-to-system direction and reverse transition-DAG construction,
including the “no extra terminal paths” reverse-splicing induction, are
complete.

**Sources/dependencies:** F02 and
[`proofs/Msverify/EstablishedBounds/Proof.md`](proofs/Msverify/EstablishedBounds/Proof.md)
Theorem E.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `OrderedPathSystem`, `generated_iff_mem`,
`graph_iff_orderedSystemRounding`, `TransitionDAG.isRankedDAG`,
`TransitionDAG.actualGeneratedEquiv`, and
`abstractConjecture_iff_graphConjecture`.
**Missing:** none.

#### B09a. Abstract Conjecture AC

**Status:** Open. AC is the discrepancy statement for every finite ordered
splice-closed path system. B09 proves AC equivalent to Conjecture 1; it does
not prove either side.

**Sources/dependencies:** EstablishedBounds §Theorem E.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** a proof/counterexample, equivalently one for Conjecture 1, and
Lean proof. The exact open proposition is defined as `AbstractConjecture`;
that definition is not a proof.

#### 🟢 B10. Corrected Theorem F′ — \(k=3\) per-arc dichotomy

**Status:** Proven with sufficient confidence; formally Lean-verified.

The exact replacement proves all four upper-membership cases and all four
lower-membership cases. Upper damage requires
\(a\in P_1\cap P_2\), \(w>0\),
\(\sigma>e_2-w\), and \(\alpha>e_3-w\). Lower damage has the stronger
necessary conclusion \(a\notin P_1\cup P_2\), together with
\(\ell>0\), \(\sigma<\ell-e_2\), and \(\alpha<\ell-e_3\).
The corrected arithmetic is
\[
 w+\ell\le\rho_2<e_3.
\]
It gives the exact level-1 direction characterizations and the abstract
adjacent-\(e_2\)-grid arithmetic. Fixed-peel support compatibility is not
silently inferred from that abstract arithmetic.

**Sources/dependencies:** the standalone formal proof
[`proofs/Msverify/EstablishedBounds/TheoremF.md`](proofs/Msverify/EstablishedBounds/TheoremF.md),
Lean file
[`proofs/Msverify/EstablishedBounds/TheoremF.lean`](proofs/Msverify/EstablishedBounds/TheoremF.lean),
and the archived historical damage analysis in
`archive/failed-proof-attempts/NOTES-K3.md`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none for the corrected per-arc theorem. Universal coupled
feasibility is the separate B11a statement below.

#### 🟢 B10x. Original Theorem F as printed

**Status:** False.

Four exact defects are documented: the unconditional
\(w+\ell\le\rho_2-\rho_1\) assertion, its displayed width bound, the
“nearest grid point” gloss, and the \(e_2-e_3\) joint-gap/fixed-peel
interpretation. The Markdown note gives rational counterexamples and a
valid \(e_2=e_3\) boundary leaf; Lean verifies each refutation.

**Sources/dependencies:** B10, TheoremF §7, and the byte-identical archived
pre-repair compendium
[`archive/superseded-proofs/EstablishedBounds-Proof-before-Theorem-F-repair.md`](archive/superseded-proofs/EstablishedBounds-Proof-before-Theorem-F-repair.md).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none; the false text is retained only as labeled history.

#### 🟢 B11. Theorem F′ conditional constrained-rounding corollary

**Status:** Proven with sufficient confidence; formally Lean-verified.

The exact theorem says that a globally compatible leaf satisfying
\[
\begin{aligned}
a\in P_1\cap P_2&\Longrightarrow \sigma_a\le e_2-w(a),\\
a\notin P_2&\Longrightarrow \sigma_a\ge\ell(a)-e_2
\end{aligned}
\]
is damage-free on every arc. B10 contradicts either inequality whenever
the corresponding strict damage occurs. The global implication is
formalized over arbitrary instance, flow, leaf, and arc types.

**Sources/dependencies:** B10 and TheoremF §8; Lean declarations
`good_of_coupled_safe` and `coupled_constrained_rounding_reduction`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none for the conditional implication.

#### B11a. Universal coupled-feasibility premise

**Status:** Open. This is the separate assertion that every \(k=3\)
fractional flow has a peel-and-round leaf satisfying B11's coupled
inequalities on every arc.

**Sources/dependencies:** B10--B11 and the historical \(S^*/S^{**}\)
program in `archive/failed-proof-attempts/NOTES-K3.md`. Exact
counterexamples refute stronger window-only variants but do not decide this
mixed sharing-aware premise.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** a full existence proof or an exact counterexample to the
sharing-aware universal statement. Proving B11a would be substantive new
\(k=3\) progress; B11 does not assume it as an axiom. The exact proposition
is now named `UniversalCoupledFeasibility` in Lean without a proof constant.

#### 🟢 B12. Proposition E — antichain bound for heavily loaded arcs

**Status:** Proven with sufficient confidence and formally Lean-verified.

**Sources/dependencies:** F02 and EstablishedBounds Proposition E.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `atMostOne_of_pairwiseIncomparable`,
`heavy_pairwise_incomparable_card_bound`, and
`heavy_pairwise_incomparable_ratio_bound`.
**Missing:** none.

#### 🟢 B13. Proposition F — overlap/comparability bound

**Status:** Proven with sufficient confidence and formally Lean-verified.
If \(x_a+x_b>\sum_i d_i\), some positive-weight decomposition path
contains both arcs.

**Sources/dependencies:** F02 and EstablishedBounds Proposition F.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `overlap_of_load_sum_gt`, `heavy_half_pair_overlap`, and
`heavy_pair_overlap_of_total_le_two_mul`.
**Missing:** none.

#### 🟢 B14. Goemans' cost conjecture

**Status:** False; formally Lean-refuted. The actual graph paths are
classified exhaustively, all eight routings are enumerated, and every
upper-feasible routing has cost at least \(60>58=c(x)\).

**Sources/dependencies:** [`docs/PROBLEM.md`](docs/PROBLEM.md) Appendix and
[`archive/reports/REPORT.md`](archive/reports/REPORT.md).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `fractionalLoad_is_fractional`,
`valid_fractional_cost_instance`, `path_complete`,
`all_upper_good_cost_at_least_sixty`, and
`no_upper_good_graph_routing_at_fractional_cost`.
**Missing:** none.

#### 🔵 B15a. Cost/convex-hull separation equivalence

**Status:** Externally certified (published research).
Fix a fractional load vector \(x\) and the finite set \(Y\) of
unsplittable load vectors satisfying the prescribed two-sided box around
\(x\). Then
\[
  x\in\operatorname{conv}(Y)
  \quad\Longleftrightarrow\quad
  \text{for every arc-cost vector \(c\), some \(y\in Y\) has }
  c^\mathsf{T}y\le c^\mathsf{T}x.
\]
The forward direction is averaging; the reverse direction is finite
convex separation. This equivalence concerns the two formulations, not the
truth of Conjecture 2.

**Sources/dependencies:** Morell--Skutella,
[*Mathematical Programming* 192 (2022), §5](https://doi.org/10.1007/s10107-021-01704-4),
explicitly introduces the convex-combination formulation and states that
Conjecture 2 is equivalent to its arbitrary-cost form.
Martens--Salazar--Skutella, *Algorithms--ESA 2007*, pp. 397--398, gives
the separating-hyperplane argument for the corresponding upper-good route
set; DOI
[`10.1007/978-3-540-75520-3_36`](https://doi.org/10.1007/978-3-540-75520-3_36).
The proof uses only finiteness of the route-load set: averaging proves the
forward implication, while strict separation of \(x\) from the compact
polytope \(\operatorname{conv}(Y)\) produces a cost vector contradicting
the right-hand condition. Replacing the upper-good set by the
two-sided-good set changes \(Y\), but neither implication.

**External certification:** [x] S · [x] D · [x] A · [x] X
**Project action:** none. No Lean reproduction of finite convex separation
is required for repository certification.

#### 🟢 B15. Morell--Skutella Conjecture 2 (refutation)

**Status:** False; formally Lean-refuted. Conjecture 2 implies the
upper-good cost assertion, so B14 refutes it.

**Sources/dependencies:** B14 and `docs/PROBLEM.md` §6 and Appendix.
The exact convex-averaging contradiction is internal; B15a independently
certifies equivalence with the arbitrary-cost formulation but is not a
proof premise. The conjecture's published provenance does not externally
certify this 2026 refutation.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `TwoSidedConvexRepresentation`, `weighted_real_cost_eq`, and
`conjectureTwo_convex_hull_false` prove the finite encoding;
`GraphTwoSidedConvexRepresentation` and
`conjectureTwo_graph_convex_hull_false` prove the literal statement over
all actual graph routings; `no_two_sided_good_graph_routing_at_fractional_cost`
records the cost-form negation.
**Missing:** none.

#### 🟢 B16. Conjecture 1 on the appendix cost instance

**Status:** Proven with sufficient confidence and formally Lean-verified as
a finite-instance fact. The explicit routing has every deviation at most
\(10<15=d_{\max}\), and four of the eight routings satisfy the bounds.

**Sources/dependencies:** `docs/PROBLEM.md` Appendix A.3.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `displayed_routing_loads`, `conjectureOne_holds_on_instance`,
and `exactly_four_two_sided_good`.
**Missing:** none.

#### 🟢 B17. Necessary location of any Conjecture 1 counterexample

**Status:** Proven with sufficient confidence and formally Lean-verified as
a composite corollary. Any counterexample must have \(k\ge3\), fail the
chain-tail condition, be nonplanar and non-series-parallel. For \(k=3\),
B08 guarantees a routing whose excess over \(d_{\max}\) is at most
\(d_{\min}/3\); consequently a counterexample's optimal excess must lie in
\((0,d_{\min}/3]\). The earlier verb “evade” reversed this implication and
is withdrawn.

**Sources/dependencies:** B03--B04, B08, E07--E08, and
[`archive/reports/REPORT.md`](archive/reports/REPORT.md) §4.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Lean:** `no_k1_counterexample`, `no_k2_counterexample`,
`counterexample_not_chainTail`, `counterexample_not_graphClass`,
`general_counterexample_location`, and `k3_counterexample_location`;
E07/E08 remain explicit external premises.
**Missing:** none.

### Stage 3 — audited \(k=3\) carrier, safety, and selection layer

#### 🟢 K01. L1 — lower-system feasibility for \(m\ge2\)

**Status:** Proven with sufficient confidence and fully Lean-verified. The
repaired proof includes every successor-closed set, including \(s\in S\)
via F06, and invokes the verified extended Gale--Hoffman theorem.

**Sources/dependencies:** E02, F02, F04--F06, F08; Core Theorem L1 and audit
gap G1 repair. Lean declarations `lowerSystem_undiscounted_feasible_m_ge_two`
and `lowerSystem_discounted_feasible_m_ge_two` are in
`K3/Core/CarrierFeasibility.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K02. L1′ — absorbed lower-system feasibility for \(m=1\)

**Status:** Proven with sufficient confidence and fully Lean-verified,
including feasibility, integral path decomposition, designation and
subtraction of a \(t_3\)-unit, and the exact hard lower-window conclusion.

**Sources/dependencies:** same foundation as K01; Core Theorem L1′. Lean
declarations `absorbedLowerSystem_feasible_m_eq_one` and
`exists_absorbedCarrierWitness` are in `K3/Core/CarrierFeasibility.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K03. Master single-cap inequality (M/\(\dagger\))

**Status:** Proven with sufficient confidence and fully Lean-verified after
two statement repairs. The cap must be compatible,
\(n_{\mathrm{lo}}(a^\ast)\le\kappa\), before infeasibility can be converted
into a Hoffman cut. The strict form requires positive entering lower-bound
mass; otherwise only the weak form follows.

**Sources/dependencies:** E02, K01, F04--F08; corrected Core Lemma M and
audit gap G4. `exists_singleCapWitness_of_infeasible`,
`masterSingleCapInequality`, and `masterSingleCap_of_infeasible` are in
`K3/Core/SingleCap.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K04. Thin-cap theorem TC for \(m\ge2\)

**Status:** Proven with sufficient confidence and fully Lean-verified in
its canonical \(m\ge2\) scope. Thinness first proves the corrected cap
compatibility required by K03.

**Sources/dependencies:** K03 and F08; Core Theorem TC. Lean declaration
`thinCap_feasible_m_ge_two` is in `K3/Core/SingleCap.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🗃️ K04a. Local \(m=1,\ s\in S\) thin-cap fragment — superseded

**Status:** Obsolete as a separate action item. The local calculation covers
the \(s\in S\) witness class, while K37's absorbed Hoffman theorem supplies
the full simultaneous thin-cap conclusion by a different argument. The
K05 counterexample is on a mid arc and does not refute this thin statement.

**Sources/dependencies:** audited inventory C4, corrected Core TC scope
note, and K37. The recomputed graph has no live theorem depending on K04a
rather than K37.

**Applicable checklist:** [x] S · [x] D · [x] A · M: N/A · L: N/A ·
C: N/A
**Retirement:** [x] historical distinction retained · [x] no live
downstream edge · [x] removed from action queue.
**Missing:** none under the current dependency graph; K37 is the live
theorem.

#### 🟢 K05. The \(m=1\) per-mid-arc unit-cap extension

**Status:** False, with a standalone exact proof and full Lean
verification. For demands \((12,11,6)\), the designated arc has load
\(8\), so it is mid (\(6\le8<11\)), not thin. The witness cut has absorbed
supply \(-1\), entering lower count \(3\), and unit exit capacity, giving
the literal Hoffman violation \(-1+3=2>1\).

**Sources/dependencies:**
[`K3/Core/Counterexamples.md`](proofs/Msverify/K3/Core/Counterexamples.md),
`t1dzig-cert.jsonl`, and the corrected G3 history. Lean declarations
`capped_arc_is_mid_not_thin`, `hoffman_violation`, and
`mid_unit_cap_infeasible` are in `K3/Core/Counterexamples.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none. This refutes only the extra designated **mid-arc** unit
cap; it does not refute CAP-M1, thin caps, path selection, or Conjecture 1.

#### 🟢 K06. Split-cap impossibility (SC), corrected \(m\ge2\) scope

**Status:** Proven with sufficient confidence and fully Lean-verified for
\(m\ge2\). Here \(n^{P_3}_{\mathrm{hi}}\) is explicitly the discounted
upper count built from \(\beta\). Any \(q\)-cap Hoffman witness at an arc
with \(n^{P_3}_{\mathrm{hi}}\le q\) excludes the source. The historical
\(m=1\) add-on is withdrawn because it invoked K03 outside its hypotheses.
Bridge safety remains the separate conditional K07a statement.

**Sources/dependencies:** K03, F08; corrected Core Theorem SC. Lean
declarations `K3FractionalFlow.discountedLoad_lt_discountedUpper` and
`splitCap_witness_source_not_mem_m_ge_two` are in
`K3/Core/SingleCap.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none in the corrected \(m\ge2\) statement.

#### 🟢 K06a. Arithmetic split lemma

**Status:** Proven with sufficient confidence and fully Lean-verified.
Conditional on \(n_a\le q\), an arc used by \(R\) has
\(c(n_a-\mathbf1_R(a))<e_1\). The lemma does not prove that a construction
actually achieves the cap on every arc of \(O'\).

**Sources/dependencies:** Core Corollary SC-A and audited inventory C6.
Lean declaration `splitCap_residualHeight_lt_e1` is in
`K3/Core/SingleCap.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none; retain the cap hypothesis explicitly.

#### 🟢 K07. Single-exit bridge mass (B)

**Status:** Proven with sufficient confidence and fully Lean-verified. The
exact unique-exit identity includes entering aggregate load, hence yields
the lower bound by the total demand of terminals outside the set.

**Sources/dependencies:** F04--F05; Core Lemma B. Lean declarations
`uniqueExit_aggregate_eq`, `outsideDemand_le_uniqueExit`, and
`outsideTerminalPath_uses_uniqueExit` are in `K3/Core/BridgeSafety.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K07a. Conditional terminal-membership safety at a forced bridge

**Status:** Proven with sufficient confidence and fully Lean-verified as a
conditional lemma. The explicit `NoExitExcursion` premise is not proved by
this lemma and must never be dropped.

**Sources/dependencies:** K07 and audited inventory C5(b). Lean declaration
`uniqueExit_upperSafe_of_noExcursion` is in `K3/Core/BridgeSafety.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none; every use must discharge the explicit no-excursion
hypothesis.

#### 🟢 K08. Exact damage characterization (DA)

**Status:** Proven with sufficient confidence and fully Lean-verified. The
generic equivalence and all eight path-incidence patterns are checked
exactly.

**Sources/dependencies:** Core Lemma DA. Lean declarations
`upper_damage_iff_threshold` and `damageThresholds_iff_upperSafe` are in
`K3/Core/DamageAndLowerSide.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K11. Consistency identities (CI)

**Status:** Proven with sufficient confidence and fully Lean-verified.
Upper-window satisfaction and carrier domination imply all four pair/triple
damage thresholds, not merely the two historically highlighted cases.

**Sources/dependencies:** F08; Core Lemma CI. Lean declaration
`upperWindow_consistency` is in `K3/Core/DamageAndLowerSide.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K12. Two-path selection (TP)

**Status:** Proven with sufficient confidence and fully Lean-verified. The
bounded-transshipment proof includes all four terminal-placement cases and
extracts labelled \(s\)-\(t_1\) and \(s\)-\(t_2\) paths that do not share
protected capacity-one arcs.

**Sources/dependencies:** E01/E02, F02, F04; Core Theorem TP. Lean
declarations `exists_cappedSelectedPairFlow` and `twoPathSelection` are in
`K3/Core/TwoPathSelection.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K13. Units-of-\(n\) theorem (UN)

**Status:** Proven with sufficient confidence and fully Lean-verified.
UN(1) tight-entry equality, UN(2) residual path decomposition/slot cap, and
UN(3) extension and forced-unit conclusions are bundled in one certificate.

**Sources/dependencies:** F02, F04, F07; Core Theorem UN. Lean declarations
`exists_unitsOfN_decomposition`, `unitsOfN_tight_entry`, and
`unitsOfN_full` are in `K3/Core/UnitsOfNFull.lean`; the older
`units_of_n_tight` scalar theorem is no longer the coverage boundary.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K09. Lower-side theorem (LS), repaired form

**Status:** Proven with sufficient confidence and fully Lean-verified. The
old proof omitted \(n_a\le q+\mathbf1_R(a)\); K13 supplies that bound for
the selected dominated pair, and the formal theorem imports it through the
full units-of-\(n\) certificate.

**Sources/dependencies:** F08 and K13; Core Theorem LS and audit G2. Lean
declarations `lowerSide_base_estimate` and `lowerSide_theorem` are in
`K3/Core/DamageAndLowerSide.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🗃️ K09a. Old lower-side theorem without the UN bound — obsolete

**Status:** Obsolete (unproved as stated). The old hypotheses did not imply
\(n_a\le q+\mathbf1_R(a)\); for \(q=1\), \(a\in Q\setminus R\),
\(n_a=2\), the required scalar inequality is false. K09 is the repaired
theorem and must be cited instead.

**Sources/dependencies:** audit gap G2 and the superseded historical proof.

**Applicable checklist:** [x] S · [x] D · [x] A · M: N/A · L: N/A ·
C: N/A
**Retirement:** [x] repaired replacement K09 certified · [x] no live
downstream edge · [x] retained only as a hypothesis warning.
**Missing:** none under the repaired dependency graph.

#### 🟢 K10. Raw sufficiency theorem (SUF)

**Status:** Proven with sufficient confidence and fully Lean-verified. DA's
upper thresholds plus LS's lower conclusion imply the absolute
\(d_1\)-deviation bound on every arc.

**Sources/dependencies:** K08--K09; Core Theorem SUF. Lean declaration
`raw_sufficiency` is in `K3/Core/DamageAndLowerSide.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K14. Fractional witness theorem (W)

**Status:** Proven with sufficient confidence and fully Lean-verified. The
exact graph-level LP structure includes every carrier, window, domination,
pair, and triple row; the canonical fractional point satisfies all of them.

**Sources/dependencies:** F02 and F08; Core Theorem W. Lean declaration
`exists_fractionalT3Solution` is in `K3/Core/T3Reduction.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K15. One-way native no-gap reduction (RED)

**Status:** Proven with sufficient confidence and fully Lean-verified:
\[
 \text{native T3 no-gap}\Longrightarrow\text{T3 IP feasible}
 \Longrightarrow\text{\(k=3\) Conjecture 1}.
\]
No converse is asserted.

**Sources/dependencies:** K08--K10, K13--K14; Core Theorem RED. Lean
declarations `T3IntegerSolution.paths_and_thresholds`,
`finalGood_of_integerT3Solution`, and `finalGood_of_T3NoGap` are in
`K3/Core/T3Reduction.lean`. `T3NoGapAt` is a definition, not an axiom.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none for the one-way implication; universal no-gap is K15a.

#### K15a. Native T3 no-gap / universal T3-IP feasibility

**Status:** Open. The LP has a fractional witness for every instance, and
all tested native-threshold IPs were feasible, but no proof shows integral
feasibility for every flow. Above-native integrality gaps do not decide the
native statement.

**Sources/dependencies:** K14--K15, the direct-IP campaigns, and the
`t3gap-s972` warning.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** an all-instance integrality proof or an exact native-threshold
counterexample.

#### 🗃️ K16. Claimed equivalence “\(k=3\iff\) native no-gap” — obsolete

**Status:** Obsolete. Only the direction K15 is proved. The converse would
have to turn an arbitrary final-good routing into a T3/window-feasible
integer point, and no such construction exists.

**Sources/dependencies:** audit gap G6 and the superseded historical
handoffs.

**Applicable checklist:** [x] S · [x] D · [x] A · M: N/A · L: N/A ·
C: N/A
**Retirement:** [x] one-way replacement K15 certified · [x] converse split
out as K17 · [x] no live use of the biconditional.
**Missing:** none for retirement; K17 remains open.

#### K17. Converse \(k=3\Rightarrow\) T3-IP feasibility

**Status:** Open.

**Sources/dependencies:** exact missing implication in
[`audits/global/GAPS.md`](audits/global/GAPS.md) G6.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** either a construction from every final-good routing or a
counterexample separating the formulations.

#### 🟢 K18. Subtraction theorem (SUB)

**Status:** Proven with sufficient confidence and fully Lean-verified. The
formal graph-level theorem connects both discounted and undiscounted
ceiling counts to the four exact damage thresholds.

**Sources/dependencies:** F08; Core Theorem SUB. Lean declarations
`subtraction_of_undiscountedLower`,
`subtraction_of_discountedLower`, and the four graph-level consequences are
in `K3/Core/SubtractionAndTightSafety.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K19. Tight-entry safety (SUB-T)

**Status:** Proven with sufficient confidence and fully Lean-verified.
The ordinary \(m\ge2\) discounted carrier and the absorbed \(m=1\) carrier
are formalized separately, preventing the historical system ambiguity.

**Sources/dependencies:** K13 and K18; Core Corollary SUB-T. Lean
declarations `tightEntry_damageThresholds_m_ge_two` and
`tightEntry_damageThresholds_m_eq_one` are in
`K3/Core/SubtractionAndTightSafety.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K20. FINAL-CAP (FC), both regimes

**Status:** Proven with sufficient confidence and fully Lean-verified. The
formal proof checks optional-cap finiteness, zero-exit cuts, positive and
zero entering lower support, both source placements, and every terminal
placement in both \(m\ge2\) and absorbed \(m=1\) regimes. The declaration is
explicitly slightly stronger than the paper theorem because the proof does
not require \(\rho _2>0\). The earlier computations remain evidence only.

**Sources/dependencies:** E02, K01--K02, F02, F04--F09; Core Theorem FC and
`REVIEW-PACKET-FC.md`. Lean declarations `finalCap_cut_m_ge_two`,
`finalCap_cut_m_eq_one`, `finalCap_m_ge_two`, and
`finalCap_m_eq_one` are in `K3/Core/FinalCap.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K21. Thin co-location control (FC-C)

**Status:** Proven with sufficient confidence and fully Lean-verified. In
the \(m\ge2\) system, \(Q,R\) are selected from the exact K20 carrier and
have total multiplicity at most one on every thin arc. In the absorbed
\(m=1\) system, Lean extracts a positive \(t_3\)-unit, proves the residual
ordinary carrier identities, selects \(Q,R\) from that residual, and proves
that no pair among \(Q,R,\pi\) shares a thin arc.

**Sources/dependencies:** K20 and K12; Core Corollary FC-C.
Lean declarations `thinCoLocation_m_ge_two`,
`thinCoLocation_m_eq_one`, `ThinPairControl.no_share`, and
`ThinTripleControl.no_pair_share` are in
`K3/Core/ThinCoLocation.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K22. Acyclicity shield (ASH), all terminals outside

**Status:** Proven with sufficient confidence and fully Lean-verified in
exactly the all-terminals-outside form. The formal pathwise proof derives
zero entering multiplicity from the exact crossing count, then transfers it
through each F02 decomposition and proves every claimed window/carrier zero
and the exact unique-exit load.

**Sources/dependencies:** F02, F04--F05; Core Lemma ASH.
Lean declarations `DirectedPath.flow_zero_on_inCut_of_uniqueExit` and
`K3FractionalFlow.acyclicityShield` are in
`K3/Core/AcyclicityShield.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K23. Terminal-inside/generalized acyclicity shield

**Status:** False, with an exact Markdown and Lean certificate. The ranked
DAG \(s\to u\to t_2\), set \(S=\{s,t_2\}\), and explicit unit path have
\(\delta^+(S)=\{s\to u\}\), \(\delta^-(S)=\{u\to t_2\}\), and positive
entering flow despite acyclicity.

**Sources/dependencies:** Core warning after ASH, audit gap G10, and
`K3/Core/Counterexamples.md`. Lean declaration
`CoreCounterexamples.K23.terminal_inside_generalization_is_false` is in
`K3/Core/AcyclicityShield.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K24. Distinct thin-exit counting (DC)

**Status:** Proven with sufficient confidence and fully Lean-verified for
every manuscript clause: all three terminals outside force at least four
thin exits; any specified pair outside forces at least three; and an
outside \(t_1\) or \(t_2\) forces at least two. The formal proof keeps the
open-regime premise visible where \(d_2>d_3\) is required.

**Sources/dependencies:** F04 and mass conservation; Core Lemma DC.
Lean declarations `distinctThinExits_all_three_outside`,
`distinctThinExits_two_outside`, and
`distinctThinExits_first_or_second_outside` are in
`K3/Core/DistinctThinExits.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K25. Chain lemma core (CH)

**Status:** Proven with sufficient confidence and fully Lean-verified. In a
sum of three unit paths, arcs of load two are pairwise comparable and form a
strict total order under directed arc precedence. This is only the core
order theorem and does not imply K26.

**Sources/dependencies:** path support intersection and ranked-DAG
reachability; Core Lemma CH. Lean declarations
`loadTwo_arcs_share_path`, `loadTwo_arcs_comparable`, and
`loadTwo_arcs_form_strictTotalOrder` are in `K3/Core/ChainLemma.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### K26. Chain-riding application clause

**Status:** Open, with the missing implication fixed exactly. For a
CAP-M1-feasible integral carrier, K25 gives a support-internal path through
the ordered mid arcs carrying two units. What is not proved is that one can
choose the carrier/decomposition so this path is the distinguished
\(s\)-to-\(t_3\) unit while retaining every carrier cap and labelled-sharing
constraint. In particular, graph reachability from the last chain arc to
\(t_3\) does not imply reachability inside the chosen carrier support.

**Sources/dependencies:** K25, audit gap G14, and the exact PC2 reduction in
`research/K3/JointSelection.md`. This historical application clause is not
used as an input anywhere; the later full covering target is Q2-09.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** labelled support-connectivity and terminal-compatibility proof,
or a counterexample.

#### 🟢 K27. Z-forcing, single crossing with \(s\in S\) (ZS)

**Status:** Proven with sufficient confidence and fully Lean-verified in
the canonical restricted scope. The formal theorem proves the stronger
equality \(b(S)+n^0_{\rm lo}(\delta^-(S))=0\), hence strict
non-violation.

**Sources/dependencies:** K07, F04, F08; Core Lemma ZS. Lean declarations
`singleThinExit_all_terminals_inside`,
`singleThinExit_inLower_eq_zero`, and
`zForcing_singleCrossing_sourceInside` are in
`K3/Core/ZForcing.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### K28. Z-forcing for \(s\notin S\)

**Status:** Open. The existing mass argument presupposes \(s\in S\) and
does not supply the larger entering-lower-bound requirement.

**Sources/dependencies:** audit gap G5.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** the complete \(s\notin S\) cut proof or a counterexample.

#### 🟢 K29. Unblockability mass lemma for \(x^3\)-carrying arcs

**Status:** Proven with sufficient confidence and fully Lean-verified as
the narrow mass statement: an \(s\)-inside, \(t_3\)-outside cut crossed
only by thin arcs needs at least two \(x^3\)-positive exits.

**Sources/dependencies:** F04; audited inventory C16. The surrounding
“occupied/blocking” narrative is not promoted. Lean declaration
`unblockabilityMass_two_positiveThirdExits` is in
`K3/Core/UnblockabilityMass.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### K30. Per-cut triple-capacity theorem

**Status:** Open. Several placement-specific eliminations are proved, but the
universal theorem lacks a complete exit-multiset enumeration, including the
\(q\ge3\) two-fat-exit case. Pattern capacity also is not the same as usable
label-compatible exits.

**Sources/dependencies:** audited inventory C13 and gap G7.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** complete placement/multiset proof and the capacity-to-usable-exit
implication.

#### 🗃️ K31. Historical blocking-cut structure assertion

**Status:** Obsolete (unformulated), not an open theorem. The historical
text leaves `bwd`, the joint carrier/path selection, the reachability-set
construction, terminal-placement quantifiers, and part of the conclusion
undefined. It therefore does not determine a proposition with a truth
value. Its asserted shape is preserved in the source record, but it has no
live downstream use.

**Sources/dependencies:** audited inventory C14 and gap G8.

**Checklist:** S N/A · [x] D · [x] A · M N/A · L N/A · C N/A
**Retirement:** [x] historical display retained · [x] no live dependency
edge · [x] no invented formal statement.
**Missing:** none for the audit disposition. A future precise blocking-cut
conjecture must receive a new ledger ID.

#### 🗃️ K32. Squeeze 1

**Status:** Obsolete (locally proved). The \(c\ge2\rho_2\) tight-entry
co-location bound is correct but strictly subsumed by SUB.

**Sources/dependencies:** historical `PROOF-K3.md` Appendix C and audited
inventory C23.

**Checklist:** [x] S · [x] D · [x] A · [x] M · L N/A · C N/A
**Retirement:** [x] stronger replacement K18 certified · [x] no live
downstream edge · [x] historical proof retained.
**Missing:** none.

#### 🗃️ K33. Squeezes 2--3

**Status:** Obsolete. They narrowed a corner later eliminated by the corrected
SUB theorem and should not be reused as independent dependencies.

**Sources/dependencies:** historical `PROOF-K3.md`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · L N/A · C N/A
**Retirement:** [x] stronger replacement K18 certified · [x] no live
downstream edge · [x] historical argument retained.
**Missing:** none.

#### 🗃️ K34. Light-mass inequality

**Status:** Obsolete. Its \(m\ge2\) form is algebraically correct; the
unqualified \(m=1\) form can fail because \(x_3+\ell\le c\) need not hold.

**Sources/dependencies:** audit gap G15.

**Checklist:** [x] S · [x] D · [x] A · M N/A · L N/A · C N/A
**Retirement:** [x] regime defect recorded · [x] no live downstream edge ·
[x] no repair action retained.
**Missing:** none for retirement. A revival must create separate true and
false statements rather than reuse the unqualified claim.

#### K35. Patch (b), three-path thin-cap formulation

**Status:** Open. K24 supplies only a raw min-cut count; usable labelled
exits and extension to a carrier above \(n_{\mathrm{lo}}\) are precisely the
unproved joint-selection coupling.

**Sources/dependencies:** audited inventory C30 and gap G16.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** the coverage/extension theorem.

#### 🟢 K36. V1Q2 — simultaneous mid caps for \(m\ge2,q\ge2\)

**Status:** Proven with sufficient confidence and fully Lean-verified at
graph level. The proof checks bound compatibility, finite/infinite exits,
both source placements, every terminal indicator, and zero-exit cuts.

**Sources/dependencies:** F08, K20; Core Theorem V1Q2 and
`REVIEW-PACKET-2.md`. Lean declarations `v1q2_cut` and `v1q2` are in
`K3/Core/SimultaneousCaps.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K37. CAP-M1 — absorbed thin/mid caps

**Status:** Proven with sufficient confidence and fully Lean-verified at
graph level. The formal theorem covers both source placements, every
terminal indicator, finite/infinite exits, and zero-exit cuts.

**Sources/dependencies:** F08, K02, K20; Core Theorem CAP-M1.
Lean declarations `capM1_cut` and `capM1` are in
`K3/Core/SimultaneousCaps.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K38. NEG-V1 — \(q=1,m\ge2\) simultaneous caps

**Status:** False, with a standalone exact certificate and full Lean
verification. The compact integer-scaled zigzag has seven mid exits, eight
entering arcs with hard lower count one, and zero cut supply. The
obstruction is distributed; this does not refute any individual per-arc
cap, path-selection claim, \(k=3\), or Conjecture 1.

**Sources/dependencies:** `K3/Core/Counterexamples.md`, Core Theorem
NEG-V1, and Lean declaration `negV1_infeasible` in
`K3/Core/CapCounterexamples.lean`. The legacy discovery records remain in
`experiments/legacy/results/t1zig-cert-full.jsonl`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K39. S2X for \(m=1,q\ge2\)

**Status:** False, with a standalone exact certificate and full Lean
verification. In the compact integer-scaled downstream zigzag,
\(\widetilde b(S)=-1\), the four entering hard lower counts sum to six,
and the two S2X-capped exits have total capacity four. Thus the exact
Hoffman comparison is \(-1+6>4\).

**Sources/dependencies:** `K3/Core/Counterexamples.md`, Core §12, and Lean
declarations `s2x_infeasible` and
`s2x_m1_q_ge_two_claim_is_false` in
`K3/Core/CapCounterexamples.lean`. The legacy discovery summary remains
in `experiments/legacy/results/t1dzig-cert.jsonl`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 K40. PC1 preliminary witness classes

**Status:** Proven with sufficient confidence and fully Lean-verified for
the three non-residual classes: \(s\in W\), \(W\supseteq U_3\), and
\(W\subseteq U_3\). The formal statement uses a literal finite strict
Hoffman witness, proves its exact cap sum, and enumerates all four
\((t_1,t_2)\)-placements in the last class. The crossing class is
deliberately absent; it is handled separately by Q1's PC1D theorem.

**Sources/dependencies:** F02, F04, F08, F11, and K37; the complete formal
note is Core §12, “K40 audited replacement.” Lean declarations
`PC1CutWitness.source_not_mem`,
`PC1CutWitness.not_unreachableRegion_subset`,
`PC1CutWitness.not_subset_unreachableRegion`, and
`pc1_preliminary_witness_classes` are in
`K3/Core/PC1Preliminary.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none for K40. Q1's residual crossing theorem remains a
separate Stage 5 item and is not promoted by this result.

#### 🟢 K41. Forced-full corollary as historically argued

**Status:** False, with an exact Markdown and Lean certificate. The
historical implication is stated literally: an explicit path exits and
re-enters the non-convex set, yet the three-vertex graph has a strict rank
function and hence remains a DAG.

**Sources/dependencies:** audited inventory C25, gap G10, K23, and
`K3/Core/Counterexamples.md`. Lean declarations
`CoreCounterexamples.K41.HistoricalCycleInference` and
`historical_cycle_inference_is_false` are in
`K3/Core/HistoricalCounterexamples.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none for the false historical inference. The desired
forced-full conclusion remains the separate open claim K44.

#### 🟢 K42. \(\pi\)-escape count as historically argued

**Status:** False, with an exact Markdown and Lean certificate. For demands
\((7,5,2)\), a ranked DAG-flow has \(m=2\), source and \(t_1,t_2\) inside
the cut, \(t_3\) outside, and exactly two thin exits of load one. Their
total mass is \(d_3=2\), whereas the historical all-demand formula demands
at least \((d_1+d_2+d_3)/e_3=7\) exits.

**Sources/dependencies:** audited inventory C27, gap G9, and
`K3/Core/Counterexamples.md`. Lean declarations
`CoreCounterexamples.K42.HistoricalPiEscapeCount`,
`only_third_demand_crosses`, and
`historical_pi_escape_count_is_false` are in
`K3/Core/HistoricalCounterexamples.lean`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none for the false count. The desired \(\pi\)-escape
conclusion remains the separate open claim K43.

#### K43. F2 face — \(\pi\)-thin avoidance for \(m\ge2\)

**Status:** Open, with its exact simultaneous existential statement fixed.
For every decomposed open-regime \(m\ge2\) flow, K43 asks for a
thin-capped ordinary carrier and all three labelled paths chosen jointly
so that their total multiplicity is at most one on every thin arc. It
does not fix an arbitrary carrier or \(Q,R\) before choosing \(\pi\).

**Sources/dependencies:** K20--K21, K24, and
[`research/K3/JointSelection.md`](research/K3/JointSelection.md).
The formal note is
[`proofs/Msverify/K3/Core/OpenFaces.md`](proofs/Msverify/K3/Core/OpenFaces.md)
§2; Lean definitions `PiThinAvoidanceData` and
`K43PiThinAvoidance` are in `K3/Core/OpenFaces.lean`.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** a proof or an exact counterexample. K42 refutes only the
old all-demand exit count, not this proposition.

#### K44. F4 face — safety at forced-full arcs

**Status:** Open, with its exact ordinary \(m\ge2\) scope fixed. A forced
full arc is defined relative to the nonempty class of ordinary
FINAL-CAP carriers—nonnegative, above the hard lower window, thin-capped,
and of divergence \(b\). K44 asks whether every arc at value \(q+1\) in
every such carrier satisfies \(x_a\ge d_2\). The absorbed \(m=1\) system
is not silently included.

**Sources/dependencies:** K12--K13, K19--K20, and JointSelection G.3.
The formal note is
[`proofs/Msverify/K3/Core/OpenFaces.md`](proofs/Msverify/K3/Core/OpenFaces.md)
§3; Lean definitions `OrdinaryForcedFullAt` and
`K44ForcedFullSafety` are in `K3/Core/OpenFaces.lean`.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** new structure preventing an unsafe forced \(Q\cap R\) arc, or
an exact counterexample. K41 refutes the historical cycle inference,
not K44.

#### K45. F5 face — discretionary triple avoidance

**Status:** Open, with the exact closure proposition fixed. If all native
T3 rows except the triple row admit a jointly selected
\((n,Q,R,\pi)\), K45 asks whether the four objects may be reselected
jointly so that the triple row also holds. The output need not preserve
an arbitrary input selection.

**Sources/dependencies:** K14--K15, JointSelection, and audit gap G11.
The formal note is
[`proofs/Msverify/K3/Core/OpenFaces.md`](proofs/Msverify/K3/Core/OpenFaces.md)
§4; Lean definitions `T3WithoutTriple`, `T3TripleSafeSelection`, and
`K45DiscretionaryTripleClosure` are in `K3/Core/OpenFaces.lean`.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** a proof or an exact counterexample.

#### 🗃️ K46. Historical F3 excursion/backward-mass mechanism

**Status:** Obsolete (unformulated), not an open theorem. The historical
display
\(\mathrm{bwd}>k(1-\rho_2/c)+e_3/c\) never fixed the carrier-selection
rule, reachability cut, definition of `bwd`, terminal-placement
quantifiers, or exact conclusion. It therefore has no well-defined
truth value or negation. Its formula and intended role are preserved,
but it is retired as a live theorem node rather than silently completed
with newly invented quantifiers.

**Sources/dependencies:** audit gap G12, archived `PROOF-K3.md`, and
[`proofs/Msverify/K3/Core/OpenFaces.md`](proofs/Msverify/K3/Core/OpenFaces.md)
§5. It was a proposed route toward K43, not a dependency of K43.

**Checklist:** S N/A · [x] D · [x] A · M N/A · L N/A · C N/A
**Missing:** none for the audit disposition. Any future precise
backward-mass conjecture must receive a new ledger item and a
falsify-first review.

### Stage 4 — historical proof programs and refuted routes

These entries preserve the mathematical information in the archive without
allowing a superseded status label to leak back into the live proof. Stage
4 is action-closed: every well-defined true or false claim has a formal
note and exact Lean verification, while non-propositions and retired
unproved routes have explicit N/A gates. The canonical package is
[`proofs/Msverify/K3/Historical/`](proofs/Msverify/K3/Historical/).

#### 🟢 H01. Quadratic-potential move formula (Fact 0)

**Status:** Proven with sufficient confidence and formally Lean-verified.
The four arc-membership cases give the displayed potential change, and
positive demand gives the minimum-weight-path characterization.

**Sources/dependencies:** [`Proof.md`](proofs/Msverify/K3/Historical/Proof.md#h01--quadratic-potential-move-formula);
Lean declarations `quadratic_move_formula`,
`quadratic_move_weight_formula`, and
`weakLocalMinimum_iff_minimumWeight`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 H02. Equilibrium inequality (Fact 1)

**Status:** Proven with sufficient confidence and formally Lean-verified.
The proof averages against normalized path decompositions, retains the
nonnegative overlap term until the exact point where it is discarded, and
uses \(\delta_a=\sum_i d_i(r_i(a)-p_i(a))\).

**Sources/dependencies:** F02,
[`Proof.md`](proofs/Msverify/K3/Historical/Proof.md#h02--equilibrium-inequality);
Lean declarations `averaged_equilibrium_of_path_mixture`,
`equilibrium_inequality`, and
`equilibrium_inequality_from_path_mixture`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 H03. Strict-local-minimum reduction (Fact 2)

**Status:** Proven with sufficient confidence and formally Lean-verified.
The repaired proof quotients load-equivalent routings, proves density of
generic feasible aggregates by finite affine-hyperplane avoidance, obtains
a strict local minimum at every generic aggregate, and passes to arbitrary
aggregates through a finite closed cover. No “routine details” remain.

**Sources/dependencies:**
[`Proof.md`](proofs/Msverify/K3/Historical/Proof.md#h03--strict-local-minimum-reduction);
Lean declarations `genericPotential_relatively_dense`,
and `strict_local_minimum_reduction_on_convex`. These prove the finite
affine-avoidance and relative-density step for every convex feasible set
containing the routing loads rather than assuming it. H04 refutes the
local-minimum hypothesis, not this implication.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 H04. “Every strict quadratic local minimum is final-good”

**Status:** False by an exact rational certificate. A nine-vertex,
twelve-arc, two-commodity DAG has a strict local minimum whose seven
alternative move increases are all positive, while one arc misses the
\(d_{\max}=7\) box by \(7/20\). This replaces the archived floating-point
evidence.

**Sources/dependencies:**
[`Counterexamples.md`](proofs/Msverify/K3/Historical/Counterexamples.md#h04--a-strict-quadratic-local-minimum-can-violate-the-final-box);
Lean arithmetic namespace `Historical.Counterexamples.H04` and full
graph declaration
`Historical.GraphCertificates.H04.full_graph_strict_local_minimum_refutation`,
which checks the DAG, fractional multiflow, exhaustive actual paths, all
strict moves, and the violated box. Independent exact replay is in
`verification/stage4_exact.py`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🗃️ H05. Natural minimax single-commodity descent always succeeds

**Status:** Obsolete (unformulated). The minimax potential, plateau rule,
and tie-breaking rule were never fixed as one universal algorithm.
Twenty-four numerical stuck runs concern the tested implementation only
and do not refute every potential or tie-break.

**Sources/dependencies:** `NOTES-H1.md` F6 and
[`RetiredRoutes.md`](proofs/Msverify/K3/Historical/RetiredRoutes.md).

**Checklist:** S N/A · [x] D · [x] A · M N/A · L N/A · C N/A
**Missing:** none for the audit disposition. A revived exact algorithm
requires a new ledger item.

#### 🟢 H06. L-C4 — every C4-good routing is final-good

**Status:** False by a self-contained exact five-vertex certificate with
\(d=(8,5,3)\), \(e=(6,3,3)\). Its C4 displacement is
\((6,3,3,0,-3,-3)\), but the common arc has original-load error \(9>8\).

**Sources/dependencies:**
[`Counterexamples.md`](proofs/Msverify/K3/Historical/Counterexamples.md#h06--l-c4-is-false);
Lean arithmetic declarations `routing_is_c4_good`,
`routing_is_not_final_good`, and `l_c4_is_false`, plus full graph
declaration
`Historical.GraphCertificates.H06.full_graph_l_c4_refutation`.
The 1,677 archived certificates remain corroborating evidence.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 H07. \(A1<1\) — every valid mixture contains an undamaged member

**Status:** False by an exact two-member mixture. For
\(d=(8,5,4)\), \(e=(8,4,4)\), two C4-good routings have rounded
half-half barycenter \(x'\), and both have error \(17/2>8\) on their
chosen parallel lane. The damaged mixture weight is exactly one.

**Sources/dependencies:**
[`Counterexamples.md`](proofs/Msverify/K3/Historical/Counterexamples.md#h07--a-valid-mixture-can-consist-entirely-of-damaged-members);
Lean arithmetic declarations `both_members_c4_good`,
`rounded_barycenter`, `both_members_damaged`, and
`a1_lt_one_is_false`, plus full graph/mixture declaration
`Historical.GraphCertificates.H07.full_graph_a1_lt_one_refutation`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🗃️ H08. L-A0-0 / L-HULL

**Status:** Obsolete (unproved). The convex-hull assertion had a perfect
finite record but no all-instance proof. It was a sufficient route, not an
established lemma; JS is the live exact target.

**Sources/dependencies:** `NOTES-K3.md` and `RetiredRoutes.md`.

**Checklist:** [x] S · [x] D · [x] A · M N/A · L N/A · C N/A
**Missing:** none for retirement.

#### 🗃️ H09. H-\(k3\) / “the peel-and-round tree has a final-good leaf”

**Status:** Obsolete (unproved). Extensive exact finite tests are
computational evidence only, and the historical tree is no longer the live
proof architecture.

**Sources/dependencies:** `NOTES-K3.md`, the pre-audit handoff, and
`RetiredRoutes.md`.

**Checklist:** [x] S · [x] D · [x] A · M N/A · L N/A · C N/A
**Missing:** none for retirement.

#### 🟢 H10. Pinch bound P1

**Status:** Proven with sufficient confidence and formally Lean-verified.
Nonnegative mixture loads and the barycenter identity give
\(\mu(e_1+e_2)\le x'\).

**Sources/dependencies:** `NOTES-K3.md` P1 and
[`Proof.md`](proofs/Msverify/K3/Historical/Proof.md#h10--pinch-bound-p1);
Lean declaration `pinch_bound_p1`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none; it has no live downstream use.

#### 🟢 H11. Pinch bound P2

**Status:** Proven with sufficient confidence and formally Lean-verified.
At a fixed arc, damaged mixture weight is at most
\(x'/(x'+e_1-w)<1\). The proof does not sum this cap over arcs.

**Sources/dependencies:** `NOTES-K3.md` P2 and
[`Proof.md`](proofs/Msverify/K3/Historical/Proof.md#h11--pinch-bound-p2);
Lean declaration `pinch_bound_p2`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢 H12. Mixture-marginal identity Q

**Status:** Proven with sufficient confidence and formally Lean-verified.
Only \(\sum_i e_iq_i=\sum_i e_ip_i\) follows. Lean also checks the exact
two-coordinate counterexample to commoditywise equality.

**Sources/dependencies:** `NOTES-K3.md` Q and
[`Proof.md`](proofs/Msverify/K3/Historical/Proof.md#h12--mixture-marginal-identity-q);
Lean declarations `mixture_marginal_identity` and
`aggregate_not_commoditywise`, plus graph-level
`path_marginal_is_unit_flow` and
`full_mixture_marginal_identity`, whose hypotheses include an explicit
probability mixture of actual directed routings.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🗃️ H13. T2 hard steering

**Status:** Obsolete (unformulated), not a certified false theorem. The
archive does not preserve complete definitions of \(A_U,A_L\), the
quantifiers, or a replayable exact witness. Its 526/750 infeasible
implementation runs remain computational evidence that the tested crude
steering rule fails.

**Sources/dependencies:** `NOTES-K3.md` T-series and
[`RetiredRoutes.md`](proofs/Msverify/K3/Historical/RetiredRoutes.md).

**Checklist:** S N/A · [x] D · [x] A · M N/A · L N/A · C N/A
**Missing:** none for the audit disposition.

#### 🗃️ H14. T3 structure-blind margin box

**Status:** Obsolete (unformulated), not a certified false theorem. The
surviving note does not display the complete tightened box with all
quantifiers, and its solver failures do not determine the truth value of a
missing proposition.

**Sources/dependencies:** `NOTES-K3.md` T-series and `RetiredRoutes.md`.

**Checklist:** S N/A · [x] D · [x] A · M N/A · L N/A · C N/A
**Missing:** none for the audit disposition.

#### 🟢 H15. Stage-A per-arc safety switch

**Status:** Proven with sufficient confidence and formally Lean-verified.
The later movement bound \(e_1-e_3\), together with
\(w,\ell<e_3\), proves both the down/upper and up/lower strict safety
thresholds.

**Sources/dependencies:** `NOTES-K3.md` after T2/T3 and
[`Proof.md`](proofs/Msverify/K3/Historical/Proof.md#h15--stage-a-per-arc-safety-switch);
Lean declarations `stageA_down_upper_safe` and `stageA_up_lower_safe`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none; no live dependency.

#### 🟢 H16. S* — one global two-sided window

**Status:** False by an exact four-vertex certificate. For
\(d=(7,5,3)\), \(e=(6,3,3)\), the third flow splits \(3/2,3/2\) over
two paths. The carrier is forced, and either \(P_3\) choice exceeds its
exclusive arc's upper window by \(1/2\).

**Sources/dependencies:**
[`Counterexamples.md`](proofs/Msverify/K3/Historical/Counterexamples.md#h16--s-has-an-exact-four-vertex-counterexample);
Lean arithmetic declarations `carrier_forces_exclusive_zero` and
`sstar_is_false`, plus full graph declaration
`Historical.GraphCertificates.H16.full_graph_sstar_refutation`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🗃️ H17. S** — window violations repaired by sharing patterns

**Status:** Obsolete (unproved sufficient route). It survived finite
testing but was replaced by JS. Historical equivalence language was never
checked in both directions.

**Sources/dependencies:** `NOTES-K3.md` and `RetiredRoutes.md`.

**Checklist:** [x] S · [x] D · [x] A · M N/A · L N/A · C N/A
**Missing:** none for retirement; use JS.

#### 🟢 H18. \((\alpha'-a)\) thin-repair counting lemma

**Status:** False by an exact five-vertex extreme-regime certificate. For
both \(P_3\) choices, the cut \(S=\{0,2,3,5\}\) has deficit one and zero
outgoing arcs with \(n_{\rm hi}=0\).

**Sources/dependencies:**
[`Counterexamples.md`](proofs/Msverify/K3/Historical/Counterexamples.md#h18-and-h21--the-thin-repair-count-and-capped-sl-2-rungs-are-false);
Lean declarations `exact_witness_values` and `alpha_prime_a_is_false`;
full graph-flow declaration
`Historical.WindowCutCertificates.H18H21.alpha_prime_a_full_refutation`
derives the integer windows and witness cut for every actual \(P_3\).
The UV verifier independently derives the same window bounds from the
rational path decomposition.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🟢🗃️ H19. Conditional repair induction P2

**Status:** Proven with sufficient confidence and formally Lean-verified,
but retired as a route. Raising an eligible exit lowers exactly the same
cut deficit and unraised count by one; raising all eligible exits closes
every deficit under the stated counting premise. H18 shows the premise is
not universal.

**Sources/dependencies:**
[`Proof.md`](proofs/Msverify/K3/Historical/Proof.md#h19--conditional-repair-induction-p2);
Lean declarations `deficit_insert` and
`raise_all_repairs_closes_deficits`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🗃️ H20. Historical P3 safety algebra for repaired arcs

**Status:** Obsolete (unformulated). “DONE (to be written up)” was not a
proof: the archive never fixed all variables, hypotheses, or four sharing
cases. K08--K11 and K18--K19 replace its intended role.

**Sources/dependencies:** `NOTES-K3.md` and `RetiredRoutes.md`.

**Checklist:** S N/A · [x] D · [x] A · M N/A · L N/A · C N/A
**Missing:** none for the audit disposition.

#### 🟢 H21. SL-2R and SL-2R″

**Status:** False by the same exact cut certificate as H18. Allowing
upper violations only with \(n\le1\) can raise only an
\(n_{\rm hi}=0\) exit to one. The witness cut has no such exit, so its
deficit remains one for both \(P_3\) choices. SL-2R″ is stronger.

**Sources/dependencies:** `Counterexamples.md`; Lean arithmetic
declarations `no_capped_cut_feasible` and
`sl2r_and_sl2rpp_are_false`, plus full graph-flow declaration
`Historical.WindowCutCertificates.H18H21.sl2r_and_sl2rpp_full_refutation`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### 🗃️ H22. Plain SL-2

**Status:** Obsolete (unproved). Its exact implementation-level statement
survived every recorded test, but it has neither an all-instance proof nor
an exact refutation and is not a live dependency.

**Sources/dependencies:** `NOTES-K3.md`, `sl2.py`, and
`RetiredRoutes.md`.

**Checklist:** [x] S · [x] D · [x] A · M N/A · L N/A · C N/A
**Missing:** none for retirement.

#### 🗃️ H23. Historical \(\gamma\) repair/peel coordination

**Status:** Obsolete (unformulated). The carrier/peel quantifiers were
never fixed; JS is the exact live face of the coordination problem.

**Sources/dependencies:** `NOTES-K3.md` and `RetiredRoutes.md`.

**Checklist:** S N/A · [x] D · [x] A · M N/A · L N/A · C N/A
**Missing:** none for retirement.

#### 🗃️ H24. EDF candidate existence P1

**Status:** Obsolete (unproved). Its proposed triple-capacity dependency
was incomplete, and UN later removed the budget game.

**Sources/dependencies:** historical `PROOF-K3.md` Appendix C and
`RetiredRoutes.md`.

**Checklist:** [x] S · [x] D · [x] A · M N/A · L N/A · C N/A
**Missing:** none for retirement.

#### 🗃️ H25. EDF “no over-service” P2

**Status:** Obsolete (conditional/definitional). It is a property of the
retired EDF rule and has no role after UN.

**Sources/dependencies:** historical `PROOF-K3.md` and `RetiredRoutes.md`.

**Checklist:** [x] S · [x] D · [x] A · M N/A · L N/A · C N/A
**Missing:** none for retirement.

#### 🗃️ H26. EDF telescoping contradiction P3

**Status:** Obsolete (incomplete). The strict telescoping inequality was
never assembled, and UN made its completion problem vacuous.

**Sources/dependencies:** historical `PROOF-K3.md` and `RetiredRoutes.md`.

**Checklist:** [x] S · [x] D · [x] A · M N/A · L N/A · C N/A
**Missing:** none for retirement.

#### 🗃️ H27. \((\alpha'-a)\), SL-2R, and SL-2R″ proof ladder

**Status:** Obsolete (invalid proof architecture), not a separate false
theorem. A proof ladder has no truth value independent of its conclusion;
its premises H18 and H21 are exactly false, so it certifies nothing.

**Sources/dependencies:** `NOTES-K3.md` final correction and
[`RetiredRoutes.md`](proofs/Msverify/K3/Historical/RetiredRoutes.md).

**Checklist:** S N/A · [x] D · [x] A · [x] M · L N/A · C N/A
**Missing:** none.

#### 🟢 H28. Pure pattern-matrix integrality/TDI claim

**Status:** False in the precise scope that can be certified. The three
pairwise sharing rows have determinant \(-2\), and
\((1/2,1/2,1/2)\) gives LP objective \(3/2\) while every integral
feasible point has objective at most one. This refutes universal
pattern-row integrality, not native T3 no-gap. The archived full-system
`t3gap` solver records lack an exact LP witness plus exact IP
infeasibility proof and are therefore computational evidence only.

**Sources/dependencies:**
[`Counterexamples.md`](proofs/Msverify/K3/Historical/Counterexamples.md#h28--the-pure-pattern-row-matrix-is-not-integral);
Lean declarations `half_is_feasible`, `integer_objective_le_one`,
`pattern_determinant`, and `pure_pattern_matrix_claim_is_false`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none. Native no-gap remains open at K15a.

#### 🗃️ H29. Historical Lemma T3 / T3-final selection statement

**Status:** Obsolete (unproved). UN removed its old completion subproblem,
and Q2-12/JS is the live exact replacement. The historical assembly never
proved the labelled selection.

**Sources/dependencies:** historical `PROOF-K3.md` T3 assembly and
Appendix C; `RetiredRoutes.md`.

**Checklist:** [x] S · [x] D · [x] A · M N/A · L N/A · C N/A
**Missing:** none for retirement; use JS.

### Stage 5 — Q1 ordered-model closure

#### Q1-01. S2X graph-to-ordered-model correspondence (REL, final form)

**Status:** Proven with sufficient confidence. Every S2X Hoffman witness
maps to the exact full ordered model; the direction is graph witness
\(\Rightarrow\) weak model configuration only.

**Sources/dependencies:** F10 and Core Theorem REL §16. The earlier
vacuous formulation and the parenthetical PC1D conflation were withdrawn.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** exact Lean encoding of the ordered model and correspondence.

#### Q1-01a. Old vacuous REL formulation

**Status:** Obsolete. The earlier REL hypothesis named the already-feasible
CAP-M1 system, so it did not reduce the S2X obstruction it purported to
address. The final Q1-01 statement replaces it.

**Sources/dependencies:** Core round-7 correction and the literature review
ledger.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### Q1-01b. Old claim that D16.1 also expresses PC1(d)

**Status:** Obsolete (unproved). D16.1 has no designated exit with the
PC1(d) count/mass/\(X^3=0\) profile. Q1-20 supplies a genuinely separate
model and correspondence.

**Sources/dependencies:** Core round-7 correction.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### Q1-02. Full model to grouped two-ledger relaxation

**Status:** Requires fresh review only at the final external gate. The
one-way grouping \(m_{12}=X^1+X^2,\ m_3=X^3\), including the branch-B
envelope inequality from \(d_1\ge d_2\), was independently checked.

**Sources/dependencies:**
[`proofs/Msverify/K3/Q1/S2X.md`](proofs/Msverify/K3/Q1/S2X.md) §1 and
[`proofs/Msverify/K3/Q1/reviews/InternalAudit.md`](proofs/Msverify/K3/Q1/reviews/InternalAudit.md).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** external specialist review and Lean.

#### Q1-03. Historical unthreaded template T0

**Status:** Obsolete (locally proved). Its column identity and RHS formula
are valid but are subsumed by the enhanced-run frame.

**Sources/dependencies:** Core §§17.2--17.3 and round-8 review.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### Q1-04. Corrected Proposition T1

**Status:** Obsolete (locally proved after adding C3). It is not needed as
a standalone dependency of the final all-length proof.

**Sources/dependencies:** Core §17.2 and
[`audits/2026-07-23/reviews/REVIEW-S17-ROUND8.md`](audits/2026-07-23/reviews/REVIEW-S17-ROUND8.md).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### Q1-05. Old Proposition T1 iff with only C1/C2/\((\star)\)

**Status:** False. The exact word
`E3A X2 X2 E2B E3A` satisfies the old conditions but leaves an uncovered
negative exit column.

**Sources/dependencies:** round-8 review defect D1.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean encoding of the finite column counterexample.

#### Q1-06. Box-compensated single-window family

**Status:** Obsolete (locally proved). Every column identity and the exact
RHS formula are valid, but finite template coverage did not itself prove
all-length coverage.

**Sources/dependencies:** Core §17.3 and round-8 review.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### Q1-06a. Generalized suffix template T2′

**Status:** Obsolete (locally proved after best-mode correction). Arbitrary
tail anchors are covered by the stated mode choices; the false all-\(d_2\)
specialization is Q1-09.

**Sources/dependencies:** Core §§17.2--17.4 and the round-8 review.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### Q1-06b. Pure-branch-B template T3

**Status:** Obsolete (locally proved). Conservation multipliers cancel all
columns and \(D_{12}/d_2<3\) closes every pure-B violating word.

**Sources/dependencies:** Core §17.2.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### Q1-06c. Prefix templates T4/T4′

**Status:** Obsolete (locally proved). The prefix-window multiplier
assignments and their exact mode conditions are valid and are subsumed by
the enhanced-run proof.

**Sources/dependencies:** Core §§17.2--17.4.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### Q1-06d. Unified window template T5

**Status:** Obsolete (locally proved). The box repairs make every column
nonnegative and give the displayed exact RHS law; template coverage at
finite length was evidence, not an all-length theorem.

**Sources/dependencies:** Core §§17.2--17.3.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### Q1-06e. Windowed T0 and per-anchor mixed modes

**Status:** Obsolete (locally proved). These are valid extreme points of the
single-window family and close the last finite-gate cases, but the final
proof uses the stronger enhanced-run certificate.

**Sources/dependencies:** Core §§17.2--17.3.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### Q1-07. Position Lemma P4

**Status:** Obsolete (locally proved and audited). Pre-first-exit target
mass at least four is covered by the stated prefix certificate.

**Sources/dependencies:** Core §17.4 and round-8 review.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### Q1-08. Corrected Position Lemma S4

**Status:** Obsolete (locally proved and audited). The best-mode suffix
window covers post-last-exit target mass at least four.

**Sources/dependencies:** Core §17.4 and round-8 review.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### Q1-09. Old all-\(d_2\) T2′ proof of S4

**Status:** False. At \((c,\rho_1,\rho_2)=(12,11,11)\), the preserved word
has old RHS \(+736\); the corrected mixed-mode certificate has RHS \(-276\).

**Sources/dependencies:** round-8 review defect D2.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean finite arithmetic check.

#### Q1-10. Explicit master-span certificate

**Status:** Obsolete (locally proved and audited). The column assignment,
RHS law, and all-ferry span criterion are exact.

**Sources/dependencies:** Core §17.4 and round-8 review.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### Q1-11. Master-hardness to CORE′ boundary implication

**Status:** Obsolete (locally proved and audited). It does not by itself
imply the formerly claimed target-3 anchor concentration.

**Sources/dependencies:** Core §17.4 and round-8 review.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### Q1-12. Multi-thread split lemma

**Status:** Obsolete (locally proved after correction). Splitting a thread
across a gap of \(g\) exits changes the RHS by \(c\rho_2(1-g)\).

**Sources/dependencies:** Core §17.4 and round-8 review.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### Q1-13. Old split-cost iff

**Status:** False. The exact \((5,3,3)\) word has one-span RHS \(+5\) and
two-thread RHS \(-10\) while violating the proposed iff threshold.

**Sources/dependencies:** round-8 review defect D3.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean finite counterexample.

#### Q1-13a. Old target-3 in-span concentration bound

**Status:** False as a claimed consequence. Boundary target mass at most
three permits one target-3 anchor on each boundary and does not imply
\(N_3^{\mathrm{in}}\ge N_3-1\).

**Sources/dependencies:** Core §17.4 correction after the boundary
coincidence.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean finite combinatorial counterexample.

#### Q1-13b. Old unrestricted S2X per-arc telescope

**Status:** False. The exact scalar assignment
\(c=1,\rho_1=\rho_2=0.4,p_1=p_2=0.9,z=0,t=2\) has actual
\(x=2.52<2.8\), refuting the asserted lower bound. The final run proof does
not use it.

**Sources/dependencies:** Core §12 external-review correction.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean rational arithmetic check (write \(0.4=2/5\)).

#### Q1-13c. “Every certificate template is one single-window extreme point”

**Status:** Obsolete. Threaded T1 is a base frame plus an incremental block,
and pure-B T3 uses conservation equalities; the literal unification claim
was withdrawn.

**Sources/dependencies:** Core §17.3.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### Q1-15. Enhanced run-score certificate

**Status:** Requires fresh review at the external-specialist gate. The
multiplier construction gives the exact run score
\(q_R=T_R+\alpha A_R+\beta B_{2,R}+\beta H_R\), adjusted exit costs,
and RHS \(-c^2\mathcal S\).

**Sources/dependencies:** `CoverageAppendix.md` §2, `S2X.md` §§2--3, and
InternalAudit §§B--C.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** external review and Lean column/RHS verification.

#### Q1-16. Local run bounds

**Status:** Requires fresh review at the external-specialist gate. The
partition enumeration proves that a noncertifying run has target at most
three and the stated minimum scores for targets one, two, and three.

**Sources/dependencies:** `CoverageAppendix.md` §3 and `S2X.md` §4.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** external review and Lean finite-partition proof.

#### Q1-17. Four-level potential transition

**Status:** Requires fresh review at the external-specialist gate. The proof
enumerates all nonreset transitions \((v,U)=(2,1),(3,1),(3,2)\) and shows
raw balance never exceeds the four-level potential unless a certificate
already exists.

**Sources/dependencies:** `CoverageAppendix.md` §4, `S2X.md` §5, and
InternalAudit §D.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** external review and Lean induction.

#### Q1-14. CoverageAppendix all-terminals-inside theorem

**Status:** Requires fresh review at the external-specialist gate. In the
\(s\notin S\), all-terminals-inside placement, violation balance at least
four implies an enhanced-window Farkas certificate.

**Sources/dependencies:** Q1-15--Q1-17 and
[`proofs/Msverify/K3/Q1/CoverageAppendix.md`](proofs/Msverify/K3/Q1/CoverageAppendix.md).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** external review and Lean.

#### Q1-18. Four boundary frames and terminal-placement closure

**Status:** Requires fresh review at the external-specialist gate. Prefix,
internal, suffix, and global frames have the stated placement-dependent
costs and jointly cover both source placements and all terminal placements.

**Sources/dependencies:** `S2X.md` §§3 and 6; InternalAudit §§C--D.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** external review and Lean.

#### Q1-19. Theorem S2X-OM

**Status:** Requires fresh review. The full all-length statement has a
complete paper proof and a fresh internal adversarial audit with no
substantive defect, but the repository itself records “pending external
specialist review.”

**Sources/dependencies:** Q1-01--Q1-02 and Q1-15--Q1-18;
[`proofs/Msverify/K3/Q1/S2X.md`](proofs/Msverify/K3/Q1/S2X.md).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** external specialist audit and exact full Lean formalization.

#### Q1-20. REL-PC1D

**Status:** Requires fresh review. Every residual PC1 crossing witness maps
to the separate designated-exit ordered model with \(X^3(a^\ast)=0\);
this is deliberately not folded into D16.1.

**Sources/dependencies:** F10--F11, K37, K40;
[`proofs/Msverify/K3/Q1/PC1D.md`](proofs/Msverify/K3/Q1/PC1D.md) §1 and
InternalAudit §A.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** external specialist review and Lean.

#### Q1-21. PC1D ordinary run score

**Status:** Requires fresh review. The ordinary run multiplier construction
gives the exact \(q_R\) score and the thin/mid/designated exit costs.

**Sources/dependencies:** `PC1D.md` §2.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** external review and Lean.

#### Q1-21a. PC1D terminal group-3 thread

**Status:** Requires fresh review. The second certificate state recovers
the designated exit's extra cost from its zero commodity-3 box, with the
stated exact column/RHS accounting.

**Sources/dependencies:** `PC1D.md` §3 and InternalAudit §E.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** external review and Lean.

#### Q1-22. PC1D two-state invariant

**Status:** Requires fresh review. The pre-/post-designated-exit max-plus
invariants and all gap transitions are explicitly tabulated and internally
audited.

**Sources/dependencies:** `PC1D.md` §4 and InternalAudit §F.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** external review and Lean induction/table verification.

#### Q1-23. PC1D terminal contradiction

**Status:** Requires fresh review. The no-tail and trailing-exit tables cover
every terminal placement and every possible location/type of the designated
exit.

**Sources/dependencies:** Q1-21--Q1-22; `PC1D.md` §5.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** external review and full Lean.

#### Q1-23a. PC1 composition theorem

**Status:** Requires fresh review. K40 closes three witness classes and
Q1-20/Q1-23 close the residual crossing class, hence PC1 follows on paper.

**Sources/dependencies:** K40, Q1-20, and Q1-23.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** external review and full Lean.

#### Q1-24. Lemma OM / queue item Q1

**Status:** Requires fresh review. Q1-19 closes S2X-\(q=1\) and Q1-23 closes
PC1(d), so the exact paper-level Q1 statement is complete and internally
audited. Q2 is not used here.

**Sources/dependencies:** Q1-19 and Q1-23; InternalAudit verdict.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** external specialist review and one exact full Lean
formalization of the composed theorem.

### Stage 6 — Q2/PC2 and the live open frontier

#### Q2-01. Exact \((\nu,\pi)\) reformulation

**Status:** Proven with sufficient confidence on paper. Substituting
\(\nu=\tilde n-\mathbf1_\pi\) gives the stated lower bounds and caps; for
fixed \(\pi\), Hoffman is exact.

**Sources/dependencies:** E02, K37; Core §15. The derivation survived the
round-7 review.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** full Lean.

#### Q2-02. Relief calculus

**Status:** Proven with sufficient confidence on paper. For each cut, a
path relieves one unit for each lower-bound-carrying entry it uses and pays
one for each thin exit it uses; PC2 is equivalent to one path satisfying
all such cut inequalities.

**Sources/dependencies:** Q2-01 and Core §15.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** full Lean, including fixed-path Hoffman equivalence.

#### Q2-03. “No-relief bad cuts are impossible”

**Status:** Requires fresh review. The claim is plausible and recorded as
proved, but the canonical proof compresses several terminal placements into
phrases such as “die on terminal reachability.” Under the project policy,
those cases need an explicit table before the stronger status.

**Sources/dependencies:** F06, K07, Q2-02; Core §15.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** write every \(s\)/terminal placement and exit-count case,
adversarially review it, then formalize it.

#### Q2-04. Finite-cap per-cut deficit bound

**Status:** Proven with sufficient confidence:
\[
 v_0(S)\le k_m+\mathbf1[t_3\in S]-\mathbf1[s\in S].
\]
The quantifier is over cuts with no fat exit. It follows by comparing
the cut to the feasible CAP-M1 carrier, whose thin/mid capacities at
\(q=1\) are \(1,2\). The finite-cap qualifier was implicit in the
Hoffman context and is now explicit.

**Sources/dependencies:** K37; Core §15; and
[`proofs/Msverify/K3/Q2/DeficitBounds.md`](proofs/Msverify/K3/Q2/DeficitBounds.md)
§3.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** the final integer comparison is Lean-verified, but full
`L` still requires formalizing the all-instance CAP-M1 cut inequality.

#### ✅ Q2-04x. Unrestricted per-cut deficit bound

**Status:** False. On the exact `nu3-ferry` cut \(S=\{o_0\}\), the
entering lower count is \(3\), the sole exit is fat, and
\(v_0(S)=3\) while the claimed right side is \(0\). Such a cut is not
a finite-cap Hoffman constraint.

**Sources/dependencies:**
[`proofs/Msverify/K3/Q2/DeficitBounds.md`](proofs/Msverify/K3/Q2/DeficitBounds.md)
§4.3, `unrestricted_deficit_bound_counterexample`, and
`unrestricted_deficit_inequality_is_false` in the adjacent Lean file.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### ✅ Q2-05. Uniform deficit-one lemma

**Status:** False. The exact rational `nu3-ferry` flow and finite-cap
cut have \(v_0(S)=2\).

**Sources/dependencies:** `nu2-deficit2-cert.jsonl`,
`nu3-deficit2-flow.jsonl`, Core §15, and
[`proofs/Msverify/K3/Q2/DeficitBounds.md`](proofs/Msverify/K3/Q2/DeficitBounds.md)
§4.2.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### ✅ Q2-06. PC2 holds on `nu3-ferry`

**Status:** Proven with sufficient confidence as a finite-instance fact.
The displayed \(s\)-to-\(t_3\) path and integral \(\nu\) directly
satisfy every transformed PC2 lower bound, finite cap, and divergence
equation. Exact enumeration independently finds four paths, three of
which clear all fixed-path Hoffman cuts.

**Sources/dependencies:**
[`proofs/Msverify/K3/Q2/DeficitBounds.md`](proofs/Msverify/K3/Q2/DeficitBounds.md)
§4.4, `ferry_pc2_certificate` and
`ferry_pc2_decomposition_certificate` in Lean, and
`research/K3/Q2/verification/deficit_cluster_exact.py`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### ✅ Q2-07. Uniform deficit-two lemma

**Status:** False. An exact rational flow on a 21-vertex acyclic
two-track graph has a finite-cap cut with entering lower counts
\((3,3,2,1)\), four mid exits, \(b(S)=-2\), and hence \(v_0(S)=3\).

**Sources/dependencies:**
[`proofs/Msverify/K3/Q2/DeficitBounds.md`](proofs/Msverify/K3/Q2/DeficitBounds.md)
§5, `nu3-deficit3-flow.jsonl`,
`deficit_cluster_exact.py`, and `deficit3_flow_counterexample` in Lean.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C
**Missing:** none.

#### Q2-08. Absolute finite-cap deficit bound

**Status:** Open. The exact question is whether there exists
\(C\in\mathbb N\), independent of the DAG, demand triple, fractional
flow, and cut, such that \(v_0(S)\le C\) for every \(m=q=1\)
open-regime instance and every finite-cap cut. Its negation requires
witnesses with arbitrarily large deficit. The exact \(v_0=3\) example
decides neither direction.

**Sources/dependencies:**
[`proofs/Msverify/K3/Q2/DeficitBounds.md`](proofs/Msverify/K3/Q2/DeficitBounds.md)
§6. Historical overclaims in Core §15, the roadmap/status/literature
files, session-5 handoff, and baseline policy archive are withdrawn or
explicitly annotated as superseded.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** prove an absolute bound or construct a family whose
finite-cap deficits are unbounded. A finite search cannot decide this.

#### Q2-09. Multi-relief covering induction (Q2/PC2)

**Status:** Open. The exact target is one possibly weaving
\(s\)-to-\(t_3\) path whose usable entries pay every bad cut's deficit
simultaneously, including crossing families of cuts.

**Sources/dependencies:** Q2-01--Q2-04 and
[`research/K3/Q2/README.md`](research/K3/Q2/README.md).

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** the covering theorem or an exact counterexample. Finite
zero-failure searches are evidence only.

#### Q2-10. Conditional \(m=q=1\) assembly

**Status:** Requires fresh review. The paper implication
\[
 \mathrm{CAP\!-\!M1}\land\mathrm{Q1}\land\mathrm{Q2}
 \Longrightarrow \mathrm{JS}(m=q=1)
\]
is written, but its Q1 input remains at the external-review gate and Q2 is
open.

**Sources/dependencies:** K37, Q1-24, Q2-09, and
[`research/K3/JointSelection.md`](research/K3/JointSelection.md) Addendum 3.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** external review of the composition, Lean, and—before the
antecedent can be discharged—a proof of Q2.

#### Q2-11. Joint selection restricted to \(m=q=1\)

**Status:** Open. Q1 is paper-closed; Q2 is the single open dependency in
the present conditional architecture.

**Sources/dependencies:** Q2-10.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** Q2 or a different direct proof; an exact counterexample would
refute this sufficient route but would still need separate checking against
Conjecture 1.

#### Q2-12. Conjecture JS (general joint selection)

**Status:** Open. Its exact divergence, lower-window, domination, and four
sharing-threshold clauses are fixed. JS implies \(k=3\), but the converse is
unknown.

**Sources/dependencies:** K08--K10, K13, and
[`research/K3/JointSelection.md`](research/K3/JointSelection.md) G.1.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** either prove JS directly, or supply and audit a conditional
assembly showing that compatible resolutions of the auxiliary targets
K43--K45 suffice. An exact JS counterexample would still need a separate
assessment against the original conjecture. Historical K46 is not a
mathematical prerequisite.

#### Q2-13. Exact negation \(\lnot\)JS

**Status:** Open as an existence claim; the formula itself is correctly
stated. A JS counterexample for one commodity decomposition would not
automatically refute Conjecture 1.

**Sources/dependencies:** `JointSelection.md` G.2.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** an explicit finite witness or a proof of JS.

#### Q2-14. Conjecture 1 for \(k=3\)

**Status:** Open. No current proof depends only on closed claims. B08 gives
the weaker \(d_{\max}+d_{\min}/3\) bound, not the desired
\(d_{\max}\) bound.

**Sources/dependencies:** K15 is one sufficient route; Q2-12 is another
equivalent-to-the-program sufficient route, not a known equivalence.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** prove a sufficient route such as JS/Q2, find a different
complete proof, or give an exact counterexample to the original statement.

#### Q2-15. General Morell--Skutella Conjecture 1

**Status:** Open. Approximately 5,000 certified instances with no
counterexample are computational evidence only.

**Sources/dependencies:** [`docs/PROBLEM.md`](docs/PROBLEM.md) and
[`docs/STATUS.md`](docs/STATUS.md).

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** a complete proof for all finite single-source DAGs and all
positive demands, or a finite exact counterexample covering every available
path.

## Recommended sequential work order

This is the order in which unchecked gates should be attacked, arranged by
dependency and without optimizing for an optimistic resolution.

1. **Correct the record before proving anything new.**
   B10/B11 are now complete with the false original claims separately
   certified as B10x and universal feasibility isolated as B11a. The
   Q2 deficit cluster is now exact: Q2-04 has its missing finite-cap
   hypothesis, Q2-04x/Q2-05/Q2-07 are formally refuted, Q2-06 is
   formally certified, and Q2-08 is precisely open. H04 now has an exact
   rational DAG certificate; H13/H14 have been demoted from unsupported
   false labels to obsolete/unformulated.
2. **Foundational Lean layer — complete.**
   E01/E02 and F01/F03--F11 are exact full Lean formalizations. F02 is an
   explicit externally certified input, never a silent axiom. F12--F14 are
   retired N/A after dependency recomputation.
3. **Established-results layer — complete.**
   B01--B17 have exact formal notes and full Lean verification for every
   closed project-owned claim. MS4, E07/E08, and B15a remain explicit
   external boundaries; B09a/B11a remain named open propositions.
4. **\(k=3\) support and historical layers — audit complete.**
   Every closed true/false K-item through K42 and every applicable H-item
   has a formal proof/refutation and Lean certificate. K43--K45 remain
   exact definition-only open statements; K46 and retired H-routes have no
   proof constants or live dependency edges.
5. **Externally review Q1, then formalize it.**
   Review Q1-01--Q1-24 from the exact statements, especially the relaxation
   direction, placement boundaries, strict inequalities, and PC1D terminal
   thread. Only after it survives should the all-length recurrences be
   encoded in Lean.
6. **Attack Q2-09 falsify-first.**
   The immediate exact target is a cut/path covering theorem coupling
   deficit with usable entries. Test any proposed induction against
   `nu3-ferry`, the exact deficit-three two-track flow, and crossing
   bad-cut families.
7. **Re-audit the complete dependency chain.**
   Only a closed, externally reviewed, Lean-checked Q1 + Q2 + conditional
   assembly can promote Q2-11. Only then should K15/JS be used to assess
   Q2-14. General Conjecture 1 remains a separate final target.

## Source-completeness audit

The pre-review tree contained 67 tracked Markdown files and 8 tracked Lean
files (counting the tracked `AGENTS.md` symlink separately). The Stage 0,
B10/B11, Q2-deficit, Stage 1, Stage 2, Stage 3, and Stage 4 completion
passes add proof notes, correspondence files, and exact Lean modules. The
current source-tree census is 86 Markdown files and 57 Lean files,
excluding generated `.lake` and
virtual-environment content. Every one is accounted for below. Duplicate
statements were assigned one result ID above; historical labels were
checked against their superseding audit rather than copied. Python and
certificate artifacts were inspected where a result above relies on them;
they are evidence/counterexample payloads, not independent all-instance
theorem sources.

### Root policy, migration, and navigation files

These contain policy, organization, or migration assertions rather than
unique mathematical results:

```text
AGENTS.md
CLAUDE.md
MIGRATION-REPORT.md
MIGRATION.md
README.md
REVIEW.md
```

`AGENTS.md` is the tracked symlink to `CLAUDE.md`; it is not a second
mathematical source. `REVIEW.md` is this newly created ledger and was not
one of the 75 preexisting sources counted above.

### Canonical proof and formalization files

```text
proofs/README.md
proofs/Msverify.lean
proofs/Msverify/EstablishedBounds/Formalization.md
proofs/Msverify/EstablishedBounds/CostCounterexample.lean
proofs/Msverify/EstablishedBounds/General.lean
proofs/Msverify/EstablishedBounds/Location.lean
proofs/Msverify/EstablishedBounds/Proof.md
proofs/Msverify/EstablishedBounds/README.md
proofs/Msverify/EstablishedBounds/SpliceDAG.lean
proofs/Msverify/EstablishedBounds/SpliceEquivalence.lean
proofs/Msverify/EstablishedBounds/Structural.lean
proofs/Msverify/EstablishedBounds/TheoremF.lean
proofs/Msverify/EstablishedBounds/TheoremF.md
proofs/Msverify/ExternalInputs/ExternalInputs.lean
proofs/Msverify/ExternalInputs/Formalization.md
proofs/Msverify/ExternalInputs/MorellSkutella4.lean
proofs/Msverify/ExternalInputs/Proof.md
proofs/Msverify/ExternalInputs/README.md
proofs/Msverify/Foundations.lean
proofs/Msverify/Foundations/Definitions.lean
proofs/Msverify/Foundations/FlowBasics.lean
proofs/Msverify/Foundations/Formalization.md
proofs/Msverify/Foundations/PrefixCrossing.lean
proofs/Msverify/Foundations/Proof.md
proofs/Msverify/Foundations/README.md
proofs/Msverify/Foundations/SuccessorClosed.lean
proofs/Msverify/Foundations/WindowAlgebra.lean
proofs/Msverify/K2/Formalization.md
proofs/Msverify/K2/K2.lean
proofs/Msverify/K2/Proof.md
proofs/Msverify/K2/README.md
proofs/Msverify/K3/Core/AcyclicityShield.lean
proofs/Msverify/K3/Core/BridgeSafety.lean
proofs/Msverify/K3/Core/CapCounterexamples.lean
proofs/Msverify/K3/Core/CarrierFeasibility.lean
proofs/Msverify/K3/Core/ChainLemma.lean
proofs/Msverify/K3/Core/Counterexamples.lean
proofs/Msverify/K3/Core/Counterexamples.md
proofs/Msverify/K3/Core/DamageAndLowerSide.lean
proofs/Msverify/K3/Core/DistinctThinExits.lean
proofs/Msverify/K3/Core/FinalCap.lean
proofs/Msverify/K3/Core/Formalization.md
proofs/Msverify/K3/Core/HistoricalCounterexamples.lean
proofs/Msverify/K3/Core/OpenFaces.lean
proofs/Msverify/K3/Core/OpenFaces.md
proofs/Msverify/K3/Core/PC1Preliminary.lean
proofs/Msverify/K3/Core/Proof.md
proofs/Msverify/K3/Core/README.md
proofs/Msverify/K3/Core/SafetyAlgebra.lean
proofs/Msverify/K3/Core/SimultaneousCaps.lean
proofs/Msverify/K3/Core/SingleCap.lean
proofs/Msverify/K3/Core/SubtractionAndTightSafety.lean
proofs/Msverify/K3/Core/T3Reduction.lean
proofs/Msverify/K3/Core/ThinCoLocation.lean
proofs/Msverify/K3/Core/TwoPathSelection.lean
proofs/Msverify/K3/Core/UnblockabilityMass.lean
proofs/Msverify/K3/Core/UnitsOfN.lean
proofs/Msverify/K3/Core/UnitsOfNFull.lean
proofs/Msverify/K3/Core/ZForcing.lean
proofs/Msverify/K3/Historical/Counterexamples.lean
proofs/Msverify/K3/Historical/Counterexamples.md
proofs/Msverify/K3/Historical/Formalization.md
proofs/Msverify/K3/Historical/GraphCertificates.lean
proofs/Msverify/K3/Historical/Proof.md
proofs/Msverify/K3/Historical/Proofs.lean
proofs/Msverify/K3/Historical/README.md
proofs/Msverify/K3/Historical/RetiredRoutes.md
proofs/Msverify/K3/Historical/WindowCutCertificates.lean
proofs/Msverify/K3/Q1/CoverageAppendix.md
proofs/Msverify/K3/Q1/Formalization.md
proofs/Msverify/K3/Q1/PC1D.md
proofs/Msverify/K3/Q1/README.md
proofs/Msverify/K3/Q1/S2X.md
proofs/Msverify/K3/Q1/reviews/InternalAudit.md
proofs/Msverify/K3/Q1/verification/README.md
proofs/Msverify/K3/Q2/DeficitBounds.lean
proofs/Msverify/K3/Q2/DeficitBounds.md
proofs/Msverify/K3/Q2/Formalization.md
proofs/Msverify/K3/Q2/README.md
proofs/Msverify/Shared/Basic.lean
proofs/Msverify/Shared/DAGPathExtraction.lean
proofs/Msverify/Shared/DirectedCuts.lean
proofs/Msverify/Shared/FiniteProbability.lean
proofs/Msverify/Shared/FiniteRelation.lean
proofs/Msverify/Shared/FiniteSumEquality.lean
proofs/Msverify/Shared/IntegralFlowDecomposition.lean
proofs/Msverify/Shared/IntegralMaxFlow.lean
proofs/Msverify/Shared/IntegralPathDecomposition.lean
proofs/Msverify/Shared/IntegralTransshipment.lean
proofs/Msverify/Shared/README.md
proofs/Msverify/Shared/SSUF.lean
```

Disposition:

- EstablishedBounds is the canonical complete B01--B17 package, including
  B10x, the named open propositions B09a/B11a, and explicit external
  premises E03/E07/E08/B15a. Its exact Python adversarial gate is
  `proofs/Msverify/EstablishedBounds/verification/theorem_f_exact.py`.
- K2 duplicates F02--F03 and B01--B03 at greater expository depth; its older
  Lean file remains a partial specialization, while `General.lean` is the
  full graph-level formalization boundary.
- Foundations is the canonical complete F01--F11 package; it records
  F12--F14 as retired N/A. ExternalInputs is the canonical Stage 0 boundary.
- K3 Core retains the original F01--F14 source sections, K01--K46, the
  historical Q1 template entries,
  Q2-01--Q2-08, and the status corrections called out in the executive
  verdict. The adjacent K3/Q2 proof package is the authoritative
  Q2-04--Q2-08 deficit audit.
- K3 Historical is the canonical H01--H29 audit package. Its valid local
  lemmas and exact counterexamples are certified without creating any live
  dependency edge; retired routes remain preserved in the archive and are
  explicitly N/A.
- Q1 is Q1-01--Q1-24.
- Shared Lean supplies the reusable graph/flow infrastructure for E01/E02,
  F01, F04, and F07.
- The `README` and `Formalization.md` files add correspondence/status
  metadata, not new theorems.

### Live research files

```text
research/K3/README.md
research/K3/JointSelection.md
research/K3/Q2/OpenObligations.lean
research/K3/Q2/README.md
research/K3/Q2/certificates/README.md
research/K3/Q2/verification/README.md
```

Disposition: JointSelection contains the exact global open propositions
K43--K45 and Q2-10--Q2-15; K46 is preserved there only as an
unformulated historical route. The Q2 package is Q2-01--Q2-09.
`OpenObligations.lean` itself declares only a `True` registry marker, so
no `L` gate is satisfied by it. Exact definition-only encodings of
K43--K45 instead live in `K3/Core/OpenFaces.lean`; those encodings are
not proofs.

### Audit files

```text
audits/README.md
audits/2026-07-23/AUDIT-BRIEF.md
audits/2026-07-23/README.md
audits/2026-07-23/reviews/REVIEW-PACKET-2.md
audits/2026-07-23/reviews/REVIEW-PACKET-3.md
audits/2026-07-23/reviews/REVIEW-PACKET-FC.md
audits/2026-07-23/reviews/REVIEW-S17-ROUND8.md
audits/2026-07-23/verification/README.md
audits/global/GAPS.md
audits/global/INVENTORY-2.md
audits/global/INVENTORY.md
```

Disposition:

- `AUDIT-BRIEF.md` defines review policy/deliverables; it proves nothing.
- Packets 2/3/FC and the round-8 review supply the `A` gates and corrections
  for K20, K36--K40, F12--F14, and Q1-03--Q1-13.
- INVENTORY/INVENTORY-2/GAPS were treated as indices, not authorities.
  Their C1--C33 and G1--G16 claims are all represented above. In particular,
  the inherited “proved” label for the original B10 text is replaced by the
  B10/B10x correction record; inherited labels are also overridden for
  K30--K31, K41--K46, Q2-03, and Q2-08 where the actual argument did not
  support them.

### Problem, literature, dependency, roadmap, and status files

```text
docs/DEPENDENCIES.md
docs/LITERATURE.md
docs/PROBLEM.md
docs/ROADMAP.md
docs/STATUS.md
```

Disposition:

- `PROBLEM.md` supplies the exact conjectures, E04--E09, and B14--B16.
- `LITERATURE.md` supplies E07--E12 and review history; reported absence or
  novelty searches are not mathematical theorems.
- `DEPENDENCIES.md`/`deps.json` were checked against the dependency order
  here. The old `PC2Deficit1` note conflating a finite counterexample
  with unboundedness has been replaced by separate deficit-one,
  deficit-two, and absolute-bound nodes.
- `ROADMAP.md` and `STATUS.md` contain no additional proved result. Their
  former “no constant deficit bound” wording is withdrawn by Q2-08.

### Historical proof attempts, sessions, roadmaps, and report

```text
archive/README.md
archive/failed-proof-attempts/NOTES-H1.md
archive/failed-proof-attempts/NOTES-K3.md
archive/failed-proof-attempts/PROOF-K3.md
archive/failed-proof-attempts/README.md
archive/formalization/LEAN-CORRESPONDENCE.md
archive/formalization/MSVERIFY-TEMPLATE-README.md
archive/formalization/README.md
archive/old-roadmaps/NEXT-OLD.md
archive/old-roadmaps/README.md
archive/old-roadmaps/TARGETS.md
archive/project-policy/CLAUDE-baseline.md
archive/project-policy/README.md
archive/reports/README.md
archive/reports/REPORT.md
archive/sessions/README.md
archive/sessions/pre-audit/HANDOFF.md
archive/sessions/pre-audit/SOLUTION-README.md
archive/sessions/session-5/HANDOFF.md
archive/superseded-proofs/EstablishedBounds-Proof-before-Theorem-F-repair.md
```

Disposition:

- `NOTES-H1.md` is H01--H05.
- `NOTES-K3.md` is H06--H23 plus historical antecedents of B10--B11.
- `EstablishedBounds-Proof-before-Theorem-F-repair.md` is the byte-identical
  pre-repair source for B10x; its SHA-256 is retained so the mathematical
  correction loses no historical information.
- `PROOF-K3.md` is the superseded source for K01--K35 and H24--H29; every
  false closing claim is separated from the surviving local lemma above.
- `LEAN-CORRESPONDENCE.md` is the basis for every `L` judgment; the template
  and archive readmes add no theorems.
- `NEXT-OLD.md` and `TARGETS.md` are historical queues. Every actual target
  is either H/K/Q1/Q2 above; empirical objectives were not promoted.
- `CLAUDE-baseline.md` is policy/status history. Its former “no constant
  bound” sentence is annotated as an erroneous historical claim,
  superseded by Q2-08.
- `REPORT.md` duplicates B03--B17 and computational campaign summaries.
- Both handoffs and `SOLUTION-README.md` are supersession/status records;
  their mathematical claims map to the same IDs and were not counted twice.

### Experiment and verification documentation

```text
experiments/README.md
experiments/legacy/README.md
experiments/legacy/results/SUMMARY.md
experiments/legacy/results/exact-upgrade.md
verification/README.md
```

These document computational evidence, exact-certificate conventions, and
reproduction commands. They create no all-instance theorem. Their payloads
support the `A` gates for false/open entries such as H06--H09, H13--H18,
H21, H28, K05, K38--K39, Q1's finite gates, and Q2-05--Q2-07.

## Lean coverage audit

The eight pre-review Lean sources are:

```text
proofs/Msverify.lean
proofs/Msverify/K2/K2.lean
proofs/Msverify/K3/Core/SafetyAlgebra.lean
proofs/Msverify/K3/Core/UnitsOfN.lean
proofs/Msverify/Shared/Basic.lean
proofs/Msverify/Shared/DirectedCuts.lean
proofs/Msverify/Shared/FiniteSumEquality.lean
research/K3/Q2/OpenObligations.lean
```

The B10/B11 pass adds:

```text
proofs/Msverify/EstablishedBounds/TheoremF.lean
```

The Q2 deficit pass adds:

```text
proofs/Msverify/K3/Q2/DeficitBounds.lean
```

The Stage 0 and Stage 1 closure passes add the external-input, shared
graph/flow, and foundation modules listed in the canonical source census
above, including:

```text
proofs/Msverify/Foundations.lean
proofs/Msverify/Foundations/Definitions.lean
proofs/Msverify/Foundations/FlowBasics.lean
proofs/Msverify/Foundations/PrefixCrossing.lean
proofs/Msverify/Foundations/SuccessorClosed.lean
proofs/Msverify/Foundations/WindowAlgebra.lean
```

The Stage 2 closure pass adds:

```text
proofs/Msverify/EstablishedBounds/General.lean
proofs/Msverify/EstablishedBounds/Structural.lean
proofs/Msverify/EstablishedBounds/SpliceEquivalence.lean
proofs/Msverify/EstablishedBounds/SpliceDAG.lean
proofs/Msverify/EstablishedBounds/CostCounterexample.lean
proofs/Msverify/EstablishedBounds/Location.lean
```

The Stage 4 closure pass adds:

```text
proofs/Msverify/K3/Historical/Proofs.lean
proofs/Msverify/K3/Historical/Counterexamples.lean
proofs/Msverify/K3/Historical/GraphCertificates.lean
proofs/Msverify/K3/Historical/WindowCutCertificates.lean
```

Exact conclusions:

- Corrected B10 and conditional B11 are exact full matches over every
  linear ordered field. The same file Lean-checks B10x's rational
  counterexamples and fixed-peel boundary leaf.
- Fully matched Stage 1 results: F01 and F03--F11. F06 includes every
  terminal placement, derived entering-arc zero, and supply sum; F08/F09
  are graph-connected all-arc certificates; F10 includes all four source
  placements and strict/weak prefixes.
- F02 is not marked `[x] L`: it remains the externally certified
  decomposition theorem, represented by an exact explicit witness
  proposition. Its arc-load consequence is Lean-proved from that witness.
- B01--B08 are full graph-level results for arbitrary finite ranked DAGs
  in the sorted-demand normal form used by the paper. B02--B08 pass MS4 as
  an explicit proposition argument. The literal residual, strict, every-\(q\),
  sharp floor-dependent, and \(d_{\min}/3\) conclusions are all separate
  declarations.
- B09 is one exact Lean equivalence between the finite route-mixture graph
  conjecture and AC. Its reverse direction constructs an honest ranked DAG,
  classifies every actual terminal path, and preserves all core-coordinate
  incidences. F02 supplies the published equivalence from flow vectors to
  route mixtures.
- B12--B13 prove the exact pairwise-incomparability, strict-cardinality,
  ratio, positive-overlap, and heavy-pair forms.
- B14--B16 formalize a feasible fractional multiflow, exhaustive actual
  paths/routings, both cost negations, B15's literal convex-hull
  contradiction, and the exact four-good-routings count. Ordinary kernel
  `decide` is used; no `native_decide` theorem axiom remains.
- B17 includes the one/two-commodity exclusions, general chain-tail and
  graph-class exclusions, and the exact \(k=3\) lower/upper threshold pair.
- The closed Stage 3 items listed in the executive verdict have exact
  graph/path-level Lean formalizations; K41 and K42 have exact Lean
  counterexamples. K43--K45 are encoded only as open propositions, and
  K46 has no proposition to encode.
- H01--H03, H10--H12, H15, and the conditional H19 implication are
  Lean-verified. H03 includes finite affine avoidance and relative
  generic density in the routing-load convex hull, not an assumed density
  premise. H04, H06, H07, H16, H18, H21, and the precise standalone H28
  matrix claim have exact Lean refutations. H04, H06, H07, H16, H18, and
  H21 additionally have full DAG, fractional-flow, actual-path/routing,
  mixture, or derived-window/cut certificates as applicable. The finite
  graph/path arithmetic is independently replayed in exact rational
  arithmetic; every other H-item is retired N/A rather than represented
  by an axiom, placeholder, or `True` marker.
- There is no Lean proof of B09a, B11a, K43--K45, Q1, Q2, JS, \(k=3\),
  or Conjecture 1.
- Q2-04x, Q2-05, Q2-06, and Q2-07 have full exact finite-graph
  certificates in Lean. Q2-04 has only its final integer comparison in
  Lean because CAP-M1 remains a paper dependency. Q2-08 has no Lean
  theorem because it is open.
- `OpenObligations.lean` certifies no mathematical open proposition.

## Omission and consistency checks to rerun after edits

1. Every preexisting tracked `.md` and `.lean` path must continue to occur
   in the source-completeness section above.
2. Every heading containing `Theorem`, `Lemma`, `Corollary`, `Proposition`,
   `Claim`, `Fact`, or an explicit refutation in the canonical/historical
   proof files must map to one result ID.
3. Every dependency in `docs/deps.json` must map to an ID or to a
   definition/external input.
4. No `[x] L` may be justified by a scalar proxy, one theorem part,
   explicit unproved hypothesis, comment, or `True`.
5. No false/open result may be cited downstream as true; no computation may
   satisfy `M`; and no result may receive `[x] C` until all of its applicable
   gates are checked.
