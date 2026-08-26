#!/usr/bin/env python3
"""Check canonical live entry points and reject superseded path references."""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LIVE_ROOTS = ("docs", "proofs", "research", "audits", "experiments")
STALE = re.compile(
    r"(?:"
    r"solution/"
    r"|audit/(?:code|msverify|Q1-|MANUSCRIPT|OPEN-THEOREM|TARGETS)"
    r"|(?<![A-Za-z])Q1-(?:S2X|PC1D|COVERAGE)\.md"
    r"|REVIEW-Q1-SESSION6\.md"
    r")"
)


def live_markdown() -> list[Path]:
    documents = [ROOT / "README.md", ROOT / "CLAUDE.md"]
    documents.extend(
        path
        for directory in LIVE_ROOTS
        for path in (ROOT / directory).rglob("*.md")
        if ".lake" not in path.parts and "all-results" not in path.parts
    )
    return sorted(set(documents))


def main() -> None:
    expected_status = ROOT / "docs" / "STATUS.md"
    expected_roadmap = ROOT / "docs" / "ROADMAP.md"
    if not expected_status.is_file() or not expected_roadmap.is_file():
        raise SystemExit("canonical STATUS.md or ROADMAP.md is missing")

    statuses = [
        path
        for path in ROOT.rglob("STATUS.md")
        if ".lake" not in path.parts and ".venv" not in path.parts
    ]
    roadmaps = [
        path
        for path in ROOT.rglob("ROADMAP.md")
        if ".lake" not in path.parts and ".venv" not in path.parts
    ]
    if statuses != [expected_status]:
        raise SystemExit(f"multiple live-status candidates: {statuses}")
    if roadmaps != [expected_roadmap]:
        raise SystemExit(f"multiple live-roadmap candidates: {roadmaps}")

    offenders: list[tuple[Path, int, str]] = []
    for document in live_markdown():
        for line_number, line in enumerate(
            document.read_text(encoding="utf-8").splitlines(), 1
        ):
            if STALE.search(line):
                offenders.append(
                    (document.relative_to(ROOT), line_number, line.strip())
                )
    if offenders:
        for document, line_number, line in offenders:
            print(f"STALE {document}:{line_number}: {line}")
        raise SystemExit(f"{len(offenders)} stale live-path references")

    agents = ROOT / "AGENTS.md"
    if not agents.is_symlink() or agents.readlink().as_posix() != "CLAUDE.md":
        raise SystemExit("AGENTS.md is not the expected CLAUDE.md symlink")
    if (ROOT / "solution").exists():
        raise SystemExit("obsolete solution/ directory still exists")

    print(
        "live navigation valid: one STATUS.md, one ROADMAP.md, "
        f"{len(live_markdown())} live Markdown files free of stale paths; "
        "AGENTS.md symlink valid; solution/ absent"
    )


if __name__ == "__main__":
    main()
