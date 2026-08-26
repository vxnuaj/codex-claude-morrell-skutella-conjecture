# Zero-loss migration report

Date: 2026-07-23  
Last revalidated after the target-rooted dependency split: 2026-07-25
Migration branch: `repo-reorganization`  
Baseline commit: `a816c84` (`chore: baseline research snapshot`)  
Migration worktree: `/Users/vxuaj/Documents/code/math-llm-migration`  
Untouched comparison worktree: `/Users/vxuaj/Documents/code/math-llm`

## Outcome

The branch migration specified in [MIGRATION.md](MIGRATION.md) is
complete and ready for side-by-side user review. It has not been merged
into `main`.

All 327 Git-tracked baseline paths are represented exactly once in the
[migration manifest](migration-manifest.tsv), all 327 destinations are
present with their Git modes preserved, and all manifest rows have
status `verified`. The original `math-llm` worktree remains clean at
`a816c84`; no file was deleted or modified there.

This report certifies the reorganization branch. It does not constitute
user approval to merge.

## Preservation ledger

| Check | Result |
|---|---:|
| Baseline paths | 327 |
| Unique manifest source paths | 327 |
| Unique manifest destination paths | 327 |
| Manifest rows marked `verified` | 327 |
| Byte-identical baseline destinations | 279 |
| Audited path/import/navigation/status/formalization edits | 48 |
| Promised byte-preserving relocations recognized by Git as `R100` | 195 |
| Baseline Lean declarations retained | 32 |
| Baseline top-level Python definitions/classes retained | 335 |
| Baseline Markdown heading sets retained | 35 |
| Minimum token retention among edited baseline Markdown documents | 89.67% |

The 48 non-byte-identical destinations were changed only to repair
paths, Lean imports, Python imports/result locations, workflow
configuration, canonical navigation, or explicit current/historical
status labeling, or to add the Stage 0--4 audit and exact formalization
record. One Q1 coverage sentence using an omitted “same calculations”
step was expanded into its explicit minimum calculation.
No theorem statement, proof status, certificate, or mathematical
conclusion was silently strengthened.

The baseline policy file is archived byte-identically at
[`archive/project-policy/CLAUDE-baseline.md`](archive/project-policy/CLAUDE-baseline.md).
All six reference PDFs, all eight Lean source files, all 76 Python
source files, both Q2 exact-certificate files, all 191 classified legacy
result artifacts, and every baseline historical Markdown document are
present. No substantive material was deduplicated, condensed away, or
discarded.

## Canonical organization

- Complete paper proofs, their Lean scope documents, and proof-specific
  verification now live under [`proofs/`](proofs/README.md).
- Active K3/Q2 work, its formal obligation registry, verification code,
  and exact certificates live under
  [`research/K3/Q2/`](research/K3/Q2/README.md).
- Current and dated audits live under [`audits/`](audits/README.md).
- Superseded handoffs, failed proof routes, old queues, and prior status
  records remain under [`archive/`](archive/README.md), with historical
  labels and intact underlying records.
- Legacy computation and all raw results remain under
  [`experiments/legacy/`](experiments/legacy/README.md).
- [`docs/STATUS.md`](docs/STATUS.md) is the sole live global research
  status, and [`docs/ROADMAP.md`](docs/ROADMAP.md) is the sole live
  queue.
- [`REVIEW.md`](REVIEW.md) and [`docs/deps.json`](docs/deps.json) now
  contain the same selected 64-node \(k=3\) dependency closure. The former
  comprehensive 179-result review, 138-node graph, and dependency
  narrative are preserved byte-for-byte under
  [`audits/all-results/`](audits/all-results/README.md).
- `AGENTS.md` remains a tracked symlink to `CLAUDE.md`.

## Verification evidence

### Manifest and documentation

- `uv run python tools/validate_migration_manifest.py --destinations
  --require-verified`: 327 unique sources and destinations; all
  destinations present; modes preserved; 277 byte-identical and 50
  audited edits.
- `uv run python tools/validate_content_retention.py`: all tracked Lean
  declarations, Python definitions/classes, and Markdown heading sets
  retained; byte-identical baseline policy archive confirmed.
- Git's `--find-renames=100%` audit recognizes all 195 promised
  byte-preserving relocations as `R100`.
- `uv run python tools/check_markdown_links.py`: 534 local targets
  checked; zero broken.
- `uv run python tools/check_live_navigation.py`: exactly one live
  `STATUS.md`, exactly one live `ROADMAP.md`, 71 live Markdown files
  free of stale pre-migration paths, valid `AGENTS.md` symlink, and no
  obsolete `solution/` directory.
- `uv run python tools/validate_live_dependency_graph.py`: 64 nodes,
  139 edges, root Q2-14, maximum depth 15; every node reachable, graph
  acyclic, checklist rows unique, and comprehensive archive hashes intact.
- All three GitHub workflow files parse as YAML, and `git diff --check`
  reports no whitespace errors.

### Python and UV

- Python byte-compilation succeeds for canonical verification, Q1, Q2,
  audit, and legacy code.
- Import-only loading succeeds for all 18 migrated root/Q2/audit entry
  points and all 15 guarded Q1 verification scripts. The unguarded
  `dual_extract.py` runs successfully as a script.
- `uv run python verification/verify_appendix.py`: every appendix claim
  verifies in exact `Fraction` arithmetic.
- `uv run python verification/test_controls.py`: both positive controls
  and the true-\(d_{\max}\) regression pass.
- `uv run python verification/test_k2_theorem.py 3 40`: 40 instances,
  120 flows, and 1,179 divisible-good routings validated; K2 reduction
  accounting passes.
- `uv run python verification/test_k3_bound.py 2 40`: 40 instances and
  1,822 routings validated; Corollary D′ accounting passes.

### Lean

- `lake build` from `proofs/` completes successfully with 8,733 jobs,
  including the public Q1 entry point `K3.Q1.lemmaOM`.
- `lake env lean ../research/K3/Q2/OpenObligations.lean` compiles the
  separate open-obligation registry.
- A source scan finds zero proof-term uses of `sorry` or `admit` and
  zero `sorryAx` dependencies (the only textual `sorry` occurrences
  are explanatory comments).
- Package-level `Formalization.md` files retain the distinction between
  fully Lean-verified claims, explicit published premises, and open
  statements. Every closed project-owned Stage 2 result and all 34
  Stage 3 items classified proven or false through K42 are fully
  Lean-verified or Lean-refuted;
  K43--K45 are exact definitions only. Q1-01, Q1-02, and Q1-14--Q1-24
  are now exact graph-level Lean theorems. The build emitted only
  non-fatal linter warnings.
- The Stage 4 formalization proves H03's affine-avoidance/relative-density
  step and full graph-flow versions of H04, H06, H07, H16, H18, and H21;
  compact arithmetic kernels remain as independent cross-checks.
- `uv run python
  proofs/Msverify/K3/Historical/verification/stage4_exact.py`: all six
  Stage 4 certificate groups pass in exact `Fraction` arithmetic.
- `K3/Live/DependencyAssembly.lean` verifies the generic binary and
  four-positive-regime case splits and is imported by `Msverify.lean`; it
  contains no JS, Q2, or conjecture assumption.

### Q1 exact gates

| Gate | Cases | Result |
|---|---:|---|
| S2X placement-complete exact columns through length 5 | 1,893,888 | zero uncovered, formula, or column failures |
| S2X formula coverage through length 6 | 15,774,060 | zero uncovered, formula, or column failures |
| PC1d exact columns through length 5 | 455,350 | zero uncovered, formula, or column failures |
| PC1d formula coverage through length 6 | 5,100,250 | zero uncovered, formula, or column failures |
| PC1d independent state recurrence through length 6 | 2,594,685 | zero invariant failures |

These finite exhaustive gates are computational evidence, not proofs of
the all-length statements.

## Mathematical status

The Stage 2 audit closes the repository-certification work for B01--B17:
all closed project-owned entries now have exact Markdown and Lean proofs
or refutations, while B09a/B11a remain explicitly open and B15a remains an
external boundary. This changes no conclusion about the main conjecture.
The Stage 3 audit likewise closes the classification/formalization work for
K01--K46: all 34 items classified proven or false through K42 are
Lean-verified or Lean-refuted, the genuine open propositions remain
explicit, and obsolete items—including unformulated K31/K46—are retired
without deleting their history. This also changes no conclusion about the
main conjecture. The Stage 4 audit closes H01--H29 in the same
truth-preserving sense: applicable local lemmas and exact refutations are
formalized, while incomplete algorithms and proof ladders are retired N/A
with their source record preserved. No Stage 4 node is inserted into the
live joint-selection dependency chain.
Q1 is **proved on paper, internally audited, and exactly graph-level
Lean-verified**, with external specialist review pending. Q2 remains open.
Consequently the smallest `m=1,q=1` K3 case remains open. The target-rooted
rebuild also makes explicit that the scoped JS cases
`m=1,q≥2`, `m≥2,q=1`, and `m≥2,q≥2` have no complete assembly.
Therefore K3 as a whole and the general Morell–Skutella conjecture remain
open even if Q2 alone were closed. The authoritative labels are in
[`docs/STATUS.md`](docs/STATUS.md).

## Incremental branch history

- `94c9e58` — define the zero-loss migration.
- `78f46cc` — inventory the complete baseline.
- `e3684eb` — establish canonical documentation and UV tooling.
- `f2384fa` — assemble proof and Lean packages.
- `76eceeb` — relocate research, archive, and experiment corpora.
- `a210cdf` — repair navigation, paths, imports, and workflows.
- `2676e1c` — add final preservation and navigation gates.
- The report, verified manifest, and final phase status are recorded in
  the final certification commit containing this file.

## Merge gate

The two worktrees are intentionally retained:

```text
/Users/vxuaj/Documents/code/math-llm
    main at a816c84; clean and untouched

/Users/vxuaj/Documents/code/math-llm-migration
    repo-reorganization; certified migration
```

The next action is human side-by-side review. Nothing should be merged
into `main` unless the user explicitly approves it after that review.
