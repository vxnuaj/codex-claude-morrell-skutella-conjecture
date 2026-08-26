# Comprehensive results archive

This directory preserves the repository-wide mathematical audit that
predates the target-rooted \(k=3\) ledger.

Nothing in this directory is a live proof dependency merely because it was
audited. Status and dependency claims for the selected proof route are
governed only by [`../../REVIEW.md`](../../REVIEW.md) and
[`../../docs/deps.json`](../../docs/deps.json).

## Exact preserved snapshots

| Snapshot | SHA-256 at preservation time |
|---|---|
| [`REVIEW-ALL.md`](REVIEW-ALL.md) | `76099d78167937b1049cc18153960d71a96e08923c1012a4b3a3b79c14203fe3` |
| [`deps-all-results.json`](deps-all-results.json) | `9344fdfdec4cbd85b3196f4e42611097ec8154ee34b6e895b884998fda1f0a5f` |
| [`DEPENDENCIES-ALL.md`](DEPENDENCIES-ALL.md) | `e6a5c35798c2ba2d349eea5b2eca28573182d6d6b28cb9c41817c00fac677322` |
| [`STATUS-before-live-closure-2026-07-25.md`](STATUS-before-live-closure-2026-07-25.md) | `646e75123b427916e2ec12948f468590c67133fd18fb8c0e78664b459e8ef5c7` |

The preceding live queue is preserved under
[`../../archive/old-roadmaps/ROADMAP-before-live-closure-2026-07-25.md`](../../archive/old-roadmaps/ROADMAP-before-live-closure-2026-07-25.md)
with SHA-256
`971a4bf8450e0cc426d0a991304b302281070179c3c6fe75f870b97495a148eb`.

These files contain the complete 179-result checklist and its former
138-node graph/narrative. They are retained for information preservation,
claim provenance, and later comparison.

## Classification indexes

- [`INDEPENDENT-RESULTS.md`](INDEPENDENT-RESULTS.md): true results that
  are not premises of the selected \(k=3\) route.
- [`ALTERNATIVE-ROUTES.md`](ALTERNATIVE-ROUTES.md): \(k=3\)-related
  theorems and conjectural strategies lacking a selected final assembly.
- [`REFUTATIONS.md`](REFUTATIONS.md): false statements and exact
  counterexample packages.
- [`HISTORICAL.md`](HISTORICAL.md): obsolete, superseded, or
  under-specified proof programs.

The actual proof notes and Lean sources remain in their theorem-specific
packages under [`../../proofs/`](../../proofs/). This index does not
replace or abridge them.
