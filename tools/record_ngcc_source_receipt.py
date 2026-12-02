#!/usr/bin/env python3
"""Refresh final source hashes from a prior receipt and additional repair ledgers."""
import argparse
import hashlib
import json
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--previous", type=Path, required=True)
    p.add_argument("--ledgers", nargs="+", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    root = a.source.resolve()
    previous = json.loads(a.previous.read_text())
    paths = {r["path"] for r in previous["files"]}
    directories = set()
    for ledger in a.ledgers:
        data = json.loads(ledger.read_text())
        for row in (data if isinstance(data, list) else data.get("changes", [])):
            if "path" not in row:
                if "id" in row and "key" in row:
                    paths.add(f"{row['id']}/kat.sha256")
                continue
            paths.add(row["path"])
            directories.add((root / row["path"]).parent)
    scanned = []
    for directory in sorted(directories, key=lambda path: (len(path.parts), str(path))):
        if any(directory.is_relative_to(parent) for parent in scanned):
            continue
        for path in directory.rglob("*"):
            if path.is_file() and path.suffix in (".c", ".h"):
                paths.add(str(path.relative_to(root)))
        scanned.append(directory)
    records = []
    for name in sorted(paths):
        path = (root / name).resolve()
        if not path.is_relative_to(root):
            raise ValueError("source receipt path escapes the pinned source tree")
        records.append({"path": name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps({"harness_commit": previous["harness_commit"],
                                   "files": records}, indent=2) + "\n")
    print(f"Recorded {len(records)} final source files")


if __name__ == "__main__":
    main()
