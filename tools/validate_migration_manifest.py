#!/usr/bin/env python3
"""Validate baseline coverage and, optionally, migrated destinations."""

from __future__ import annotations

import argparse
import csv
import hashlib
import subprocess
from pathlib import Path


BASELINE = "a816c84"
ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "migration-manifest.tsv"
FIELDS = [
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
ALLOWED_ACTIONS = {
    "unchanged",
    "move-byte-identical",
    "move-path-edits-only",
    "archive-byte-identical",
    "split-original-archived",
}


def git(*args: str, text: bool = True) -> str | bytes:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=text)


def baseline() -> dict[str, tuple[str, str, bytes]]:
    raw = git("ls-tree", "-r", "-z", BASELINE, text=False)
    assert isinstance(raw, bytes)
    result: dict[str, tuple[str, str, bytes]] = {}
    for record in raw.split(b"\0"):
        if not record:
            continue
        metadata, path_raw = record.split(b"\t", 1)
        mode, obj_type, blob = metadata.decode().split()
        if obj_type != "blob":
            raise AssertionError((obj_type, path_raw))
        data = git("cat-file", "blob", blob, text=False)
        assert isinstance(data, bytes)
        result[path_raw.decode()] = (mode, blob, data)
    return result


def load_rows() -> list[dict[str, str]]:
    with MANIFEST.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if reader.fieldnames != FIELDS:
            raise SystemExit(
                f"manifest fields differ:\nexpected {FIELDS}\nactual {reader.fieldnames}"
            )
        return list(reader)


def validate_baseline(rows: list[dict[str, str]]) -> None:
    objects = baseline()
    if len(objects) != 327:
        raise SystemExit(f"baseline count is {len(objects)}, expected 327")
    if len(rows) != 327:
        raise SystemExit(f"manifest count is {len(rows)}, expected 327")
    sources = [row["source_path"] for row in rows]
    destinations = [row["destination_path"] for row in rows]
    if len(set(sources)) != len(sources):
        raise SystemExit("manifest has duplicate source paths")
    if len(set(destinations)) != len(destinations):
        raise SystemExit("manifest has duplicate destination paths")
    missing = sorted(set(objects) - set(sources))
    extra = sorted(set(sources) - set(objects))
    if missing or extra:
        raise SystemExit(f"source mismatch: missing={missing}, extra={extra}")
    for row in rows:
        source = row["source_path"]
        mode, blob, data = objects[source]
        digest = hashlib.sha256(data).hexdigest()
        if row["source_mode"] != mode:
            raise SystemExit(f"mode mismatch: {source}")
        if row["source_git_blob"] != blob:
            raise SystemExit(f"blob mismatch: {source}")
        if row["source_sha256"] != digest:
            raise SystemExit(f"SHA-256 mismatch: {source}")
        if row["source_size"] != str(len(data)):
            raise SystemExit(f"size mismatch: {source}")
        if row["action"] not in ALLOWED_ACTIONS:
            raise SystemExit(f"invalid action for {source}: {row['action']}")
        dest = Path(row["destination_path"])
        if dest.is_absolute() or ".." in dest.parts:
            raise SystemExit(f"unsafe destination: {dest}")
        if not row["classification"] or not row["content_policy"]:
            raise SystemExit(f"incomplete classification: {source}")


def file_digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_destinations(rows: list[dict[str, str]]) -> None:
    missing = []
    hash_failures = []
    for row in rows:
        destination = ROOT / row["destination_path"]
        if not destination.is_file() and not destination.is_symlink():
            missing.append(row["destination_path"])
            continue
        if row["action"] in {
            "unchanged",
            "move-byte-identical",
            "archive-byte-identical",
        }:
            if destination.is_symlink():
                digest = hashlib.sha256(
                    destination.readlink().as_posix().encode()
                ).hexdigest()
            else:
                digest = file_digest(destination)
            if digest != row["source_sha256"]:
                hash_failures.append(row["destination_path"])
    if missing:
        raise SystemExit(f"missing destinations ({len(missing)}): {missing[:20]}")
    if hash_failures:
        raise SystemExit(
            f"byte-preservation failures ({len(hash_failures)}): "
            f"{hash_failures[:20]}"
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--destinations",
        action="store_true",
        help="also require all planned destination paths",
    )
    args = parser.parse_args()
    rows = load_rows()
    validate_baseline(rows)
    if args.destinations:
        validate_destinations(rows)
    print(
        f"manifest valid: {len(rows)} baseline paths, unique sources and destinations"
        + ("; destinations present" if args.destinations else "")
    )


if __name__ == "__main__":
    main()
