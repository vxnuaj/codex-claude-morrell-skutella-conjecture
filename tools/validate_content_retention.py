#!/usr/bin/env python3
"""Structural zero-loss checks for baseline sources with edited paths."""

from __future__ import annotations

import ast
import csv
import hashlib
import re
import subprocess
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BASELINE = "a816c84"
MANIFEST = ROOT / "migration-manifest.tsv"
LEAN_DECL = re.compile(
    r"^\s*(?:def|theorem|lemma|structure|class|inductive|abbrev|"
    r"instance|axiom|opaque)\s+([A-Za-z_][A-Za-z0-9_'.]*)",
    re.MULTILINE,
)
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.MULTILINE)
MARKDOWN_PATH = re.compile(r"(?:[A-Za-z0-9_.-]+/)*[A-Za-z0-9_.-]+\.md")
WORD = re.compile(r"[\wρπℓδ]+", re.UNICODE)
ALLOWED_MISSING_HEADINGS = {
    "solution/NEXT.md": {
        "NEXT — program state and queue (through session 6; 2026-07-23)"
    },
    "solution/audit/README.md": {
        "Audit directory — <PATH>.md deliverables (2026-07-23)"
    },
}
ARCHIVED_BASELINE_COPIES = {
    "solution/THEOREM.md": (
        "archive/superseded-proofs/EstablishedBounds-Proof-before-Theorem-F-repair.md",
        "7c7edff:proofs/Msverify/EstablishedBounds/Proof.md",
    ),
}
ARCHIVED_RETENTION_COPIES = {
    "solution/NEXT.md":
        "archive/old-roadmaps/ROADMAP-before-live-closure-2026-07-25.md",
    "solution/audit/DEPENDENCIES.md":
        "audits/all-results/DEPENDENCIES-ALL.md",
}


def git_blob(blob: str) -> bytes:
    return subprocess.check_output(
        ["git", "cat-file", "blob", blob], cwd=ROOT
    )


def rows() -> list[dict[str, str]]:
    with MANIFEST.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def destination_bytes(row: dict[str, str]) -> bytes:
    path = ROOT / row["destination_path"]
    if path.is_symlink():
        return path.readlink().as_posix().encode()
    return path.read_bytes()


def python_symbols(data: bytes, path: str) -> set[tuple[str, str]]:
    tree = ast.parse(data.decode("utf-8"), filename=path)
    return {
        (type(node).__name__, node.name)
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
    }


def token_retention(before: str, after: str) -> float:
    baseline = Counter(token.casefold() for token in WORD.findall(before))
    current = Counter(token.casefold() for token in WORD.findall(after))
    retained = sum((baseline & current).values())
    return retained / max(1, sum(baseline.values()))


def normalized_headings(text: str) -> set[str]:
    return {
        MARKDOWN_PATH.sub("<PATH>.md", heading)
        for heading in HEADING.findall(text)
    }


def main() -> None:
    manifest = rows()
    exact = 0
    edited = 0
    lean_declarations = 0
    python_symbols_checked = 0
    markdown_documents = 0
    lowest_markdown_retention = 1.0
    archived_baselines = 0

    for row in manifest:
        before = git_blob(row["source_git_blob"])
        after = destination_bytes(row)
        if hashlib.sha256(after).hexdigest() == row["source_sha256"]:
            exact += 1
        else:
            edited += 1

        source = row["source_path"]
        retained_after = after
        if source in ARCHIVED_RETENTION_COPIES:
            retained_after = (
                ROOT / ARCHIVED_RETENTION_COPIES[source]
            ).read_bytes()
        if source in ARCHIVED_BASELINE_COPIES:
            archive_path, pre_repair_revision = ARCHIVED_BASELINE_COPIES[source]
            archived = (ROOT / archive_path).read_bytes()
            expected = subprocess.check_output(
                ["git", "show", pre_repair_revision], cwd=ROOT
            )
            if archived != expected:
                raise SystemExit(
                    f"archived pre-repair copy is not byte-identical: {source}"
                )
            retained_after = archived
            archived_baselines += 1

        if source.endswith(".lean"):
            old = set(LEAN_DECL.findall(before.decode("utf-8")))
            new = set(LEAN_DECL.findall(after.decode("utf-8")))
            missing = sorted(old - new)
            if missing:
                raise SystemExit(
                    f"Lean declarations missing after {source}: {missing}"
                )
            lean_declarations += len(old)

        if source.endswith(".py"):
            old = python_symbols(before, source)
            new = python_symbols(after, row["destination_path"])
            missing = sorted(old - new)
            if missing:
                raise SystemExit(
                    f"Python definitions/classes missing after {source}: {missing}"
                )
            python_symbols_checked += len(old)

        if source.endswith(".md") and source != "CLAUDE.md":
            old_text = before.decode("utf-8")
            new_text = retained_after.decode("utf-8")
            old_headings = normalized_headings(old_text)
            new_headings = normalized_headings(new_text)
            allowed = ALLOWED_MISSING_HEADINGS.get(source, set())
            missing = sorted(old_headings - new_headings - allowed)
            if missing:
                raise SystemExit(
                    f"Markdown headings missing after {source}: {missing}"
                )
            ratio = token_retention(old_text, new_text)
            if ratio < 0.80:
                raise SystemExit(
                    f"low textual retention for {source}: {ratio:.3%}"
                )
            lowest_markdown_retention = min(lowest_markdown_retention, ratio)
            markdown_documents += 1

    claude_row = next(row for row in manifest if row["source_path"] == "CLAUDE.md")
    archived = (ROOT / "archive/project-policy/CLAUDE-baseline.md").read_bytes()
    if hashlib.sha256(archived).hexdigest() != claude_row["source_sha256"]:
        raise SystemExit("archived baseline CLAUDE.md is not byte-identical")

    print(
        "content retention valid: "
        f"{len(manifest)} baseline paths ({exact} byte-identical, {edited} edited); "
        f"{lean_declarations} Lean declarations retained; "
        f"{python_symbols_checked} Python definitions/classes retained; "
        f"{markdown_documents} Markdown heading sets retained "
        f"(minimum token retention {lowest_markdown_retention:.2%}); "
        f"{archived_baselines} mathematically superseded source(s) archived "
        "byte-identically; baseline policy archived byte-identically"
    )


if __name__ == "__main__":
    main()
