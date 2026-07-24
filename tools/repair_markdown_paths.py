#!/usr/bin/env python3
"""Apply the migration manifest's path map to live Markdown references."""

from __future__ import annotations

import csv
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "migration-manifest.tsv"
SCAN_ROOTS = ("docs", "proofs", "research", "audits", "experiments")

# Basenames were commonly cited without any directory in the baseline.
# These substitutions apply only when no path component precedes the name.
LANDMARKS = {
    "MANUSCRIPT.md": "proofs/Msverify/K3/Core/Proof.md",
    "THEOREM.md": "proofs/Msverify/EstablishedBounds/Proof.md",
    "Q1-S2X.md": "proofs/Msverify/K3/Q1/S2X.md",
    "Q1-PC1D.md": "proofs/Msverify/K3/Q1/PC1D.md",
    "Q1-COVERAGE.md": "proofs/Msverify/K3/Q1/CoverageAppendix.md",
    "REVIEW-Q1-SESSION6.md": (
        "proofs/Msverify/K3/Q1/reviews/InternalAudit.md"
    ),
    "REVIEW-S17-ROUND8.md": (
        "audits/2026-07-23/reviews/REVIEW-S17-ROUND8.md"
    ),
    "OPEN-THEOREM.md": "research/K3/JointSelection.md",
    "TARGETS.md": "archive/old-roadmaps/TARGETS.md",
    "NEXT-OLD.md": "archive/old-roadmaps/NEXT-OLD.md",
    "NEXT.md": "docs/ROADMAP.md",
    "LIT.md": "docs/LITERATURE.md",
    "PROOF-K3.md": "archive/failed-proof-attempts/PROOF-K3.md",
    "NOTES-K3.md": "archive/failed-proof-attempts/NOTES-K3.md",
    "NOTES-H1.md": "archive/failed-proof-attempts/NOTES-H1.md",
    "HANDOFF-SESSION5.md": "archive/sessions/session-5/HANDOFF.md",
    "HANDOFF.md": "archive/sessions/pre-audit/HANDOFF.md",
    "REPORT.md": "archive/reports/REPORT.md",
    "AUDITOR.md": "audits/2026-07-23/AUDIT-BRIEF.md",
    "GAPS.md": "audits/global/GAPS.md",
    "INVENTORY-2.md": "audits/global/INVENTORY-2.md",
    "INVENTORY.md": "audits/global/INVENTORY.md",
    "DEPENDENCIES.md": "docs/DEPENDENCIES.md",
    "deps.json": "docs/deps.json",
    "LEAN-CORRESPONDENCE.md": (
        "archive/formalization/LEAN-CORRESPONDENCE.md"
    ),
    "Msverify/K2.lean": "proofs/Msverify/K2/K2.lean",
}


def manifest_map() -> dict[str, str]:
    mapping: dict[str, str] = {}
    with MANIFEST.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            source = row["source_path"]
            destination = row["destination_path"]
            if source == destination:
                continue
            mapping[source] = destination
            if source.startswith("solution/"):
                relative = source.removeprefix("solution/")
                if "/" in relative:
                    mapping[relative] = destination
            if source.startswith("solution/audit/"):
                audit_relative = source.removeprefix("solution/audit/")
                if "/" in audit_relative:
                    mapping[audit_relative] = destination
    return mapping


def documents() -> list[Path]:
    return sorted(
        document
        for name in SCAN_ROOTS
        for document in (ROOT / name).rglob("*.md")
        if ".lake" not in document.parts
    )


def main() -> None:
    mapping = manifest_map()
    alternatives = "|".join(
        re.escape(source) for source in sorted(mapping, key=len, reverse=True)
    )
    exact = re.compile(rf"(?<![/\w.-])(?:{alternatives})")
    changed = 0
    replacements = 0
    for document in documents():
        before = document.read_text(encoding="utf-8")
        count = 0

        def replace_exact(match: re.Match[str]) -> str:
            nonlocal count
            count += 1
            return mapping[match.group(0)]

        after = exact.sub(replace_exact, before)
        for basename, destination in LANDMARKS.items():
            pattern = rf"(?<![/\w.-]){re.escape(basename)}"
            after, n = re.subn(pattern, destination, after)
            count += n
        if after != before:
            document.write_text(after, encoding="utf-8")
            changed += 1
            replacements += count
            print(document.relative_to(ROOT))
    print(f"Path repair: {replacements} references in {changed} Markdown files")


if __name__ == "__main__":
    main()
