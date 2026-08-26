#!/usr/bin/env python3
"""Fail on a missing local target in tracked Markdown files."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
INLINE_LINK = re.compile(r"!?\[[^\]]*]\(([^)\n]+)\)")
REFERENCE_LINK = re.compile(r"^\s*\[[^\]]+]:\s*(\S+)", re.MULTILINE)
IGNORED_PREFIXES = ("http://", "https://", "mailto:", "data:", "#")
BYTE_PRESERVED_SNAPSHOTS = {
    "audits/all-results/REVIEW-ALL.md",
    "audits/all-results/REVIEW-ALL-source.md",
    "audits/all-results/DEPENDENCIES-ALL.md",
    "audits/all-results/DEPENDENCIES-ALL-source.md",
    "audits/all-results/STATUS-before-live-closure-2026-07-25.md",
    "archive/old-roadmaps/ROADMAP-before-live-closure-2026-07-25.md",
    "archive/old-roadmaps/ROADMAP-before-live-closure-source-2026-07-25.md",
}


def tracked_markdown() -> list[Path]:
    output = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "*.md"],
        cwd=ROOT,
        text=True,
    )
    return [
        ROOT / line
        for line in output.splitlines()
        if line and line not in BYTE_PRESERVED_SNAPSHOTS
    ]


def normalize(raw: str) -> str | None:
    raw = raw.strip()
    if raw.startswith("<") and ">" in raw:
        raw = raw[1 : raw.index(">")]
    else:
        raw = raw.split(maxsplit=1)[0]
    raw = unquote(raw)
    if not raw or raw.startswith(IGNORED_PREFIXES):
        return None
    return raw.split("#", 1)[0]


def main() -> int:
    broken: list[tuple[Path, str]] = []
    checked = 0
    for document in tracked_markdown():
        text = document.read_text(encoding="utf-8")
        targets = [*INLINE_LINK.findall(text), *REFERENCE_LINK.findall(text)]
        for raw in targets:
            target = normalize(raw)
            if target is None:
                continue
            checked += 1
            resolved = (
                ROOT / target.lstrip("/")
                if target.startswith("/")
                else document.parent / target
            )
            if not resolved.exists():
                broken.append((document.relative_to(ROOT), raw))
    if broken:
        for document, target in broken:
            print(f"BROKEN {document}: {target}")
        print(f"{len(broken)} broken local target(s); {checked} checked")
        return 1
    print(f"Markdown links: {checked} local targets checked; zero broken")
    return 0


if __name__ == "__main__":
    sys.exit(main())
