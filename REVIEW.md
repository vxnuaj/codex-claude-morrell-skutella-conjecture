# Mathematical review and formalization ledger

Snapshot: 2026-07-24, branch `repo-reorganization`, base commit
`69ddd69`.

This is the canonical work queue for reviewing the mathematics in this
repository. It does **not** promote computational evidence to proof and it
does **not** claim that the \(k=3\) case or Conjecture 1 is solved.

## Executive verdict

- **Conjecture 1 for \(k=2\)** is proved on paper with sufficient
  confidence, conditional only on the published Morell--Skutella Theorem 4.
  The existing Lean file verifies the arithmetic reduction, not the complete
  graph-level theorem.
- **Stage 0 (E01--E12) has been source- and scope-audited.** E01 and E02
  now have self-contained project proofs. E03--E12 have exact source
  statements and explicit non-implications, but their published proofs are
  not reproduced and none of E01--E12 has a full Lean proof. The canonical
  boundary package is
  [`proofs/Msverify/ExternalInputs/`](proofs/Msverify/ExternalInputs/).
- **The chain-tail theorem, the general additive bound, the
  \(d_{\min}/3\) bound for \(k=3\), and the splice-closure equivalence** have
  complete paper proofs that survived the repository audit. None has a full
  Lean formalization.
- **Corrected Theorem F′ is formally Lean-verified.** The fresh audit found
  that the original theorem was false as written, not merely underproved:
  its unconditional \(w+\ell\) bound, width lower bound, “nearest grid”
  gloss, and joint-gap/fixed-peel interpretation all fail. The replacement
  proves every upper/lower membership case from
  \(w+\ell\le\rho _2<e_3\). Its conditional constrained-rounding
  implication is also verified; universal coupled feasibility remains
  open.
- **The core \(k=3\) support layer contains many sound paper lemmas**, and
  FINAL-CAP survived two independent adversarial reviews. The surviving
  lemmas do not prove joint path selection.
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
- The Lean project compiles without `sorry` or custom axioms. It fully
  verifies corrected B10, conditional B11, and the finite-graph
  Q2-04x/Q2-05/Q2-06/Q2-07 certificates, but remains deliberately
  partial for the global theorems. `OpenObligations.lean` proves only a
  registry marker `True`; it does not formalize or prove the open
  propositions.

Ledger count: **178 distinct results** after deduplication—77 proven with
sufficient confidence, 19 requiring fresh review, 20 open, 26 false, and
36 obsolete. These counts classify mathematical statements, not files;
different write-ups of the same theorem are intentionally one result.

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

Thus “proved with sufficient confidence” is a paper-level mathematical
judgment, while an unchecked `C` records remaining project work. For a false
claim, `M` means a standalone formal refutation rather than a proof of the
false statement.

Status vocabulary used below is exactly:

- **Proven with sufficient confidence** — complete paper argument audited,
  or an explicitly identified standard/published external theorem.
- **Requires fresh review** — a plausible complete argument exists, but a
  defect, compression, or unmet review gate prevents the stronger label.
- **Open** — no complete proof or exact refutation is present.
- **False** — an exact counterexample or a direct logical counterexample is
  present.
- **Obsolete** — superseded or withdrawn; truth is stated separately where
  useful, but the claim must not be used as a live dependency.

## Dependency-ordered result ledger

### Stage 0 — external inputs and published boundary results

The Stage 0 source/scope audit itself is complete. No E01--E12 result
header is green, because the ledger reserves green for `C`: every entry
still lacks a full exact Lean proof, and E03--E12 also lack a
self-contained project reproduction of the published proof.

#### E01. Integral max-flow/min-cut

**Status:** Proven with sufficient confidence. The exact finite
integer-capacity decision form used by two-path selection now has a
self-contained augmenting-path proof.

**Sources/dependencies:** cited by Theorem TP in
[`proofs/Msverify/K3/Core/Proof.md`](proofs/Msverify/K3/Core/Proof.md);
formal statement, proof, and scope audit in
[`proofs/Msverify/ExternalInputs/Proof.md`](proofs/Msverify/ExternalInputs/Proof.md#e01-integral-max-flowmin-cut).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

**Lean:** `STCutCondition` and `IntegralSTFlow` are exact finite interfaces,
and `stCutCondition_of_flow` proves necessity. The sufficiency theorem
`stFlow_of_galeHoffman` explicitly assumes E02 sufficiency, so it is not a
full Lean proof of E01.
**Missing:** unconditional exact Lean formalization of integral
max-flow/min-cut.

#### E02. Gale--Hoffman integral transshipment feasibility

**Status:** Proven with sufficient confidence. For integral lower/upper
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

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

**Lean:** `BoundedTransshipment`, `HoffmanCutCondition`, and
`boundedTransshipment_implies_cutCondition` are exact for finite upper
bounds. `GaleHoffmanSufficiency` is a proposition interface for which no
proof is supplied, not a theorem or axiom.
**Missing:** Lean proof of sufficiency and the \(+\infty\) extension.

#### E03. Morell--Skutella Theorem 4 (MS4)

**Status:** Proven with sufficient confidence (published external theorem).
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

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C

**Lean:** `MorellSkutella4` records the exact load/convex-combination
conclusion for a supplied finite route family. It does not encode the
common-DAG/path-validity hypothesis or the universal graph theorem, and K2
still supplies its per-arc consequence as an explicit hypothesis.
**Missing:** a self-contained reproduction/audit of the published proof and
a full Lean proof.

#### E04. Dinitz--Garg--Goemans one-sided upper theorem

**Status:** Proven with sufficient confidence (published background result):
an unsplittable flow satisfies \(y_a\le x_a+d_{\max}\) on every arc.

**Sources/dependencies:** [`docs/PROBLEM.md`](docs/PROBLEM.md) §5.1 and the
reference ledger. The exact strict source theorem and its weaker repository
form are distinguished in the
[`external-input note`](proofs/Msverify/ExternalInputs/Proof.md#e04-dinitz--garg--goemans-upper-side-theorem).
It is contextual, not a dependency of the new proofs.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** a self-contained project proof and full graph-level Lean
formalization. The Lean package records only the exact upper-error predicate.

#### E05. Morell--Skutella one-sided lower theorem and essential tightness

**Status:** Proven with sufficient confidence (published background result):
there is an unsplittable \(y\) with \(y_a\ge x_a-d_{\max}\), and the
one-sided error is essentially tight.

**Sources/dependencies:** [`docs/PROBLEM.md`](docs/PROBLEM.md) §5.2 and the
[`external-input note`](proofs/Msverify/ExternalInputs/Proof.md#e05-morell--skutella-lower-side-theorem-and-tightness).

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** a self-contained reproduction of the published proof and
tightness construction, and full Lean.

#### E06. Morell--Skutella simultaneous factor-two theorem

**Status:** Proven with sufficient confidence (published background result):
\(x_a/2-d_{\max}\le y_a\le2x_a+d_{\max}\).

**Sources/dependencies:** [`docs/PROBLEM.md`](docs/PROBLEM.md) §5.3 and the
[`external-input note`](proofs/Msverify/ExternalInputs/Proof.md#e06-morell--skutella-simultaneous-factor-two-theorem).

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** a self-contained reproduction of the published proof and full
Lean.

#### E07. Planar single-source theorem

**Status:** Proven with sufficient confidence (published external theorem).
Conjecture 1 holds on planar single-source DAGs; the cost-preserving planar
variant uses \(2d_{\max}\) additive error.

**Sources/dependencies:** [`docs/PROBLEM.md`](docs/PROBLEM.md) §5.5 and
[`docs/LITERATURE.md`](docs/LITERATURE.md). It justifies the necessary
nonplanarity of any counterexample. Exact rational/real and cost scopes are
in the
[`external-input note`](proofs/Msverify/ExternalInputs/Proof.md#e07-planar-single-source-theorem).

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** a self-contained reproduction of the published planar proofs
and full graph/planarity Lean formalization.

#### E08. Series-parallel multiflow theorem

**Status:** Proven with sufficient confidence (published external theorem).
Every fractional multiflow on a series-parallel digraph is a convex
combination of unsplittable multiflows with strict error below
\(d_{\max}\).

**Sources/dependencies:** [`docs/PROBLEM.md`](docs/PROBLEM.md) §5.6 and
[`docs/LITERATURE.md`](docs/LITERATURE.md). It excludes
series-parallel counterexamples. The aggregate-load/strict-inequality scope
is fixed in the
[`external-input note`](proofs/Msverify/ExternalInputs/Proof.md#e08-series-parallel-multiflow-theorem).

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** a self-contained reproduction of the published proof and full
Lean formalization of directed series-parallel multiflows.

#### E09. Cost transfer from Conjecture 1

**Status:** Proven with sufficient confidence (published external
conditional theorem). Conjecture 1 would imply a cost-preserving result
with two-sided additive error \(2d_{\max}\).

**Sources/dependencies:** [`docs/PROBLEM.md`](docs/PROBLEM.md) §5.7 and
[`docs/LITERATURE.md`](docs/LITERATURE.md); exact algorithmic hypothesis,
nonnegative-cost scope, and conclusion in the
[`external-input note`](proofs/Msverify/ExternalInputs/Proof.md#e09-conditional-cost-transfer).

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** a self-contained reproduction of the published transfer proof
and full Lean.

#### E10. Liu--Reis parallel-prefix bound

**Status:** Proven with sufficient confidence (published external special
case). The exact scope is the weighted-chairman/parallel-prefix family, not
the general DAG conjecture.

**Sources/dependencies:** [`docs/LITERATURE.md`](docs/LITERATURE.md). It
inspired the historical EDF and ordered-prefix architectures but is not a
logical input to the current Q1 proof. Exact assignment constraints and the
sharp constant are in the
[`external-input note`](proofs/Msverify/ExternalInputs/Proof.md#e10-liu--reis-weighted-chairman--parallel-prefix-theorem).

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C

**Lean:** `LiuReisStatement` records the exact finite theorem statement but
has no proof.
**Missing:** a self-contained reproduction of the published proof and full
Lean.

#### E11. Unsplittable transshipment one-sided theorems

**Status:** Proven with sufficient confidence (published external
theorems). Direct PDF inspection verifies an upper routing
\(y^+_a<x_a+d_{\max}\) and a generally different lower routing
\(y^-_a>x_a-d_{\max}\). They are not a simultaneous two-sided theorem.

**Sources/dependencies:** [`docs/LITERATURE.md`](docs/LITERATURE.md),
Debgupta--Morell--Skutella, ICALP 2026, Theorems 3 and 6 and Remark 5;
exact note
[`here`](proofs/Msverify/ExternalInputs/Proof.md#e11-unsplittable-transshipment-one-sided-theorems).
This is contextual and unused downstream.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** a self-contained reproduction of the published algorithms and
proofs and a graph-level Lean formalization. Simultaneous two-sided
transshipment rounding remains open.

#### E12. Outerplanar cut-condition congestion bounds

**Status:** Proven with sufficient confidence (published external theorem).
The current bound is \(2d_{\max}\). The earlier \(18d_{\max}/5\) theorem is
valid but superseded, not the current frontier. The current paper also
proves the lower bound \(4/3-\varepsilon\).

**Sources/dependencies:** [`docs/LITERATURE.md`](docs/LITERATURE.md),
Alemán Espinosa--Schlomberg, ICALP 2026, Theorems 1 and 2; predecessor
Alemán-Espinosa--Kumar, IPCO 2025, Theorem 3.1. Exact statements and scope
are in the
[`external-input note`](proofs/Msverify/ExternalInputs/Proof.md#e12-outerplanar-cut-condition-congestion-bounds).
The result is orthogonal and unused.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** self-contained reproduction of the published proof and a full
Lean formalization of undirected outerplanar multicommodity routing.

### Stage 1 — definitions and elementary flow infrastructure

#### F01. D0 definitions and the fixed-decomposition convention

**Status:** Proven with sufficient confidence as definitions. This includes
cuts, divergence, the floor chain, \(c,q,m,\rho_1,\rho_2\), \(p_i\),
\(x'\), \(w,\ell\), lower/upper integer windows, supplies, and
“final-good.” The commodity decomposition is fixed once and all windows
depend on it.

**Sources/dependencies:** Core §0 and
[`audits/global/INVENTORY.md`](audits/global/INVENTORY.md) D0.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Lean:** exact cut/divergence definitions are in `Basic.lean` and
`DirectedCuts.lean`; scalar window definitions are in
`SafetyAlgebra.lean`. The complete D0 block—including the floor-chain
construction, commodity-flow objects, path indicators, supplies, and
final-goodness—is not yet encoded.

#### F02. Path decomposition and the arc-load bound (F1 / K2 Lemma 2.1)

**Status:** Proven with sufficient confidence. Every nonnegative
conservative single-source/single-sink flow on a finite DAG decomposes into
weighted directed paths; hence an arc load is at most the flow value.

**Sources/dependencies:** Core Lemma F1 and K2 Lemma 2.1. This supplies
\(0\le p_i(a)\le1\) throughout the project.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** exact graph-level Lean formalization.

#### F03. Scaling and sums of flows (K2 Lemma 2.2)

**Status:** Proven with sufficient confidence. Nonnegative scaling and
finite sums preserve the stated divergence and values.

**Sources/dependencies:** [`proofs/Msverify/K2/Proof.md`](proofs/Msverify/K2/Proof.md).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** exact graph-level Lean theorem.

#### ✅ F04. Crossing identity (F2)

**Status:** Proven with sufficient confidence and fully Lean-verified. For
every vertex set, outflow minus inflow equals the summed divergence; the
successor-closed specialization is also exact.

**Sources/dependencies:** Core Lemma F2 and
[`proofs/Msverify/Shared/DirectedCuts.lean`](proofs/Msverify/Shared/DirectedCuts.lean).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [x] L · [x] C

#### F05. Path crossing bounds (F3)

**Status:** Proven with sufficient confidence. Entries and exits of a
directed path alternate, with the precise endpoint corrections used in cut
arguments.

**Sources/dependencies:** Core Lemma F3; used by L1/L1′, M, ASH, and bridge
arguments.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** exact finite-path Lean formalization.

#### F06. Successor-closed unreachability (U)

**Status:** Proven with sufficient confidence. If a successor-closed set
contains \(s\), every arc entering it is unreachable from \(s\), so all
commodity loads and path indicators vanish there.

**Sources/dependencies:** Core Lemma U; repairs the omitted \(s\in S\)
Hoffman cases in L1 and L1′.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** graph reachability and flow-support formalization in Lean.

#### F07. Equality from pointwise domination and equality of sums

**Status:** Proven with sufficient confidence and fully Lean-verified. If
finite families satisfy pointwise \(f\le g\) and the required sum
inequality/equality, equality holds pointwise.

**Sources/dependencies:**
[`proofs/Msverify/Shared/FiniteSumEquality.lean`](proofs/Msverify/Shared/FiniteSumEquality.lean);
used in UN(1).

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [x] L · [ ] C
**Missing:** a standalone Markdown proof note; the Lean theorem itself is
exact.

#### F08. Scalar window algebra (AL.1--AL.7)

**Status:** Proven with sufficient confidence. The seven pointwise window,
load, and ceiling inequalities in Core Lemma AL have complete algebraic
proofs.

**Sources/dependencies:** Core §2. Lean verifies scalar bodies of AL.2,
AL.3, AL.4, AL.5, AL.6, and AL.7a.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** one exact arc-quantified Lean theorem covering every part;
AL.1 and all graph-derived hypotheses must be connected formally.

#### F09. Ultrathin lemma (AL8)

**Status:** Proven with sufficient confidence for the stated parts. AL8(a)
is Lean-verified as a scalar equivalence; AL8(b,c) are paper-only.

**Audit note:** the later review proves the stronger \(m=1\) conclusion
\(x_a<d_3=c\Rightarrow n^0_{\mathrm{lo}}(a)=0\) directly from
\(x'+\ell\le x<c\). The canonical AL8(c) still states only
\(\le1\); this is a synchronization improvement, not a contradiction.

**Sources/dependencies:** Core Lemma AL8 and the post-review note in Core
§12.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** integrate the sharpened statement and formalize all parts in
Lean.

#### F10. Prefix crossing inequalities (PRE)

**Status:** Proven with sufficient confidence. The four prefix inequalities
for \(s\in S\) and \(s\notin S\) follow path-by-path from alternation in a
topological arc order.

**Sources/dependencies:** Core Lemma PRE; independently reviewed in the Q1
audit and used by REL, S2X, and PC1D.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** exact ordered-path/flow Lean formalization.

#### F11. \(t_3\)-unreachable region (Z-REGION)

**Status:** Proven with sufficient confidence. The region
\(U_3=\{v:v\not\rightsquigarrow t_3\}\) is successor-closed and commodity
3 has zero load on every arc whose head lies in \(U_3\).

**Sources/dependencies:** Core Lemma Z-REGION; used in PC1 and REL-PC1D.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean reachability/support proof.

#### F12. Buffer caps (BUF)

**Status:** Obsolete (locally proved). The in-transit buffer inequalities
are valid, but the BUF/GAP architecture is superseded by the enhanced-run
Q1 proof and is not a live dependency.

**Sources/dependencies:** Core Lemma BUF; round-5 review recorded it sound.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** no Lean; do not invest unless this route is revived.

#### F13. Gap telescope (GAP/GAP+)

**Status:** Obsolete (locally proved after correction). The coordinatewise
positive-part and interval/prefix forms survived review, but the proof route
they served is superseded.

**Sources/dependencies:** Core Lemma GAP and the round-5 correction.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** a consolidated exact statement and Lean, only if revived.

#### F14. Ordered-model pump bounds (OM-M)

**Status:** Obsolete (locally proved). The joint-pump, commodity-3 cascade,
and shared exit-budget facts are true paper lemmas, but the final Q1 proof
does not rely on this historical aggregate route.

**Sources/dependencies:** Core Lemma OM-M.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean and a reason to retain it in the live dependency graph.

### Stage 2 — established global bounds and reformulations

#### B01. Floor-chain properties (Lemma 1 / K2 Lemma 4.2)

**Status:** Proven with sufficient confidence. The reverse-induction proof
establishes divisibility, monotonicity, and residual bounds.

**Sources/dependencies:**
[`proofs/Msverify/EstablishedBounds/Proof.md`](proofs/Msverify/EstablishedBounds/Proof.md)
and the expanded K2 note. `K2.chain_facts` exactly formalizes the \(k=2\)
specialization, not general \(k\).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** general-\(k\) Lean formalization.

#### B02. Residual-riding bound (Lemma 2 / K2 Lemma 5.2)

**Status:** Proven with sufficient confidence, conditional on MS4. Routing
the original residuals on the MS4 paths changes each arc by at most
\(e_1+\sum_i\rho_i\).

**Sources/dependencies:** EstablishedBounds Lemma 2 and K2 Lemma 5.2.
`K2.residual_riding_arc` verifies the \(k=2\) per-arc algebra only.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** full flow construction and general finite-sum Lean theorem.

#### B03. Theorem A — Conjecture 1 for \(k=2\)

**Status:** Proven with sufficient confidence, conditional on published MS4.
This is the same mathematical theorem in the EstablishedBounds and K2
notes, not two separate results.

**Sources/dependencies:** B01, B02, E03; full paper proof in
[`proofs/Msverify/K2/Proof.md`](proofs/Msverify/K2/Proof.md).
`K2.k2_arc` proves only the per-arc reduction with MS4 supplied as a
hypothesis.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** commodity decomposition, rounded-flow construction, and MS4
integration in a full graph-level Lean theorem.

#### B04. Theorem B — divisibility chain on the \(k-1\) smallest demands

**Status:** Proven with sufficient confidence, conditional on MS4.

**Sources/dependencies:** B02 and E03; canonical proof in
EstablishedBounds. It supplies the \(d_3\mid d_2\) complement of the open
\(k=3\) regime.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** full Lean.

#### B05. Lemma R — open-regime reduction

**Status:** Proven with sufficient confidence. For \(k=3\),
\(d_3\mid d_2\) is already settled by B04, so the remaining program may
assume \(d_3\nmid d_2\).

**Sources/dependencies:** Core Lemma R.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean corollary from B04.

#### B06. Theorem C — general additive two-sided bound

**Status:** Proven with sufficient confidence, conditional on MS4:
\[
 |y_a-x_a|\le d_{\max}+\sum_{i=3}^k d_{(i)},
\]
with the sharper residual formula stated in the proof.

**Sources/dependencies:** B01, B02, E03.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** full Lean.

#### B07. Corollary D — \(k=3\) within \(d_{\min}\)

**Status:** Proven with sufficient confidence as an immediate specialization
of B06.

**Sources/dependencies:** EstablishedBounds Corollary D.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean.

#### B08. Corollary D′ — \(k=3\) within \(d_{\min}/3\)

**Status:** Proven with sufficient confidence, conditional on MS4. The
two neighboring choices of the real chain base and the crossing-point
calculation were rederived in the audit.

**Sources/dependencies:** B02, E03; EstablishedBounds Corollary D′.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** full Lean formalization of the real-floor optimization.

#### B09. Theorem E — ordered splice-closed path-system equivalence

**Status:** Proven with sufficient confidence. The DAG-to-system direction
and the reverse DAG construction, including the “no extra terminal paths”
reverse-splicing induction, are complete.

**Sources/dependencies:** F02 and
[`proofs/Msverify/EstablishedBounds/Proof.md`](proofs/Msverify/EstablishedBounds/Proof.md)
Theorem E.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** formal definitions of ordered path systems and both
constructions in Lean.

#### B09a. Abstract Conjecture AC

**Status:** Open. AC is the discrepancy statement for every finite ordered
splice-closed path system. B09 proves AC equivalent to Conjecture 1; it does
not prove either side.

**Sources/dependencies:** EstablishedBounds §Theorem E.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** a proof/counterexample, equivalently one for Conjecture 1, and
Lean.

#### ✅ B10. Corrected Theorem F′ — \(k=3\) per-arc dichotomy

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

#### ✅ B10x. Original Theorem F as printed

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

#### ✅ B11. Theorem F′ conditional constrained-rounding corollary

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
\(k=3\) progress; B11 does not assume it as an axiom.

#### B12. Proposition E — antichain bound for heavily loaded arcs

**Status:** Proven with sufficient confidence.

**Sources/dependencies:** F02 and EstablishedBounds Proposition E.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean path-decomposition/counting proof.

#### B13. Proposition F — overlap/comparability bound

**Status:** Proven with sufficient confidence. If
\(x_a+x_b>\sum_i d_i\), some decomposition path contains both arcs.

**Sources/dependencies:** F02 and EstablishedBounds Proposition F.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean.

#### B14. Goemans' cost conjecture

**Status:** False. The eight routings of the explicit appendix instance are
enumerated, and every upper-feasible routing has cost at least
\(60>58=c(x)\).

**Sources/dependencies:** [`docs/PROBLEM.md`](docs/PROBLEM.md) Appendix and
[`archive/reports/REPORT.md`](archive/reports/REPORT.md).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean encoding of the finite graph, all eight routings, load
checks, and cost separation.

#### B15. Morell--Skutella Conjecture 2 and its convex-hull formulation

**Status:** False. Conjecture 2 implies Goemans' cost conjecture, so B14
refutes it. The repository also states the usual convex-separation
equivalence with membership of \(x\) in the convex hull of two-sided-good
unsplittable flows.

**Sources/dependencies:** `docs/PROBLEM.md` §6 and Appendix.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean verification of the finite implication/counterexample;
formalize the convex-separation equivalence if that formulation will be
used independently.

#### B16. Conjecture 1 on the appendix cost instance

**Status:** Proven with sufficient confidence as a finite-instance fact.
The explicit routing has every deviation at most \(10<15=d_{\max}\), and
four of the eight routings satisfy the bounds.

**Sources/dependencies:** `docs/PROBLEM.md` Appendix A.3.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean encoding of the finite instance and routing calculation.

#### B17. Necessary location of any Conjecture 1 counterexample

**Status:** Proven with sufficient confidence as a composite corollary. Any
counterexample must have \(k\ge3\), fail the chain-tail condition, be
nonplanar and non-series-parallel, and for \(k=3\) evade a routing whose
excess over \(d_{\max}\) is at most \(d_{\min}/3\).

**Sources/dependencies:** B03--B04, B08, E07--E08, and
[`archive/reports/REPORT.md`](archive/reports/REPORT.md) §4.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean composition of the internal and imported theorems.

### Stage 3 — audited \(k=3\) carrier, safety, and selection layer

#### K01. L1 — lower-system feasibility for \(m\ge2\)

**Status:** Proven with sufficient confidence. The repaired proof includes
all successor-closed sets with \(s\in S\) via F06.

**Sources/dependencies:** E02, F02, F04--F06, F08; Core Theorem L1 and audit
gap G1 repair.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Hoffman/flow infrastructure and the full theorem in Lean.

#### K02. L1′ — absorbed lower-system feasibility for \(m=1\)

**Status:** Proven with sufficient confidence, including extraction of a
\(t_3\)-unit and the exact equivalence with the joint lower-window system.

**Sources/dependencies:** same foundation as K01; Core Theorem L1′.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** full Lean.

#### K03. Master single-cap inequality (M/\(\dagger\))

**Status:** Proven with sufficient confidence after correcting strictness:
the strict form requires positive entering lower-bound mass; otherwise the
weak form is what follows.

**Sources/dependencies:** E02, K01, F04--F08; Core Lemma M and audit gap G4.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** exact Lean theorem connecting the Hoffman witness to the
algebraic bound.

#### K04. Thin-cap theorem TC for \(m\ge2\)

**Status:** Proven with sufficient confidence in its canonical \(m\ge2\)
scope.

**Sources/dependencies:** K03 and F08; Core Theorem TC.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** full Lean.

#### K04a. Thin-cap unit bound for \(m=1,\ s\in S\) witnesses

**Status:** Obsolete (locally proved). The single-cap Hoffman argument does
prove the unit bound for the \(s\in S\) witness class. The global
\(s\notin S\) extension is false (K05), and the stronger feasible system
K37 supersedes this local fact.

**Sources/dependencies:** audited inventory C4 and the single-cap analysis.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** no Lean; low priority because K37 is the live theorem.

#### K05. The old \(m=1\) unit-cap extension (gap G3)

**Status:** False. Exact `t1dzig` certificates realize cap infeasibility in
the \(\rho_2>c/2,\ s\notin S,\ t_2\in S\) killing regime. This refutes the
cap bound, not Conjecture 1.

**Sources/dependencies:** Core §12, `t1dzig-cert.jsonl`, and
[`audits/global/GAPS.md`](audits/global/GAPS.md) G3 update.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** a standalone Markdown note reproducing one complete graph,
flow, cut, and exact Hoffman calculation; then Lean verification of that
finite counterexample.

#### K06. Split-cap impossibility (SC)

**Status:** Proven with sufficient confidence for its stated placements.
The accompanying bridge-safety sentence is only conditional on no excursion.

**Sources/dependencies:** K03, F08; Core Theorem SC.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** full Lean; keep the conditional safety clause separate.

#### K06a. Arithmetic split lemma

**Status:** Proven with sufficient confidence. Conditional on
\(n_a\le q\) for \(a\in O'\), any \(a\in O'\cap R\) has
\(h_a=c(n_a-1)<e_1\), so the full-value rule cannot force \(Q\) through that
shared arc. The lemma does not prove that the construction actually achieves
the cap on every arc of \(O'\).

**Sources/dependencies:** audited inventory C6 and the historical split
construction.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean; retain the cap hypothesis explicitly.

#### K07. Single-exit bridge mass (B)

**Status:** Proven with sufficient confidence. A unique exit carries the
total demand of terminals outside the set; any safety corollary must retain
its no-excursion hypothesis.

**Sources/dependencies:** F04--F05; Core Lemma B.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean.

#### K07a. Conditional terminal-membership safety at a forced bridge

**Status:** Proven with sufficient confidence as a conditional lemma. If the
selected routing has no excursion at the unique exit, K07's mass lower bound
makes every pattern using only outside-terminal commodities upper-safe. The
no-excursion premise is not proved by this lemma and must never be dropped.

**Sources/dependencies:** audited inventory C5(b).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean; every use must discharge the explicit no-excursion
hypothesis.

#### K08. Exact damage characterization (DA)

**Status:** Proven with sufficient confidence. For each sharing pattern, the
upper-side threshold is exactly the stated load lower bound.

**Sources/dependencies:** Core Lemma DA.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** exact finite-pattern Lean proof.

#### K11. Consistency identities (CI)

**Status:** Proven with sufficient confidence. Upper-window satisfaction
automatically supplies the \(Q\cap R\) and \(Q\cap\pi\) raw thresholds.

**Sources/dependencies:** F08; Core Lemma CI.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean.

#### K12. Two-path selection (TP)

**Status:** Proven with sufficient confidence. The auxiliary integral
max-flow proof includes all four terminal-placement cases and guarantees
that \(Q,R\) do not share capacity-one arcs.

**Sources/dependencies:** E01, F02, F04; Core Theorem TP.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** auxiliary-network construction and labelled decomposition in
Lean.

#### K13. Units-of-\(n\) theorem (UN)

**Status:** Proven with sufficient confidence. UN(1) tight-entry equality,
UN(2) class-A feasibility, and UN(3) extension/decomposition and forced-unit
conclusions are all proved on paper.

**Sources/dependencies:** F02, F04, F07; Core Theorem UN.
`units_of_n_tight` formalizes only UN(1), with the cut right-hand side
abstracted.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** UN(2), UN(3), DAG path decomposition, and the exact composite
theorem in Lean.

#### K09. Lower-side theorem (LS), repaired form

**Status:** Proven with sufficient confidence. The old proof omitted
\(n_a\le q+\mathbf1_R(a)\); UN proves that property for every dominated
path pair, so the repaired theorem uses no unsupported hypothesis.

**Sources/dependencies:** F08 and K13 below; Core Theorem LS and audit G2.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** full Lean, including UN(3).

#### K09a. Old lower-side theorem without the UN bound

**Status:** Obsolete (unproved as stated). The old hypotheses did not imply
\(n_a\le q+\mathbf1_R(a)\); for \(q=1\), \(a\in Q\setminus R\),
\(n_a=2\), the required scalar inequality is false. K09 is the repaired
theorem and must be cited instead.

**Sources/dependencies:** audit gap G2 and the superseded historical proof.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** none; retain only as a warning against using the old statement.

#### K10. Raw sufficiency theorem (SUF)

**Status:** Proven with sufficient confidence. DA's upper thresholds plus
LS's lower conclusion imply final-goodness.

**Sources/dependencies:** K08--K09; Core Theorem SUF.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean.

#### K14. Fractional witness theorem (W)

**Status:** Proven with sufficient confidence. The stated fractional point
satisfies every LP row, including the triple-row minimization.

**Sources/dependencies:** F02 and F08; Core Theorem W.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** exact LP-row encoding and proof in Lean.

#### K15. One-way native no-gap reduction (RED)

**Status:** Proven with sufficient confidence:
\[
 \text{native T3 no-gap}\Longrightarrow\text{T3 IP feasible}
 \Longrightarrow\text{\(k=3\) Conjecture 1}.
\]
No converse is asserted.

**Sources/dependencies:** K08--K10, K13--K14; Core Theorem RED.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** full Lean chain.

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

#### K16. Claimed equivalence “\(k=3\iff\) native no-gap”

**Status:** Obsolete. Only the direction K15 is proved. The converse would
have to turn an arbitrary final-good routing into a T3/window-feasible
integer point, and no such construction exists.

**Sources/dependencies:** audit gap G6 and the superseded historical
handoffs.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** the connective has already been corrected; the converse remains
the separate open claim K17.

#### K17. Converse \(k=3\Rightarrow\) T3-IP feasibility

**Status:** Open.

**Sources/dependencies:** exact missing implication in
[`audits/global/GAPS.md`](audits/global/GAPS.md) G6.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** either a construction from every final-good routing or a
counterexample separating the formulations.

#### K18. Subtraction theorem (SUB)

**Status:** Proven with sufficient confidence. The corrected simplified
statement excludes each dangerous co-location at an arc with the specified
lower-bound slot count.

**Sources/dependencies:** F08; Core Theorem SUB. Lean proves the scalar core
and four scalar consequences, but the correspondence policy treats this as
the scalar body rather than the complete arc-level theorem.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** exact arc-quantified Lean wrapper and connection to graph-level
definitions.

#### K19. Tight-entry safety (SUB-T)

**Status:** Proven with sufficient confidence. UN(1) turns tight-set entries
into exact lower-bound slots, to which SUB applies.

**Sources/dependencies:** K13 and K18; Core Corollary SUB-T.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** full Lean.

#### K20. FINAL-CAP (FC), both regimes

**Status:** Proven with sufficient confidence on paper. The \(m=1\) proof
was rechecked; the \(m\ge2\) proof has explicit source/terminal placement
tables and survived two independent adversarial reviews, including an
independent exact falsifier. The computations are evidence; the case-table
proof is the reason for this status.

**Sources/dependencies:** E02, K01--K02, F02, F04--F09; Core Theorem FC and
`REVIEW-PACKET-FC.md`. Lean verifies only the key scalar ceiling inequality
and the two final arithmetic contradictions.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** the graph-level Hoffman cut assembly and all placement cases in
Lean.

#### K21. Thin co-location control (FC-C)

**Status:** Proven with sufficient confidence. A thin-capped carrier can be
decomposed so \(Q,R\) do not share a thin arc; in the absorbed \(m=1\)
system the \(t_3\)-unit also cannot share a thin arc in the asserted scope.

**Sources/dependencies:** K20 and K12; Core Corollary FC-C.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** full Lean labelled-path proof.

#### K22. Acyclicity shield (ASH), all terminals outside

**Status:** Proven with sufficient confidence in exactly the
all-terminals-outside form. A path using an entering arc would have to use
the unique exit twice.

**Sources/dependencies:** F02, F04--F05; Core Lemma ASH.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean.

#### K23. Terminal-inside/generalized acyclicity shield

**Status:** False. The DAG \(s\to u\to t_2\) with
\(S=\{s,t_2\}\) has an exit followed by a re-entry without a directed cycle.

**Sources/dependencies:** Core warning after ASH and audit gap G10.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean encoding of the three-vertex counterexample.

#### K24. Distinct thin-exit counting (DC)

**Status:** Proven with sufficient confidence for the explicitly stated
terminal placements: all three terminals outside force at least four thin
exits; exactly two outside force at least three.

**Sources/dependencies:** F04 and mass conservation; Core Lemma DC.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean.

#### K25. Chain lemma core (CH)

**Status:** Proven with sufficient confidence. In a sum of three unit paths,
arcs of load two are pairwise comparable and form a strict total order.

**Sources/dependencies:** path pigeonhole and DAG reachability; Core Lemma CH.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean.

#### K26. Chain-riding application clause

**Status:** Open. Comparability does not by itself produce a
\(t_3\)-terminating path compatible with all carrier and sharing constraints.

**Sources/dependencies:** audit gap G14 and the historical PC2 formulation.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** labelled support-connectivity and terminal-compatibility proof,
or a counterexample.

#### K27. Z-forcing, single crossing with \(s\in S\) (ZS)

**Status:** Proven with sufficient confidence in the canonical restricted
scope.

**Sources/dependencies:** K07, F04, F08; Core Lemma ZS.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean.

#### K28. Z-forcing for \(s\notin S\)

**Status:** Open. The existing mass argument presupposes \(s\in S\) and
does not supply the larger entering-lower-bound requirement.

**Sources/dependencies:** audit gap G5.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** the complete \(s\notin S\) cut proof or a counterexample.

#### K29. Unblockability mass lemma for \(x^3\)-carrying arcs

**Status:** Proven with sufficient confidence as the narrow mass statement:
an \(s\)-inside, \(t_3\)-outside cut crossed only by thin arcs needs at least
two \(x^3\)-positive exits.

**Sources/dependencies:** F04; audited inventory C16. The surrounding
“occupied/blocking” narrative is not promoted.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** a canonical named statement/Lean theorem if it will be reused.

#### K30. Per-cut triple-capacity theorem

**Status:** Open. Several placement-specific eliminations are proved, but the
universal theorem lacks a complete exit-multiset enumeration, including the
\(q\ge3\) two-fat-exit case. Pattern capacity also is not the same as usable
label-compatible exits.

**Sources/dependencies:** audited inventory C13 and gap G7.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** complete placement/multiset proof and the capacity-to-usable-exit
implication.

#### K31. Blocking-cut structure theorem

**Status:** Open. The historical “proof” leaves `bwd`, the chosen paths, and
the reachability cut undefined and never derives the displayed bound.

**Sources/dependencies:** audited inventory C14 and gap G8.

**Checklist:** [ ] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** first fix the exact statement and quantities; then prove or
falsify it.

#### K32. Squeeze 1

**Status:** Obsolete (locally proved). The \(c\ge2\rho_2\) tight-entry
co-location bound is correct but strictly subsumed by SUB.

**Sources/dependencies:** historical `PROOF-K3.md` Appendix C and audited
inventory C23.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** none worth pursuing unless the historical route is revived.

#### K33. Squeezes 2--3

**Status:** Obsolete. They narrowed a corner later eliminated by the corrected
SUB theorem and should not be reused as independent dependencies.

**Sources/dependencies:** historical `PROOF-K3.md`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C

#### K34. Light-mass inequality

**Status:** Obsolete. Its \(m\ge2\) form is algebraically correct; the
unqualified \(m=1\) form can fail because \(x_3+\ell\le c\) need not hold.

**Sources/dependencies:** audit gap G15.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** if ever revived, split the true restricted statement from the
false extension and write a standalone proof.

#### K35. Patch (b), three-path thin-cap formulation

**Status:** Open. K24 supplies only a raw min-cut count; usable labelled
exits and extension to a carrier above \(n_{\mathrm{lo}}\) are precisely the
unproved joint-selection coupling.

**Sources/dependencies:** audited inventory C30 and gap G16.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** the coverage/extension theorem.

#### K36. V1Q2 — simultaneous mid caps for \(m\ge2,q\ge2\)

**Status:** Proven with sufficient confidence. The complete Hoffman
case split was falsify-first tested and then survived external and independent
internal review.

**Sources/dependencies:** F08, K20; Core Theorem V1Q2 and
`REVIEW-PACKET-2.md`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** full Lean.

#### K37. CAP-M1 — absorbed thin/mid caps

**Status:** Proven with sufficient confidence. The proof covers both source
placements and survived external plus independent internal review.

**Sources/dependencies:** F08, K02, K20; Core Theorem CAP-M1.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** full Lean.

#### K38. NEG-V1 — \(q=1,m\ge2\) simultaneous caps

**Status:** False. Exact rational zigzag instances violate the simultaneous
cap system. The obstruction is distributed; this does not refute any
per-arc cap or Conjecture 1.

**Sources/dependencies:** Core Theorem NEG-V1 and
`t1zig-cert.jsonl`.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** reproduce one complete graph/flow/cut certificate in a formal
Markdown note and verify it in Lean.

#### K39. S2X for \(m=1,q\ge2\)

**Status:** False. Exact downstream zigzag certificates violate the
two-capped system. This leaves the sharing face as a selection problem in
that regime.

**Sources/dependencies:** Core §12 and `t1dzig-cert.jsonl`.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** standalone formal counterexample note and Lean verification.

#### K40. PC1 preliminary witness classes

**Status:** Proven with sufficient confidence on paper for the three
non-residual classes: \(s\in W\), \(W\supseteq U_3\), and
\(W\subseteq U_3\). The crossing class is handled separately by Q1's
PC1D theorem.

**Sources/dependencies:** K07, K19, K37, F11; Core §12.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** a theorem name/consolidated formal note and Lean.

#### K41. Forced-full corollary as historically argued

**Status:** False. “Exit and re-entry create a directed cycle” is refuted by
the three-vertex example in K23.

**Sources/dependencies:** audited inventory C25 and gap G10.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean counterexample. The desired conclusion is the separate
open claim K44.

#### K42. \(\pi\)-escape count as historically argued

**Status:** False. The claimed lower bound counts all three terminal demands
crossing a cut, but in the operative placement \(t_1,t_2\) lie inside and
only the \(t_3\) demand must cross.

**Sources/dependencies:** audited inventory C27 and gap G9.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean countermodel to the claimed implication. The desired
escape conclusion is the separate open claim K43.

#### K43. F2 face — \(\pi\)-thin avoidance for \(m\ge2\)

**Status:** Open.

**Sources/dependencies:** K20--K21, K24, and
[`research/K3/JointSelection.md`](research/K3/JointSelection.md).

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** a placement-correct global escape/covering theorem.

#### K44. F4 face — safety at forced-full arcs

**Status:** Open. K41 refutes the old proof, not necessarily the conclusion.

**Sources/dependencies:** K12--K13, K19, and JointSelection G.3.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** new structure preventing an unsafe forced \(Q\cap R\) arc, or
an exact counterexample.

#### K45. F5 face — discretionary triple avoidance

**Status:** Open. No complete written theorem proves that optional
co-location can be avoided jointly with all other labels.

**Sources/dependencies:** JointSelection and audit gap G11.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** the full labelled selection statement and proof.

#### K46. F3 face — excursion/backward-mass bound

**Status:** Open. The historical bound was asserted without defined
quantities or derivation.

**Sources/dependencies:** audit gap G12; related conceptually to F10 but not
implied by it.

**Checklist:** [ ] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** an exact theorem statement before proof work begins.

### Stage 4 — historical proof programs and refuted routes

These entries preserve the mathematical information in the archive without
allowing a superseded status label to leak back into the live proof.

#### H01. Quadratic-potential move formula (Fact 0)

**Status:** Proven with sufficient confidence. The displayed change in
\(\Phi(y)=\sum_a(y_a-x_a)^2\) under a one-commodity path move is a direct
expansion, and the minimum-weight-path equilibrium characterization follows.

**Sources/dependencies:**
[`archive/failed-proof-attempts/NOTES-H1.md`](archive/failed-proof-attempts/NOTES-H1.md).

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean algebra and finite-path formulation.

#### H02. Equilibrium inequality (Fact 1)

**Status:** Proven with sufficient confidence. Averaging the local
equilibrium inequalities against the fractional path decompositions gives
the stated total squared-deviation bound.

**Sources/dependencies:** F02 and `NOTES-H1.md`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean.

#### H03. Strict-local-minimum reduction (Fact 2)

**Status:** Requires fresh review. The archive says “rigorous modulo routine
details,” but the mandatory policy bans that connective. The perturbation
inside the feasible flow space, treatment of load-equivalent routings, and
constant-subsequence limit are not fully written.

**Sources/dependencies:** `NOTES-H1.md`.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** a complete perturbation/compactness proof, adversarial review,
and Lean.

#### H04. “Every strict quadratic local minimum is final-good”

**Status:** Requires fresh review, with strong numerical evidence against
it. The reported violating strict local minima have positive floating-point
margins, but the note explicitly says they were not rationalized. Under the
project's exact-arithmetic policy this is not yet an exact refutation.

**Sources/dependencies:** `NOTES-H1.md` F4 and `h1lp3.py`.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** rationalize and independently verify one finite instance, then
write and Lean-check the counterexample. Until then use “numerically
refuted,” not “false.”

#### H05. Natural minimax single-commodity descent always succeeds

**Status:** Obsolete (the underlying universal statement remains open).
Twenty-four numerical stuck runs refute only the tested algorithm/plateau
rule empirically; the archive correctly says this does not rule out every
tie-break or potential.

**Sources/dependencies:** `NOTES-H1.md` F6.

**Checklist:** [ ] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** exact algorithm/tie-breaking statement and a rational
counterexample if a formal refutation is desired.

#### H06. L-C4 — every C4-good routing is final-good

**Status:** False by exact certificates.

**Sources/dependencies:**
[`archive/failed-proof-attempts/NOTES-K3.md`](archive/failed-proof-attempts/NOTES-K3.md)
and `c4direct.py`; 1,677 exact counterexamples are recorded.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** one self-contained Markdown counterexample and Lean.

#### H07. \(A1<1\) — every valid mixture contains an undamaged member

**Status:** False by exact `c4d-s1-33` certificates.

**Sources/dependencies:** `NOTES-K3.md`; five exact hard flows are recorded.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** standalone exact witness note and Lean.

#### H08. L-A0-0 / L-HULL

**Status:** Obsolete (unproved). The assertion that \(x'\) lies in the
convex hull of doubly-good rounded routings had a perfect finite record, but
no all-instance proof. It was a sufficient route, not an established lemma.

**Sources/dependencies:** `NOTES-K3.md`.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** all-length/all-instance proof or exact refutation.

#### H09. H-\(k3\) / “the peel-and-round tree has a final-good leaf”

**Status:** Obsolete (unproved). Extensive exact finite tests are evidence
only.

**Sources/dependencies:** `NOTES-K3.md` and the pre-audit handoff.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** proof or exact counterexample.

#### H10. Pinch bound P1

**Status:** Proven with sufficient confidence in its narrow historical
scope. The barycenter load bounds the mixture weight of members sharing an
arc.

**Sources/dependencies:** `NOTES-K3.md` P1.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean; no downstream need in the live architecture.

#### H11. Pinch bound P2

**Status:** Proven with sufficient confidence in its narrow scope. The
expected rounded load bounds the weight of members damaged at a fixed arc.

**Sources/dependencies:** `NOTES-K3.md` P2.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean; the non-summability obstruction prevents it proving the
global claim.

#### H12. Mixture-marginal identity Q

**Status:** Proven with sufficient confidence. Only the aggregate
\(\sum_i e_iq_i=\sum_i e_ip_i\) is guaranteed; commoditywise equality can
fail.

**Sources/dependencies:** `NOTES-K3.md` Q.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean; do not silently strengthen it to commoditywise equality.

#### H13. T2 hard steering

**Status:** False. Conservation can prevent simultaneously imposing every
desired stage-A rounding direction.

**Sources/dependencies:** `NOTES-K3.md` T-series and the exact refuted
ledger.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** standalone exact counterexample note and Lean.

#### H14. T3 structure-blind margin box

**Status:** False by the preserved exact refutation ledger. The missing
sharing-pattern slack is essential near \(d_1\approx d_2\).

**Sources/dependencies:** `NOTES-K3.md` T-series.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** standalone formal counterexample and Lean.

#### H15. Stage-A per-arc safety switch

**Status:** Proven with sufficient confidence. Rounding down at an arc makes
it upper-safe in every descendant leaf, and rounding up symmetrically makes
it lower-safe, within the historical floor-chain tree.

**Sources/dependencies:** `NOTES-K3.md` after T2/T3.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean; no live dependency.

#### H16. S* — one global two-sided window

**Status:** False by exact TU/Hoffman certificates. Window-only conditions
discard necessary sharing information.

**Sources/dependencies:** `NOTES-K3.md`, `sstar.py`, and the preserved
S*-infeasible corpora.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** one standalone exact counterexample note and Lean.

#### H17. S** — window violations repaired by sharing patterns

**Status:** Obsolete (unproved sufficient route). The statement survived
finite testing but was replaced by the cleaner joint-selection theorem.
Any historical “equivalence” wording must not be imported without checking
both directions.

**Sources/dependencies:** `NOTES-K3.md`.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** no work unless the route is revived; use JS as the live exact
statement.

#### H18. \((\alpha'-a)\) thin-repair counting lemma

**Status:** False by exact extreme-regime certificates with zero thin exits
and positive deficit.

**Sources/dependencies:** `NOTES-K3.md`, `astress-s511.jsonl`, and long
stress records.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** standalone exact counterexample and Lean.

#### H19. Conditional repair induction P2

**Status:** Obsolete (conditionally proved). If every violated cut has at
least its deficit many unraised thin exits, the one-at-a-time repair
terminates. The premise H18 is false universally, so this implication is not
a route to \(k=3\).

**Sources/dependencies:** `NOTES-K3.md`.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean only, with low priority.

#### H20. Historical P3 safety algebra for repaired arcs

**Status:** Requires fresh review. The archive labels it “DONE (to be
written up),” which is not a formal proof note; later architectures replace
it with DA/LS/SUB.

**Sources/dependencies:** `NOTES-K3.md`.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** complete statement and proof if revived.

#### H21. SL-2R and SL-2R″

**Status:** False by exact small and long extreme-regime certificates.
Repairs sometimes must use fat arcs, so the unit-capacity route is an
artifact of the earlier corpus.

**Sources/dependencies:** `NOTES-K3.md` and `astress` records.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** standalone exact refutation note and Lean.

#### H22. Plain SL-2

**Status:** Obsolete (open). It survived all recorded tests but has no
all-instance proof and was superseded by later carrier/selection statements.

**Sources/dependencies:** `NOTES-K3.md`.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** proof or exact refutation if ever revived.

#### H23. Historical \(\gamma\) repair/peel coordination

**Status:** Obsolete (open). This is an earlier face of the live
joint-selection problem.

**Sources/dependencies:** `NOTES-K3.md`.

**Checklist:** [ ] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** use JS's exact statement instead of reviving the informal
\(\gamma\) formulation.

#### H24. EDF candidate existence P1

**Status:** Obsolete (open). Its proposed dependency, the per-cut
triple-capacity theorem, is itself incomplete, and the entire budget game
was later dissolved by UN.

**Sources/dependencies:**
[`archive/failed-proof-attempts/PROOF-K3.md`](archive/failed-proof-attempts/PROOF-K3.md)
Appendix C.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C

#### H25. EDF “no over-service” P2

**Status:** Obsolete. It is definitional/conditional on the EDF rule and has
no role after UN.

**Sources/dependencies:** historical `PROOF-K3.md`.

**Checklist:** [x] S · [x] D · [ ] A · [ ] M · [ ] L · [ ] C

#### H26. EDF telescoping contradiction P3

**Status:** Obsolete (open). The strict telescoping inequality was never
assembled, and UN made the budget-completion problem vacuous.

**Sources/dependencies:** historical `PROOF-K3.md`.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C

#### H27. \((\alpha'-a)\), SL-2R, and SL-2R″ proof ladder as an assembly

**Status:** False. The ladder depends on H18 and H21, both exactly refuted.
This entry records the downstream proof failure separately from each local
claim.

**Sources/dependencies:** `NOTES-K3.md` final correction.

**Checklist:** [x] S · [x] D · [x] A · [x] M · [ ] L · [ ] C
**Missing:** Lean is unnecessary unless preserving a formal refutation.

#### H28. TDI/pure-matrix proof of native no-gap

**Status:** False as a proof route. Exact above-native gap witnesses show
that the matrix form alone is not totally dual integral. They do not refute
the native-threshold T3 conjecture.

**Sources/dependencies:** `t3gap-s972.jsonl` and the audited refuted ledger.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** formalize the precise matrix/TDI claim and one exact witness if
the negative result is to be published.

#### H29. Historical Lemma T3 / T3-final selection statement

**Status:** Obsolete (open). The lemma asked for a carrier and labelled
paths meeting the lower-window and sharing rows. UN removed its old
completion subproblem, and the live exact replacement is Q2-12 (Conjecture
JS). The historical assembly never proved the remaining labelled selection.

**Sources/dependencies:** `archive/failed-proof-attempts/PROOF-K3.md`
§The T3 assembly and Appendix C.

**Checklist:** [x] S · [x] D · [x] A · [ ] M · [ ] L · [ ] C
**Missing:** use JS rather than the superseded formulation.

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
**Missing:** simultaneously solve K43--K46 (or find another proof), or
produce an exact JS counterexample and assess whether it also affects the
original conjecture.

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

This is the order in which unchecked gates should be attacked; it follows
dependencies and does not optimize for an optimistic resolution.

1. **Correct the record before proving anything new.**
   B10/B11 are now complete with the false original claims separately
   certified as B10x and universal feasibility isolated as B11a. The
   Q2 deficit cluster is now exact: Q2-04 has its missing finite-cap
   hypothesis, Q2-04x/Q2-05/Q2-07 are formally refuted, Q2-06 is
   formally certified, and Q2-08 is precisely open. The remaining
   record repair is to rationalize H04 before calling the
   strict-local-minimum hypothesis false.
2. **Finish the foundational Lean layer.**
   Formalize F02, F03, F05, F06, then E01/E02 interfaces. These unlock the
   graph-level versions of K01--K03, K12--K13, and K20.
3. **Certify the established results.**
   Formalize B01--B09, with MS4 explicitly isolated as an imported
   published hypothesis if its proof is out of scope.
4. **Certify the closed \(k=3\) support layer.**
   Formalize F08--F11, K01--K21, K24--K29, and K36--K40. Do not formalize
   open claims as axioms or `True` markers.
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
files (counting the tracked `AGENTS.md` symlink separately). `REVIEW.md`
added one Markdown file; the B10/B11 completion pass added three Markdown
files and one Lean file; the Q2 deficit pass added three Markdown files
and one Lean file. The current census is therefore 74 Markdown files
and 10 Lean files. Every one is accounted for below. Duplicate statements
were assigned one result ID above; historical labels were checked against
their superseding audit rather than copied. Python and certificate artifacts
were inspected where a result above relies on them; they are
evidence/counterexample payloads, not independent all-instance theorem
sources.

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
proofs/Msverify/EstablishedBounds/Proof.md
proofs/Msverify/EstablishedBounds/README.md
proofs/Msverify/EstablishedBounds/TheoremF.lean
proofs/Msverify/EstablishedBounds/TheoremF.md
proofs/Msverify/K2/Formalization.md
proofs/Msverify/K2/K2.lean
proofs/Msverify/K2/Proof.md
proofs/Msverify/K2/README.md
proofs/Msverify/K3/Core/Formalization.md
proofs/Msverify/K3/Core/Proof.md
proofs/Msverify/K3/Core/README.md
proofs/Msverify/K3/Core/SafetyAlgebra.lean
proofs/Msverify/K3/Core/UnitsOfN.lean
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
proofs/Msverify/Shared/DirectedCuts.lean
proofs/Msverify/Shared/FiniteSumEquality.lean
proofs/Msverify/Shared/README.md
```

Disposition:

- EstablishedBounds is B01--B13, B10x, B11a, plus external input E03; the
  problem appendix supplies B14--B16. Its exact Python adversarial gate is
  `proofs/Msverify/EstablishedBounds/verification/theorem_f_exact.py`.
- K2 duplicates F02--F03 and B01--B03 at greater expository depth; its exact
  Lean limitations are recorded in those entries.
- K3 Core is F01--F14, K01--K46, the historical Q1 template entries,
  Q2-01--Q2-08, and the status corrections called out in the executive
  verdict. The adjacent K3/Q2 proof package is the authoritative
  Q2-04--Q2-08 deficit audit.
- Q1 is Q1-01--Q1-24.
- Shared Lean is F01, F04, and F07.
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

Disposition: JointSelection is K43--K46 and Q2-10--Q2-15. The Q2 package is
Q2-01--Q2-09. `OpenObligations.lean` contains no formalized conjecture:
its sole declaration is a `True` registry marker, so no `L` gate above is
satisfied by it. Its comments also retain the superseded “G3 open” label;
K05 records the later exact cap-bound refutation.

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

Exact conclusions:

- Corrected B10 and conditional B11 are exact full matches over every
  linear ordered field. The same file Lean-checks B10x's rational
  counterexamples and fixed-peel boundary leaf.
- Fully matched theorem: F04 crossing identity and its
  successor-closed corollary.
- Exact reusable engine but missing Markdown gate: F07.
- Exact \(k=2\) fragments: B01's \(k=2\) chain facts, B02's per-arc body,
  and B03's per-arc reduction with MS4 as a hypothesis. None is the full
  graph theorem.
- Scalar/partial \(k=3\) fragments: F08, F09(a), K13(1), K18, and the
  scalar pieces of K20.
- No Lean proof of B03--B09 or B12--B17 as graph-level results,
  B11a, K01--K46 as complete graph/path theorems, Q1, Q2, JS, \(k=3\),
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
