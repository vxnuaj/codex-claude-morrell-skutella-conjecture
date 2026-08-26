#!/usr/bin/env python3
"""Validate the target-rooted k=3 dependency graph.

This checker intentionally treats docs/deps.json as the live proof graph,
not as a repository-wide theorem inventory.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GRAPH = ROOT / "docs" / "deps.json"
REVIEW = ROOT / "REVIEW.md"

ARCHIVE_HASHES = {
    ROOT / "audits" / "all-results" / "REVIEW-ALL.md":
        "76099d78167937b1049cc18153960d71a96e08923c1012a4b3a3b79c14203fe3",
    ROOT / "audits" / "all-results" / "deps-all-results.json":
        "9344fdfdec4cbd85b3196f4e42611097ec8154ee34b6e895b884998fda1f0a5f",
    ROOT / "audits" / "all-results" / "DEPENDENCIES-ALL.md":
        "e6a5c35798c2ba2d349eea5b2eca28573182d6d6b28cb9c41817c00fac677322",
    ROOT / "audits" / "all-results" / "STATUS-before-live-closure-2026-07-25.md":
        "646e75123b427916e2ec12948f468590c67133fd18fb8c0e78664b459e8ef5c7",
    ROOT / "archive" / "old-roadmaps" / "ROADMAP-before-live-closure-2026-07-25.md":
        "971a4bf8450e0cc426d0a991304b302281070179c3c6fe75f870b97495a148eb",
}


def fail(message: str) -> None:
    raise SystemExit(f"ERROR: {message}")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    data = json.loads(GRAPH.read_text(encoding="utf-8"))
    nodes = data.get("nodes")
    edges = data.get("edges")
    groups = data.get("dependency_groups")
    root = data.get("meta", {}).get("root")

    if not isinstance(nodes, dict) or not nodes:
        fail("nodes must be a nonempty object")
    if root not in nodes:
        fail(f"declared root {root!r} is not a node")
    if not isinstance(edges, list) or not isinstance(groups, list):
        fail("edges and dependency_groups must be arrays")

    node_ids = set(nodes)
    edge_pairs: list[tuple[str, str]] = []
    for index, edge in enumerate(edges):
        if not (
            isinstance(edge, list)
            and len(edge) == 2
            and all(isinstance(item, str) for item in edge)
        ):
            fail(f"edge {index} is not a two-string pair")
        source, target = edge
        if source not in nodes or target not in nodes:
            fail(f"edge has missing endpoint: {source!r} -> {target!r}")
        edge_pairs.append((source, target))

    edge_set = set(edge_pairs)
    if len(edge_set) != len(edge_pairs):
        fail("duplicate dependency edge")

    group_targets: set[str] = set()
    group_pairs: set[tuple[str, str]] = set()
    for group in groups:
        target = group.get("target")
        requires = group.get("requires")
        if target not in nodes:
            fail(f"dependency group target {target!r} is missing")
        if target in group_targets:
            fail(f"duplicate dependency group for {target}")
        group_targets.add(target)
        if group.get("kind") != "all":
            fail(f"unsupported live group kind for {target}: {group.get('kind')!r}")
        if not isinstance(requires, list) or not requires:
            fail(f"dependency group for {target} has no requirements")
        if len(set(requires)) != len(requires):
            fail(f"dependency group for {target} repeats a requirement")
        for dependency in requires:
            if dependency not in nodes:
                fail(f"group {target} has missing dependency {dependency}")
            group_pairs.add((target, dependency))

    if edge_set != group_pairs:
        only_edges = sorted(edge_set - group_pairs)
        only_groups = sorted(group_pairs - edge_set)
        fail(
            "edge/group mismatch: "
            f"edges-only={only_edges!r}, groups-only={only_groups!r}"
        )

    adjacency = {node_id: [] for node_id in node_ids}
    for source, target in edge_pairs:
        adjacency[source].append(target)

    colors: dict[str, int] = {}
    stack: list[str] = []

    def visit(node_id: str) -> None:
        colors[node_id] = 1
        stack.append(node_id)
        for dependency in adjacency[node_id]:
            if colors.get(dependency) == 1:
                cycle_start = stack.index(dependency)
                fail("cycle: " + " -> ".join(stack[cycle_start:] + [dependency]))
            if colors.get(dependency, 0) == 0:
                visit(dependency)
        stack.pop()
        colors[node_id] = 2

    visit(root)
    reachable = {node_id for node_id, color in colors.items() if color == 2}
    orphans = sorted(node_ids - reachable)
    if orphans:
        fail(f"nodes outside the root closure: {orphans}")

    depth_cache: dict[str, int] = {}

    def depth(node_id: str) -> int:
        if node_id not in depth_cache:
            children = adjacency[node_id]
            depth_cache[node_id] = (
                0 if not children else 1 + max(depth(child) for child in children)
            )
        return depth_cache[node_id]

    forbidden_statuses = {"false", "obsolete", "computationally-supported"}
    for node_id, node in nodes.items():
        if node.get("status") in forbidden_statuses:
            fail(f"non-live status entered graph: {node_id}={node.get('status')}")
        if re.fullmatch(r"H\d\d", node_id):
            fail(f"historical Stage 4 node entered graph: {node_id}")
        for field in ("markdown", "lean"):
            relative = node.get(field)
            if relative is not None and not (ROOT / relative).is_file():
                fail(f"{node_id} references missing {field} file: {relative}")

    review_text = REVIEW.read_text(encoding="utf-8")
    review_lines = review_text.splitlines()
    missing_review_ids = []
    for node_id in sorted(node_ids):
        pattern = rf"(?<![A-Za-z0-9]){re.escape(node_id)}(?![A-Za-z0-9])"
        if re.search(pattern, review_text) is None:
            missing_review_ids.append(node_id)
        checklist_lines = [
            line for line in review_lines if f"**{node_id}**" in line
        ]
        if len(checklist_lines) != 1:
            fail(
                f"{node_id} must have exactly one bold checklist row; "
                f"found {len(checklist_lines)}"
            )
        if "[x] S" not in checklist_lines[0]:
            fail(f"{node_id} checklist row has no completed statement gate")
    if missing_review_ids:
        fail(f"graph IDs absent from REVIEW.md: {missing_review_ids}")

    for path, expected in ARCHIVE_HASHES.items():
        if not path.is_file():
            fail(f"missing comprehensive archive snapshot: {path.relative_to(ROOT)}")
        actual = sha256(path)
        if actual != expected:
            fail(
                f"archive snapshot changed: {path.relative_to(ROOT)} "
                f"expected {expected}, got {actual}"
            )

    print(
        "Live dependency graph PASS: "
        f"{len(nodes)} nodes, {len(edges)} edges, "
        f"root={root}, maximum depth={depth(root)}, "
        "all nodes reachable, acyclic, archive hashes intact."
    )


if __name__ == "__main__":
    main()
