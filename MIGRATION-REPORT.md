# Zero-loss migration report

Date: 2026-07-23  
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
| Byte-identical baseline destinations | 282 |
| Audited path/import/navigation/status edits | 45 |
| Promised byte-preserving relocations recognized by Git as `R100` | 195 |
| Baseline Lean declarations retained | 32 |
| Baseline top-level Python definitions/classes retained | 335 |
| Baseline Markdown heading sets retained | 35 |
| Minimum token retention among edited baseline Markdown documents | 93.87% |

The 45 non-byte-identical destinations were changed only to repair
paths, Lean imports, Python imports/result locations, workflow
configuration, canonical navigation, or explicit current/historical
status labeling. One Q1 coverage sentence using an omitted “same
calculations” step was expanded into its explicit minimum calculation.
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
- `AGENTS.md` remains a tracked symlink to `CLAUDE.md`.

## Verification evidence

### Manifest and documentation

- `uv run python tools/validate_migration_manifest.py --destinations
  --require-verified`: 327 unique sources and destinations; all
  destinations present; modes preserved; 282 byte-identical and 45
  audited edits.
- `uv run python tools/validate_content_retention.py`: all tracked Lean
  declarations, Python definitions/classes, and Markdown heading sets
  retained; byte-identical baseline policy archive confirmed.
- Git's `--find-renames=100%` audit recognizes all 195 promised
  byte-preserving relocations as `R100`.
- `uv run python tools/check_markdown_links.py`: 128 local targets
  checked; zero broken.
- `uv run python tools/check_live_navigation.py`: exactly one live
  `STATUS.md`, exactly one live `ROADMAP.md`, 44 live Markdown files
  free of stale pre-migration paths, valid `AGENTS.md` symlink, and no
  obsolete `solution/` directory.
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

- `lake build` from `proofs/` completes successfully with 8,662 jobs.
- `lake env lean ../research/K3/Q2/OpenObligations.lean` compiles the
  separate open-obligation registry.
- A source scan finds zero `sorry`, `admit`, or `sorryAx`.
- Package-level `Formalization.md` files retain the distinction between
  paper proofs, Lean-verified fragments, and open statements. The build
  emitted only non-fatal linter warnings.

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

The migration changes no research conclusion. Q1 remains **proved on
paper, internally audited, and pending external specialist review**; it
is not Lean-verified. Q2 remains open. Consequently the smallest
`m=1,q=1` K3 case, K3 as a whole, and the general Morell–Skutella
conjecture remain open. The authoritative labels are in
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
