# Q1 / Lemma OM — certification note

Date: 2026-07-25

Status: **proved, internally adversarially audited, exactly graph-level
Lean-verified, and repository-certified; external specialist review
pending**.

This note states the exact graph-level theorem certified by the Q1
package and records how the paper proof and Lean proof correspond. The
finite Python gates are retained as computational evidence only; no
finite-length assertion is used below.

## 1. Exact setting

Let \(G=(V,A)\) be a finite directed acyclic graph with a common source
\(s\), three terminals \(t_1,t_2,t_3\), positive ordered demands
\(d_1\ge d_2\ge d_3\), and a three-commodity fractional flow \(x\).
For each commodity, a finite path decomposition of the corresponding
flow is an explicit hypothesis.

In the open \(m=q=1\) regime, write
\[
 d_1=c+\rho_1,\qquad d_2=c+\rho_2,\qquad d_3=c,
\]
where
\[
 0<\rho_2\le \rho_1<c.
\]
Set
\[
 \alpha=\rho_1/c,\qquad \beta=\rho_2/c,\qquad
 C=3+\alpha+\beta.
\]

The lower bound on an arc is the project’s absorbed hard lower count
\(\ell_a\), formalized as `undiscountedLower`. The vertex imbalance is
the absorbed supply.

## 2. Exact theorem

### Theorem S2X-q1

There is an integral absorbed carrier \(n:A\to\mathbb Z\) satisfying
\[
 \ell_a\le n_a
\]
on every arc, together with the optional upper profile

- \(n_a\le1\) on every thin arc;
- \(n_a\le2\) on every non-thin arc with
  \(x_a<2c+\rho_2\);
- no finite upper bound on the remaining arcs.

This is `s2x_q1` in
[`S2XCorrespondence.lean`](S2XCorrespondence.lean).

### Theorem PC1(d)

Fix a mid arc \(a^\ast\) whose head cannot reach \(t_3\). There is an
integral absorbed carrier \(n:A\to\mathbb Z\) satisfying
\[
 \ell_a\le n_a
\]
on every arc and the following optional upper profile:

- \(n_{a^\ast}\le1\);
- every other thin arc has cap \(1\);
- every other mid arc has cap \(q+1=2\);
- every other arc has no finite upper bound.

This is `pc1_q1` in
[`PC1Correspondence.lean`](PC1Correspondence.lean).

The head condition implies \(x^3_{a^\ast}=0\) by the explicit path
decomposition; it is not postulated as an independent graph fact.

### Lemma OM

S2X-q1 holds, and PC1(d) holds for every eligible designated arc
\(a^\ast\). This exact conjunction is `lemmaOM` in
[`LemmaOM.lean`](LemmaOM.lean).

Lemma OM does **not** assert Q2, joint selection, the \(m=q=1\) joint
selection theorem, Conjecture 1 for \(k=3\), or the general conjecture.

## 3. S2X proof

The proof is a graph-to-word-to-carrier argument.

1. Choose the common injective topological arc order supplied by the
   three path decompositions. Prefix crossing inequalities hold for
   every cut and every position in this order.
2. Assume a strict extended Hoffman obstruction. Retain every outgoing
   finite-cap arc and every positive-lower incoming arc. A zero-target
   incoming arc is deleted. This deletion is safe because its raw
   target is zero and its signed normalized mass is nonnegative; the
   retention lemmas prove every required frame inequality after the
   deletion.
3. Compress the retained word into maximal nonempty positive-entry
   runs and their preceding exit gaps. `compress_expand` proves that
   this transformation loses no retained symbol.
4. Convert each entry to one of the five exact grouped rows. The local
   certificate proves
   \[
   \text{run score}<\text{normalized run mass}.
   \]
   Prefix crossing and conservation then give the prefix, internal,
   global, and terminal-suffix frame bounds for arbitrary sublists.
5. The enhanced run score and four-level potential prove the
   all-length ordered-model contradiction. The induction is over an
   arbitrary finite list; there is no maximum word length.
6. The raw integer sum of the compressed word is proved equal to the
   original strict cut deficit. Hence a graph obstruction would create
   the impossible ordered model.
7. Therefore every extended Hoffman cut inequality holds. The
   project-proved integral Gale–Hoffman theorem supplies the integral
   carrier.

The all-length recurrence is in
[`S2XCombinatorics.lean`](S2XCombinatorics.lean) and
[`OrderedModel.lean`](OrderedModel.lean); the exact graph
correspondence and final carrier theorem are in
[`S2XCorrespondence.lean`](S2XCorrespondence.lean).

## 4. PC1(d) proof

PC1(d) requires a separate state because one outgoing arc is
distinguished.

1. A failed PC1 cut must contain \(a^\ast\) as an outgoing arc. If it
   did not, its upper sum would agree pointwise with the already proved
   CAP-M1 upper sum, contradicting the CAP-M1 cut theorem. This
   comparison is formalized in `pc1_q1_cut`; designated exit status is
   not assumed during extraction.
2. Since the head of \(a^\ast\) cannot reach \(t_3\), its third
   commodity flow is zero. The ordered alphabet retains the literal
   exit arc, so the distinguished symbol is traceable to the graph.
3. Zero-target incoming entries are again deleted using their
   nonnegative signed mass. Every outgoing arc is retained.
4. Maximal-run compression records ordinary gap cost, open-thread gap
   cost, total normalized net mass, third-commodity net mass, and the
   exact raw cap contribution.
5. The unique designated symbol is derived from the nodup ordered cut.
   The Lean model proves that no earlier block and current block, and
   no block and trailing gap, can both contain \(a^\ast\).
6. Ordinary frames are bounded by total normalized mass. Once the
   group-3 terminal thread opens, its score is bounded by
   \[
   \text{total mass}+\beta\,\text{third mass}.
   \]
   The suffix conservation bounds are applied to the complete ordinary
   suffix and, separately, to the group-3 suffix beginning exactly at
   the opening block.
7. The two-state invariant proves the arbitrary-length terminal
   contradiction for all eight terminal placements. Its transition
   theorem covers every gap raw value and both values of the
   designated-star state.
8. The compressed raw expression is exactly the graph cut deficit.
   Thus no strict PC1 obstruction exists, and integral Gale–Hoffman
   supplies the carrier.

The recurrence and terminal contradiction are in
[`PC1DCombinatorics.lean`](PC1DCombinatorics.lean),
[`PC1OrderedModel.lean`](PC1OrderedModel.lean), and
[`PC1FrameSemantics.lean`](PC1FrameSemantics.lean). Literal graph
provenance, compression semantics, and the final cut theorem are in
[`PC1Graph.lean`](PC1Graph.lean),
[`PC1BlockSemantics.lean`](PC1BlockSemantics.lean), and
[`PC1Correspondence.lean`](PC1Correspondence.lean).

## 5. Adversarial closure checks

The certification audit explicitly checked the following failure modes.

| Risk | Certified resolution |
|---|---|
| Finite search substituted for induction | Both ordered models recurse over arbitrary finite lists; no length parameter appears in either public theorem. |
| Missing source placement | S2X proves both source placements. A PC1 obstruction is proved to exclude the source before the recurrence is instantiated. |
| Missing terminal placement | S2X and PC1 terminal contradictions case-split all \(2^3=8\) terminal placements. |
| Designated exit silently assumed | `pc1_q1_cut` derives its membership by comparison with CAP-M1 before constructing `PC1CutWitness`. |
| Designated exit appears twice | Literal exit arcs are a nodup sublist of the ordered cut; the star-history equations derive uniqueness. |
| Wrong group-3 thread start | The total suffix starts at the ordinary frame; the third-mass suffix starts at `openFirst`. `pc1_blocks_open_third_bound` records this direction explicitly. |
| Zero-target deletion changes the deficit | Exact raw correspondence proves zero raw contribution, while nonnegative signed mass proves every retained-frame inequality. |
| Compression loses an arc or entry | `compress_expand` and the exact exit-arc concatenation theorem reconstruct the retained word and outgoing cut. |
| Optional infinite caps mishandled | The final theorem uses `ExtendedHoffmanCutCondition`; a cut with an infinite outgoing upper bound is discharged by the infinite branch. |
| Lower/upper incompatibility | `s2xUpper_boundsValid` and `pc1Upper_boundsValid` prove compatibility arc by arc. |
| Hidden nonstandard axiom | `#print axioms` for `lemmaOM`, `s2x_q1`, and `pc1_q1` reports only `propext`, `Classical.choice`, and `Quot.sound`. |

No mathematical gap was found in this audit. External specialist review
remains pending and is a status gate, not an omitted proof step.

## 6. Computational evidence

The exact UV gates in [`verification/README.md`](verification/README.md)
remain useful regression and falsification checks. Their case counts and
zero-failure results are evidence only. They neither justify an
all-length transition nor appear as premises in any Lean theorem.
The length-five runs reconstruct and check exact Farkas columns; the
larger length-six `formula` runs check placement-complete coverage only.
No column-certification claim is inferred from the latter mode.

## 7. Formal boundary

The Q1 Lean files compile with zero `sorry`, `admit`, and project-defined
axioms. The project aggregate imports [`LemmaOM.lean`](LemmaOM.lean).
The exact ID-to-declaration map is in
[`Formalization.md`](Formalization.md).
