# Q2 — PC2 multi-relief covering

**Status:** open.

Q2 asks for the multi-relief covering induction needed by the
`m=1,q=1` joint-selection program. Its earlier deficit-one lemma is
false: [`certificates/nu2-deficit2-cert.jsonl`](certificates/nu2-deficit2-cert.jsonl)
is an exact ordered-model certificate, and
[`certificates/nu3-deficit2-flow.jsonl`](certificates/nu3-deficit2-flow.jsonl)
is the realized flow witness. The PC2 conclusion survives that witness
through a weaving path, so these certificates refute the lemma, not
Q2.

The precise surrounding theorem and historical addenda are preserved
in [`../JointSelection.md`](../JointSelection.md). The live decision
procedure and next proof targets are in
[`../../../docs/ROADMAP.md`](../../../docs/ROADMAP.md).

Contents:

- [`OpenObligations.lean`](OpenObligations.lean): a Lean-checked
  registry of open propositions; it does not prove them;
- [`verification/`](verification/): deficit hunters and exact
  certificate/realization checks;
- [`certificates/`](certificates/): the two cited exact witnesses.

No finite computation in this package is an all-instance proof.
