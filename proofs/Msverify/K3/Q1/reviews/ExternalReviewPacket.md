# External specialist review packet — Q1 / Lemma OM

Date prepared: 2026-07-25

Status: **prepared for external review; no request has been sent and no
external verdict has been received.**

This packet is deliberately narrow. It asks for an adversarial review of
Q1 (S2X-q1 plus PC1(d)); it does not ask the reviewer to assess Q2,
joint selection, the \(k=3\) conjecture, or the general conjecture.

## Exact claim

The certification-grade statement and proof chain are in
[`../Proof.md`](../Proof.md). The public Lean theorem is `K3.Q1.lemmaOM`
in [`../LemmaOM.lean`](../LemmaOM.lean). It states, in the open
\(m=q=1\) regime and with explicit path decompositions:

1. the S2X-q1 optional upper profile admits an integral absorbed
   carrier; and
2. every mid arc whose head cannot reach \(t_3\) may be designated with
   PC1 cap one while the other CAP-M1 caps are retained.

## Requested adversarial checks

Please try to invalidate the proof before endorsing it.

1. Compare `lemmaOM`, `s2x_q1`, and `pc1_q1` literally with the two
   Markdown theorem statements. Report any changed quantifier,
   hypothesis, cap threshold, or implication direction.
2. Recheck the graph-to-word correspondence:
   zero-target deletion, topological ordering, prefix crossing, maximal
   run compression, and exact raw Hoffman equality.
3. Recheck S2X for both source placements and all eight terminal
   placements. Confirm that the induction is genuinely all-length.
4. Recheck PC1 designated-exit extraction from CAP-M1, uniqueness from
   `Nodup`, zero third mass from unreachability, and the distinction
   between the ordinary suffix and the group-3 suffix beginning at
   `openFirst`.
5. Recheck lower/upper compatibility, optional infinite upper bounds,
   and the direction in which Gale--Hoffman is used.
6. Search for a finite counterexample to either public carrier theorem,
   independently of the supplied Python programs.
7. Audit the Lean trust boundary and report whether any nonstandard
   axiom, placeholder, bounded enumeration, or imported open theorem
   enters the public declarations.

## Reproduction

From `proofs/`:

```sh
lake build Msverify.K3.Q1.LemmaOM
lake build
```

From the repository root, the evidence-only finite regressions are
listed in [`../verification/README.md`](../verification/README.md).
They are not premises of the proof.

## Requested response

Please return:

- verdict: verified / verified with corrections / gap found / false;
- the exact file, declaration or displayed equation for every issue;
- whether the issue changes a public theorem or only exposition;
- any counterexample in exact arithmetic; and
- a statement that the review did or did not cover both Q1 branches.

Until such a response is received and archived, the repository status
must remain **pending external specialist review**.
