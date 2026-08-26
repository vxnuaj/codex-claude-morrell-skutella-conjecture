# Repository migration plan

Status: **Branch migration execution complete; awaiting side-by-side
user review and explicit merge approval**

Migration branch: `repo-reorganization`  
Migration worktree: `/Users/vxuaj/Documents/code/math-llm-migration`  
Immutable comparison worktree: `/Users/vxuaj/Documents/code/math-llm`  
Baseline commit: `a816c84` (`chore: baseline research snapshot`)  
Baseline scope: 327 Git-tracked paths

## 1. Non-negotiable preservation contract

This migration must have **0% information loss and 100% retention of
the substantive baseline**.

The baseline universe is every path returned by:

```sh
git ls-tree -r --name-only a816c84
```

The following rules give “0% information loss” a testable meaning.

1. Every baseline path must appear exactly once in the migration
   manifest and must be assigned a destination or explicitly marked
   unchanged.
2. Every full human-readable proof remains available as a full
   Markdown proof. A package `README.md` is an index; it never replaces,
   abridges, or summarizes away the proof.
3. Every Lean source file remains available. Its new proof package
   must state exactly which paper statements it formalizes and which it
   does not formalize.
4. Every Python source file, exact certificate, reference PDF, review,
   audit, session handoff, failed approach, raw result log, and summary
   remains available.
5. Superseded material is moved to an explicitly labeled archive; it
   is not deleted.
6. Old roadmaps are archived intact. `docs/ROADMAP.md` becomes the only
   live queue, but it does not overwrite or erase earlier queues.
7. A byte-preserving move must retain the baseline file's SHA-256
   digest. Renaming a file does not authorize changing its contents.
8. Link, import, and configuration edits are permitted only when
   required by the new paths. Such edits must not remove mathematical
   content.
9. If a document is materially split, merged, rewritten, or condensed,
   an unchanged baseline copy must also be retained under `archive/`
   until the user separately approves deduplication.
10. Git history is an additional recovery mechanism, not a substitute
    for retention in the reorganized filesystem.
11. No deduplication, pruning, deletion, compression, or replacement of
    substantive material occurs during this migration.
12. Any later proposal to remove redundant material requires a separate
    manifest, a separate commit, and explicit user approval.

Generated caches were not part of the committed baseline and are
outside the preservation universe:

- Lean `.lake/` build products and downloaded package caches;
- Python `__pycache__/` and `*.pyc`;
- virtual environments and local test/editor caches listed in
  `.gitignore`.

The empty nested `.git` metadata formerly under
`solution/audit/msverify/` is repository machinery, not mathematical
content. Its actual Lean project files are part of the baseline and
must all be retained.

## 2. Isolation and comparison strategy

The migration is performed in a sibling Git worktree:

```text
/Users/vxuaj/Documents/code/math-llm
    main at a816c84; untouched comparison copy

/Users/vxuaj/Documents/code/math-llm-migration
    repo-reorganization; all migration work
```

The `main` worktree remains unchanged throughout the migration. Work is
committed incrementally on `repo-reorganization`. Nothing is merged
into `main` until:

1. the manifest accounts for the entire baseline;
2. all preservation and build gates pass;
3. the two worktrees have been compared;
4. the user explicitly approves the merge.

## 3. Target organization

```text
math-llm/
├── README.md
├── AGENTS.md -> CLAUDE.md
├── CLAUDE.md
├── MIGRATION.md
├── pyproject.toml
├── uv.lock
│
├── .github/
│   └── workflows/
│
├── docs/
│   ├── PROBLEM.md
│   ├── STATUS.md
│   ├── ROADMAP.md
│   ├── LITERATURE.md
│   ├── DEPENDENCIES.md
│   └── deps.json
│
├── proofs/
│   ├── README.md
│   ├── lakefile.toml
│   ├── lean-toolchain
│   ├── lake-manifest.json
│   ├── Msverify.lean
│   └── Msverify/
│       ├── Shared/
│       │   ├── README.md
│       │   ├── Basic.lean
│       │   ├── DirectedCuts.lean
│       │   └── FiniteSumEquality.lean
│       │
│       ├── K2/
│       │   ├── README.md
│       │   ├── Proof.md
│       │   ├── Formalization.md
│       │   ├── K2.lean
│       │   └── verification/
│       │
│       ├── EstablishedBounds/
│       │   ├── README.md
│       │   └── Proof.md
│       │
│       └── K3/
│           ├── Live/
│           │   ├── README.md
│           │   ├── Proof.md
│           │   ├── Formalization.md
│           │   └── DependencyAssembly.lean
│           │
│           ├── Core/
│           │   ├── README.md
│           │   ├── Proof.md
│           │   ├── Formalization.md
│           │   ├── SafetyAlgebra.lean
│           │   └── UnitsOfN.lean
│           │
│           └── Q1/
│               ├── README.md
│               ├── S2X.md
│               ├── PC1D.md
│               ├── CoverageAppendix.md
│               ├── Formalization.md
│               ├── reviews/
│               │   └── InternalAudit.md
│               └── verification/
│
├── research/
│   └── K3/
│       ├── README.md
│       ├── JointSelection.md
│       └── Q2/
│           ├── README.md
│           ├── OpenObligations.lean
│           ├── notes/
│           ├── verification/
│           └── certificates/
│
├── audits/
│   ├── README.md
│   ├── all-results/
│   │   ├── README.md
│   │   ├── REVIEW-ALL.md
│   │   ├── deps-all-results.json
│   │   └── classification indexes
│   ├── global/
│   └── 2026-07-23/
│       ├── inventory/
│       ├── gaps/
│       └── reviews/
│
├── experiments/
│   ├── README.md
│   └── legacy/
│       ├── code/
│       ├── audit-code/
│       └── results/
│
├── archive/
│   ├── README.md
│   ├── sessions/
│   ├── failed-proof-attempts/
│   ├── old-roadmaps/
│   └── reviews/
│
└── references/
```

Directory names under the Lean library use Lean-compatible
capitalization. There will be one Lake project under `proofs/`, not a
separate Mathlib installation for each theorem.

The root `REVIEW.md` and `docs/deps.json` are target-rooted: every node is
in the selected transitive dependency closure of the \(k=3\) theorem.
The former comprehensive result ledger and graph remain byte-identically
available under `audits/all-results/`; narrowing the live index never
authorizes deletion of a theorem, proof, formalization, counterexample, or
historical route.

## 4. Standard proof-package contract

Each mathematical proof package uses the following roles:

- `README.md`: exact theorem statement, status, dependencies,
  navigation, and reproduction commands;
- `Proof.md`, `S2X.md`, `PC1D.md`, or another explicitly named `.md`
  file: the complete human-readable proof;
- `*.lean`: the formalized part of the proof;
- `Formalization.md`: an exact paper-to-Lean correspondence table,
  including every unformalized step;
- `verification/`: Python falsifiers, exact finite checks, and
  regression gates;
- `certificates/`: cited exact certificates where applicable;
- `reviews/`: proof-specific adversarial review records.

The package README does **not** absorb or replace the paper proof.

At the migration baseline, Q1 had full Markdown proofs and exact Python
gates but no Q1 Lean proof; the original migration therefore required
`Formalization.md` to state that absence explicitly. As of 2026-07-25,
the exact graph-level Q1 theorem has subsequently been formalized
without placeholders. Its current certificate is
`proofs/Msverify/K3/Q1/Formalization.md`.

## 5. Initial source-to-destination map

The machine-readable manifest created in the next phase will enumerate
every individual path. The following table fixes the high-level
classification.

| Current source | Planned destination |
|---|---|
| `CLAUDE.md`, `AGENTS.md` | remain at repository root; current-state duplication in `CLAUDE.md` is replaced by a link to `docs/STATUS.md` only after the original text is archived |
| `morell-skutella-prompt.md` | `docs/PROBLEM.md` |
| `references/` | remains `references/`, byte-identical |
| `solution/NEXT.md` | `docs/ROADMAP.md` |
| `solution/NEXT-OLD.md` | `archive/old-roadmaps/` |
| `solution/LIT.md` | `docs/LITERATURE.md` |
| `solution/audit/DEPENDENCIES.md` | `docs/DEPENDENCIES.md` |
| `solution/audit/deps.json` | `docs/deps.json` |
| `solution/THEOREM.md` | `proofs/Msverify/EstablishedBounds/Proof.md` |
| `solution/k2/K2-PROOF.md` | `proofs/Msverify/K2/Proof.md` |
| `solution/audit/MANUSCRIPT.md` | `proofs/Msverify/K3/Core/Proof.md` |
| `solution/audit/Q1-S2X.md` | `proofs/Msverify/K3/Q1/S2X.md` |
| `solution/audit/Q1-PC1D.md` | `proofs/Msverify/K3/Q1/PC1D.md` |
| `solution/audit/Q1-COVERAGE.md` | `proofs/Msverify/K3/Q1/CoverageAppendix.md` |
| `solution/audit/REVIEW-Q1-SESSION6.md` | `proofs/Msverify/K3/Q1/reviews/InternalAudit.md` |
| Q1 verification scripts and their local import closure | `proofs/Msverify/K3/Q1/verification/` |
| Lean project configuration | `proofs/` |
| `Basic.lean`, `DirectedCuts.lean`, `FiniteSumEquality.lean` | `proofs/Msverify/Shared/` |
| `K2.lean` | `proofs/Msverify/K2/` |
| `SafetyAlgebra.lean`, `UnitsOfN.lean` | `proofs/Msverify/K3/Core/` |
| `LEAN-CORRESPONDENCE.md` | split into package-level `Formalization.md` files; unchanged original also archived until explicit deduplication approval |
| `OPEN-THEOREM.md` | `research/K3/JointSelection.md`; Q2-specific navigation is in `research/K3/Q2/README.md`; unchanged original retained if materially split |
| `OpenObligations.lean` | `research/K3/Q2/OpenObligations.lean` |
| active Q2 code and exact certificates | `research/K3/Q2/verification/` and `research/K3/Q2/certificates/` |
| global inventories and current gap reports | `audits/global/` |
| dated review packets | `audits/2026-07-23/reviews/` or proof-local `reviews/` |
| `HANDOFF*.md`, `PROOF-K3.md`, `NOTES-*.md`, `REPORT.md`, superseded status documents | corresponding subdirectories of `archive/`, intact |
| remaining `solution/code/` | `experiments/legacy/code/`, initially preserving filenames and relative relationships |
| remaining `solution/audit/code/` | proof/research-local verification if active; otherwise `experiments/legacy/audit-code/` |
| `solution/results/` | `experiments/legacy/results/`, except cited exact certificates assigned to a proof or research package |
| `AUDITOR.md` | `audits/2026-07-23/AUDIT-BRIEF.md` |

No file is moved on the strength of this high-level table alone. The
individual manifest and import/link graph must first resolve its exact
destination and dependency closure.

## 6. Required migration manifest

Before the first content move, create `migration-manifest.tsv` with one
row for every baseline path and these columns:

```text
source_path
source_mode
source_git_blob
source_sha256
source_size
classification
destination_path
action
content_policy
verification_gate
status
```

Permitted `action` values:

- `unchanged`
- `move-byte-identical`
- `move-path-edits-only`
- `archive-byte-identical`
- `split-original-archived`

Every source path must occur exactly once. Every destination must be
unique unless the row is explicitly marked `split-original-archived`.
The manifest itself is committed before content moves begin.

Symlinks are inventoried by their link target, not by dereferencing
them. Binary PDFs and result artifacts are inventoried by Git blob,
SHA-256, and size.

## 7. Migration phases

### Phase 0 — Baseline and isolated worktree

- [x] Initialize Git repository.
- [x] Commit baseline `a816c84`.
- [x] Create `repo-reorganization`.
- [x] Create sibling worktree.
- [x] Write this preservation contract.

### Phase 1 — Inventory and dependency discovery

- [x] Generate the 327-row manifest.
- [x] Extract every Markdown path/link reference.
- [x] Compute Python local-import relationships.
- [x] Record Lean module imports.
- [x] Classify every artifact as canonical proof, active research,
      audit, history, experiment, certificate, raw result, reference,
      or project metadata.
- [x] Stop if any path lacks a destination (none did).

Committed Phase-1 evidence:

- `migration-manifest.tsv`: 327 baseline rows, unique sources and
  destinations, with Git blobs, SHA-256 digests, sizes, classifications,
  preservation actions, and gates;
- `migration-markdown-links.tsv`: every baseline Markdown link;
- `migration-python-imports.tsv`: every parsed Python import, including
  resolved local candidates;
- `migration-lean-imports.tsv`: every baseline Lean import;
- `tools/build_migration_inventory.py` and
  `tools/validate_migration_manifest.py`: deterministic regeneration and
  validation.

### Phase 2 — Root navigation and project tooling

- [x] Add a concise root `README.md`.
- [x] Add root `pyproject.toml` and `uv.lock`.
- [x] Create `docs/STATUS.md` as the sole live global status.
- [x] Create `docs/ROADMAP.md` as the sole live queue.
- [x] Keep all prior status and roadmap text in the archive.

### Phase 3 — Proof and Lean packages

- [x] Move the shared Lean foundation.
- [x] Build the K2 package.
- [x] Build the established-bounds package.
- [x] Build the K3 core package.
- [x] Build the Q1 package with complete Markdown proofs, review, and
      verification dependency closure.
- [x] Create exact package-level formalization correspondence files.
- [x] Update Lean imports without changing theorem content.
- [x] Run `lake build`.

### Phase 4 — Active research

- [x] Create `research/K3/` and the Q2 package.
- [x] Move the precise open theorem, Q2 notes, code, and certificates.
- [x] Preserve the distinction between proved Q1 and open Q2.
- [x] Ensure no open statement is placed or labeled as a proved result.

### Phase 5 — Audits and historical archive

- [x] Move global inventories and gap reports.
- [x] Move dated reviews.
- [x] Archive all handoffs, superseded proof attempts, notes, and old
      roadmaps intact.
- [x] Add archive indexes that state chronology and supersession without
      rewriting historical content.

### Phase 6 — Experiments and results

- [x] Move legacy code and results while preserving their dependency
      relationships.
- [x] Separate cited exact certificates from numerical evidence without
      deleting either.
- [x] Update paths only after import and result-file consumers are known.
- [x] Run all UV regressions.

### Phase 7 — Final reconciliation

- [x] Prove manifest completeness.
- [x] Verify hashes for byte-identical moves and archives.
- [x] Check all internal Markdown links.
- [x] Check all Python imports.
- [x] Check all Lean imports and run `lake build`.
- [x] Run exact proof-specific gates and legacy regressions.
- [x] Produce `MIGRATION-REPORT.md`.
- [x] Compare both worktrees.
- [x] Record explicit user approval as a mandatory merge gate. Approval
      has not been given, and no merge has occurred.

## 8. Mandatory verification gates

### Preservation

- Baseline path count and manifest row count agree.
- Every baseline Git blob is either present byte-identically at its
  destination or covered by an archived original.
- Every baseline symlink has an accounted-for destination and target.
- No reference PDF, exact certificate, raw result, or historical
  Markdown document is missing.
- `git diff --find-renames=100% a816c84...repo-reorganization`
  identifies every promised byte-identical move as a rename.

### Documentation

- No broken relative Markdown links.
- No live document points to a superseded location.
- Every archive document is labeled historical without altering its
  underlying record.
- Exactly one live status document and one live roadmap exist.
- Proof-package READMEs link to, rather than replace, complete proofs.

### Lean

- All baseline `.lean` declarations remain present.
- Lean import rewrites are path-only unless separately justified.
- `lake build` succeeds with zero `sorry`.
- Formalization correspondence does not overstate what Lean verifies.

### Python and UV

The reorganized equivalents of the following regressions must pass
under UV:

```sh
uv run python verification/verify_appendix.py
uv run python verification/test_controls.py
uv run python verification/test_k2_theorem.py 3 40
uv run python verification/test_k3_bound.py 2 40
```

The Q1 exact gates must reproduce their recorded zero-failure outcomes:

- S2X placement-complete exact certificates through length 5;
- S2X formula coverage through length 6;
- PC1d exact certificates through length 5;
- PC1d formula coverage through length 6;
- PC1d independent state recurrence through length 6.

Finite gates remain computational evidence and are never substituted
for the all-length paper proofs.

## 9. Commit and review discipline

Each phase receives its own commit or small sequence of single-purpose
commits. A phase is not marked complete until its gates pass.

Commit messages will distinguish:

- byte-identical moves;
- path/import rewrites;
- newly written navigation metadata;
- archival classification;
- build or verification repairs.

Mathematical edits are outside this migration. If a genuine
mathematical error is discovered, migration pauses and the error is
reported separately; it is not silently repaired as an organizational
change.

## 10. Completion criterion

Execution of the migration branch is complete only if items 1–7 hold.
Integration into `main` is complete only after item 8 also holds:

1. all 327 baseline paths are accounted for;
2. all substantive baseline information remains in the reorganized
   filesystem;
3. every complete Markdown proof remains complete;
4. every Lean and Python source remains present and usable;
5. every reference, certificate, result, review, failed approach, and
   historical note remains accessible;
6. all preservation, link, Lean, and UV gates pass;
7. `MIGRATION-REPORT.md` records the evidence;
8. the user has compared the baseline and migration worktrees and
   explicitly approved merging.

Items 1–7 now hold. Item 8 is intentionally pending. Until it holds,
`main` at `a816c84` remains the authoritative untouched baseline and
the migration is reversible by abandoning `repo-reorganization`.
