#!/usr/bin/env python3
"""Build the zero-loss baseline manifest and dependency inventories.

All source bytes are read from the immutable Git baseline, not from the
working tree.  The mapping is deliberately explicit at the mathematical
artifact level and rule-based only for homogeneous legacy code/results.
"""

from __future__ import annotations

import ast
import argparse
import csv
import hashlib
import re
import subprocess
from pathlib import Path


BASELINE = "a816c84"
ROOT = Path(__file__).resolve().parents[1]

Q1_CODE = {
    "coverage_blocks.py",
    "coverage_dp.py",
    "coverage_hunt.py",
    "coverage_hunt2.py",
    "dichotomy_gate.py",
    "dual_extract.py",
    "dual_rule.py",
    "dual_scan.py",
    "dual_scan2.py",
    "dual_verify.py",
    "dual_verify2.py",
    "om2.py",
    "ordered_twoledger.py",
    "pc1d_coverage.py",
    "pc1d_ordered.py",
    "pc1d_states.py",
}

Q2_CODE = {"nu2.py", "nu2_cert.py", "nu3.py", "nu3b.py"}

AUDIT_CODE = {
    "fc_check.py",
    "fq1.py",
    "review_s17.py",
    "save_negv1.py",
    "t1cap.py",
    "t1dzig.py",
    "t1fat.py",
    "t1zig.py",
    "t1zig2.py",
}

ROOT_VERIFICATION = {
    "test_controls.py",
    "test_k2_theorem.py",
    "test_k3_bound.py",
    "verify_appendix.py",
    "verify_counterexample.py",
}

Q2_CERTIFICATES = {
    "nu2-deficit2-cert.jsonl",
    "nu3-deficit2-flow.jsonl",
}

EXPLICIT_DESTINATIONS = {
    ".gitignore": ".gitignore",
    "AGENTS.md": "AGENTS.md",
    "AUDITOR.md": "audits/2026-07-23/AUDIT-BRIEF.md",
    "CLAUDE.md": "CLAUDE.md",
    "morell-skutella-prompt.md": "docs/PROBLEM.md",
    "solution/HANDOFF-SESSION5.md": "archive/sessions/session-5/HANDOFF.md",
    "solution/HANDOFF.md": "archive/sessions/pre-audit/HANDOFF.md",
    "solution/LIT.md": "docs/LITERATURE.md",
    "solution/NEXT-OLD.md": "archive/old-roadmaps/NEXT-OLD.md",
    "solution/NEXT.md": "docs/ROADMAP.md",
    "solution/NOTES-H1.md": "archive/failed-proof-attempts/NOTES-H1.md",
    "solution/NOTES-K3.md": "archive/failed-proof-attempts/NOTES-K3.md",
    "solution/PROOF-K3.md": "archive/failed-proof-attempts/PROOF-K3.md",
    "solution/README.md": "archive/sessions/pre-audit/SOLUTION-README.md",
    "solution/REPORT.md": "archive/reports/REPORT.md",
    "solution/THEOREM.md": "proofs/Msverify/EstablishedBounds/Proof.md",
    "solution/audit/DEPENDENCIES.md": "docs/DEPENDENCIES.md",
    "solution/audit/GAPS.md": "audits/global/GAPS.md",
    "solution/audit/INVENTORY-2.md": "audits/global/INVENTORY-2.md",
    "solution/audit/INVENTORY.md": "audits/global/INVENTORY.md",
    "solution/audit/LEAN-CORRESPONDENCE.md":
        "archive/formalization/LEAN-CORRESPONDENCE.md",
    "solution/audit/MANUSCRIPT.md": "proofs/Msverify/K3/Core/Proof.md",
    "solution/audit/OPEN-THEOREM.md": "research/K3/JointSelection.md",
    "solution/audit/Q1-COVERAGE.md":
        "proofs/Msverify/K3/Q1/CoverageAppendix.md",
    "solution/audit/Q1-PC1D.md": "proofs/Msverify/K3/Q1/PC1D.md",
    "solution/audit/Q1-S2X.md": "proofs/Msverify/K3/Q1/S2X.md",
    "solution/audit/README.md": "audits/README.md",
    "solution/audit/REVIEW-PACKET-2.md":
        "audits/2026-07-23/reviews/REVIEW-PACKET-2.md",
    "solution/audit/REVIEW-PACKET-3.md":
        "audits/2026-07-23/reviews/REVIEW-PACKET-3.md",
    "solution/audit/REVIEW-PACKET-FC.md":
        "audits/2026-07-23/reviews/REVIEW-PACKET-FC.md",
    "solution/audit/REVIEW-Q1-SESSION6.md":
        "proofs/Msverify/K3/Q1/reviews/InternalAudit.md",
    "solution/audit/REVIEW-S17-ROUND8.md":
        "audits/2026-07-23/reviews/REVIEW-S17-ROUND8.md",
    "solution/audit/TARGETS.md": "archive/old-roadmaps/TARGETS.md",
    "solution/audit/deps.json": "docs/deps.json",
    "solution/audit/msverify/.gitignore": "proofs/.gitignore",
    "solution/audit/msverify/Msverify.lean": "proofs/Msverify.lean",
    "solution/audit/msverify/Msverify/Basic.lean":
        "proofs/Msverify/Shared/Basic.lean",
    "solution/audit/msverify/Msverify/DirectedCuts.lean":
        "proofs/Msverify/Shared/DirectedCuts.lean",
    "solution/audit/msverify/Msverify/FiniteSumEquality.lean":
        "proofs/Msverify/Shared/FiniteSumEquality.lean",
    "solution/audit/msverify/Msverify/K2.lean":
        "proofs/Msverify/K2/K2.lean",
    "solution/audit/msverify/Msverify/OpenObligations.lean":
        "research/K3/Q2/OpenObligations.lean",
    "solution/audit/msverify/Msverify/SafetyAlgebra.lean":
        "proofs/Msverify/K3/Core/SafetyAlgebra.lean",
    "solution/audit/msverify/Msverify/UnitsOfN.lean":
        "proofs/Msverify/K3/Core/UnitsOfN.lean",
    "solution/audit/msverify/README.md":
        "archive/formalization/MSVERIFY-TEMPLATE-README.md",
    "solution/audit/msverify/lake-manifest.json": "proofs/lake-manifest.json",
    "solution/audit/msverify/lakefile.toml": "proofs/lakefile.toml",
    "solution/audit/msverify/lean-toolchain": "proofs/lean-toolchain",
    "solution/k2/K2-PROOF.md": "proofs/Msverify/K2/Proof.md",
}


def git(*args: str, text: bool = True) -> str | bytes:
    return subprocess.check_output(
        ["git", *args], cwd=ROOT, text=text
    )


def baseline_entries() -> list[tuple[str, str, str]]:
    raw = git("ls-tree", "-r", "-z", BASELINE, text=False)
    assert isinstance(raw, bytes)
    entries: list[tuple[str, str, str]] = []
    for record in raw.split(b"\0"):
        if not record:
            continue
        metadata, path_bytes = record.split(b"\t", 1)
        mode, obj_type, blob = metadata.decode().split()
        if obj_type != "blob":
            raise ValueError(f"unexpected object type {obj_type}: {path_bytes!r}")
        entries.append((mode, blob, path_bytes.decode()))
    return entries


def destination(source: str) -> str:
    if source in EXPLICIT_DESTINATIONS:
        return EXPLICIT_DESTINATIONS[source]
    if source.startswith("references/"):
        return source
    workflow_prefix = "solution/audit/msverify/.github/workflows/"
    if source.startswith(workflow_prefix):
        return ".github/workflows/" + source.removeprefix(workflow_prefix)
    audit_code_prefix = "solution/audit/code/"
    if source.startswith(audit_code_prefix):
        name = source.removeprefix(audit_code_prefix)
        if name in Q1_CODE:
            return f"proofs/Msverify/K3/Q1/verification/{name}"
        if name in Q2_CODE:
            return f"research/K3/Q2/verification/{name}"
        if name in AUDIT_CODE:
            return f"audits/2026-07-23/verification/{name}"
        raise ValueError(f"unclassified audit code: {source}")
    code_prefix = "solution/code/"
    if source.startswith(code_prefix):
        name = source.removeprefix(code_prefix)
        if name in ROOT_VERIFICATION:
            return f"verification/{name}"
        return f"experiments/legacy/code/{name}"
    results_prefix = "solution/results/"
    if source.startswith(results_prefix):
        name = source.removeprefix(results_prefix)
        if name in Q2_CERTIFICATES:
            return f"research/K3/Q2/certificates/{name}"
        return f"experiments/legacy/results/{name}"
    raise ValueError(f"unclassified baseline path: {source}")


def classification(source: str, dest: str) -> str:
    if source in {".gitignore", "AGENTS.md", "CLAUDE.md"}:
        return "project-metadata"
    if source.startswith("references/"):
        return "reference"
    if dest.startswith("proofs/"):
        if dest.endswith(".lean"):
            return "lean-proof"
        if "/verification/" in dest:
            return "proof-verification"
        if dest.endswith((".toml", ".json")) or dest.endswith("lean-toolchain"):
            return "lean-project-metadata"
        return "canonical-proof"
    if dest.startswith("research/"):
        if dest.endswith(".lean"):
            return "open-formal-registry"
        if "/verification/" in dest:
            return "research-verification"
        if "/certificates/" in dest:
            return "exact-certificate"
        return "active-research"
    if dest.startswith("docs/"):
        return "current-project-documentation"
    if dest.startswith("audits/"):
        if "/verification/" in dest:
            return "audit-verification"
        return "audit"
    if dest.startswith("archive/"):
        return "historical-archive"
    if dest.startswith("verification/"):
        return "regression-verification"
    if dest.startswith("experiments/legacy/code/"):
        return "legacy-experiment-code"
    if dest.startswith("experiments/legacy/results/"):
        return "legacy-experiment-result"
    if dest.startswith(".github/"):
        return "ci-configuration"
    raise ValueError(f"unclassified destination: {dest}")


def policy(source: str, dest: str) -> tuple[str, str, str]:
    suffix = Path(source).suffix.lower()
    if source == "CLAUDE.md":
        return (
            "split-original-archived",
            "retain byte-identical original at "
            "archive/project-policy/CLAUDE-baseline.md; root copy may lose "
            "only duplicated live-status prose",
            "archived original hash + policy/status link audit",
        )
    if source == "solution/audit/LEAN-CORRESPONDENCE.md":
        return (
            "archive-byte-identical",
            "archive original unchanged; derive new package correspondence "
            "documents without replacing it",
            "SHA-256 + package correspondence audit",
        )
    if suffix in {".pdf", ".jsonl", ".out"} or Path(source).name == "x":
        return (
            "move-byte-identical" if source != dest else "unchanged",
            "bytes must remain identical",
            "SHA-256",
        )
    if suffix in {".md", ".py", ".lean", ".yml", ".toml", ".json"}:
        if source == dest:
            action = "unchanged"
        elif dest.startswith("archive/") and suffix != ".md":
            action = "archive-byte-identical"
        else:
            action = "move-path-edits-only"
        return (
            action,
            "preserve substantive content; edits limited to paths, imports, "
            "navigation, or explicit historical labeling",
            "content diff audit + relevant link/import/build gate",
        )
    return (
        "move-byte-identical" if source != dest else "unchanged",
        "bytes must remain identical",
        "SHA-256",
    )


def write_manifest(
    entries: list[tuple[str, str, str]], status: str = "planned"
) -> None:
    fields = [
        "source_path",
        "source_mode",
        "source_git_blob",
        "source_sha256",
        "source_size",
        "classification",
        "destination_path",
        "action",
        "content_policy",
        "verification_gate",
        "status",
    ]
    rows = []
    for mode, blob, source in entries:
        data = git("cat-file", "blob", blob, text=False)
        assert isinstance(data, bytes)
        dest = destination(source)
        action, content_policy, gate = policy(source, dest)
        rows.append(
            {
                "source_path": source,
                "source_mode": mode,
                "source_git_blob": blob,
                "source_sha256": hashlib.sha256(data).hexdigest(),
                "source_size": str(len(data)),
                "classification": classification(source, dest),
                "destination_path": dest,
                "action": action,
                "content_policy": content_policy,
                "verification_gate": gate,
                "status": status,
            }
        )
    output = ROOT / "migration-manifest.tsv"
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle, fields, delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def write_markdown_links(entries: list[tuple[str, str, str]]) -> None:
    output = ROOT / "migration-markdown-links.tsv"
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["source_path", "line", "target", "kind"])
        for _, blob, source in entries:
            if not source.endswith(".md"):
                continue
            data = git("cat-file", "blob", blob, text=False)
            assert isinstance(data, bytes)
            text = data.decode("utf-8")
            for line_number, line in enumerate(text.splitlines(), 1):
                for match in LINK_RE.finditer(line):
                    raw = match.group(1).strip()
                    if raw.startswith("<") and raw.endswith(">"):
                        raw = raw[1:-1]
                    target = raw.split(maxsplit=1)[0]
                    if target.startswith(("http://", "https://", "mailto:", "#")):
                        kind = "external-or-anchor"
                    else:
                        kind = "local"
                    writer.writerow([source, line_number, target, kind])


def imported_modules(text: str) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    try:
        tree = ast.parse(text)
    except SyntaxError:
        tree = None
    if tree is not None:
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                found.extend(("import", alias.name) for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                prefix = "." * node.level
                found.append(("from", prefix + (node.module or "")))
        return found
    for line in text.splitlines():
        match = re.match(r"\s*from\s+([A-Za-z0-9_.]+)\s+import\b", line)
        if match:
            found.append(("from-regex", match.group(1)))
            continue
        match = re.match(r"\s*import\s+([A-Za-z0-9_., ]+)", line)
        if match:
            for module in match.group(1).split(","):
                found.append(("import-regex", module.strip().split()[0]))
    return found


def write_python_imports(entries: list[tuple[str, str, str]]) -> None:
    py_paths = [path for _, _, path in entries if path.endswith(".py")]
    by_stem: dict[str, list[str]] = {}
    for path in py_paths:
        by_stem.setdefault(Path(path).stem, []).append(path)
    output = ROOT / "migration-python-imports.tsv"
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(
            ["source_path", "import_kind", "module", "scope", "candidates"]
        )
        for _, blob, source in entries:
            if not source.endswith(".py"):
                continue
            data = git("cat-file", "blob", blob, text=False)
            assert isinstance(data, bytes)
            for kind, module in imported_modules(data.decode("utf-8")):
                stem = module.lstrip(".").split(".")[0]
                candidates = by_stem.get(stem, [])
                scope = "local" if candidates else "external-or-stdlib"
                writer.writerow(
                    [source, kind, module, scope, ",".join(candidates)]
                )


def write_lean_imports(entries: list[tuple[str, str, str]]) -> None:
    output = ROOT / "migration-lean-imports.tsv"
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["source_path", "line", "module"])
        for _, blob, source in entries:
            if not source.endswith(".lean"):
                continue
            data = git("cat-file", "blob", blob, text=False)
            assert isinstance(data, bytes)
            text = data.decode("utf-8")
            for line_number, line in enumerate(text.splitlines(), 1):
                match = re.match(r"\s*import\s+(\S+)", line)
                if match:
                    writer.writerow([source, line_number, match.group(1)])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--status",
        choices=("planned", "verified"),
        default="planned",
        help="status written to every manifest row",
    )
    args = parser.parse_args()
    entries = baseline_entries()
    if len(entries) != 327:
        raise SystemExit(f"expected 327 baseline paths, found {len(entries)}")
    destinations = [destination(path) for _, _, path in entries]
    duplicates = sorted({path for path in destinations if destinations.count(path) > 1})
    if duplicates:
        raise SystemExit(f"duplicate destinations: {duplicates}")
    write_manifest(entries, status=args.status)
    write_markdown_links(entries)
    write_python_imports(entries)
    write_lean_imports(entries)
    print(f"wrote manifest and dependency inventories for {len(entries)} paths")


if __name__ == "__main__":
    main()
