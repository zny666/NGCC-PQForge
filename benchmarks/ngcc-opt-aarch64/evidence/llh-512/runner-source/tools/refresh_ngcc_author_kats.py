#!/usr/bin/env python3
"""Refresh only manifest entries backed by separately downloaded author KATs."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil


def canonical(text, mode):
    nolen, _, limit = mode.partition(":")
    count, lines = 0, []
    for line in text.split("\n"):
        line = line.rstrip("\r \t")
        if not line:
            continue
        if line.startswith("Count = "):
            count += 1
            if limit and count > int(limit):
                break
        key = line.split("=", 1)[0].rstrip()
        if nolen == "nolen" and key.endswith("_Len"):
            continue
        lines.append(line + "\n")
    return hashlib.sha256("".join(lines).encode()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--only", nargs="+", required=True)
    p.add_argument("--ledger", type=Path, required=True)
    p.add_argument("--vectors", type=Path, help="Receipt file from fetch_ngcc_author_vectors.py")
    a = p.parse_args()
    if a.vectors:
        for record in json.loads(a.vectors.read_text()):
            path = Path(record["path"])
            if record["id"] not in a.only or "Optimized_Implementation" in path.parts or "_OPT." in path.name:
                continue
            if hashlib.sha256(path.read_bytes()).hexdigest() != record["sha256"]:
                p.error("downloaded author vector hash mismatch")
            dest = a.source / record["id"] / "Test_Vectors" / path.name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, dest)
    records = []
    for identity in a.only:
        directory = a.source / identity
        candidates = [path for path in directory.rglob("*.txt") if "Test_Vectors" in path.parts]
        manifest = directory / "kat.sha256"
        lines = []
        for line in manifest.read_text().splitlines():
            old, mode, key = line.split(maxsplit=2)
            filename = Path(key).name
            matches = [path for path in candidates if path.name == filename]
            if len(matches) == 1:
                data = matches[0].read_bytes()
                new = canonical(data.decode(), mode)
                records.append({"id": identity, "key": key, "old": old, "new": new,
                                "reference_path": str(matches[0]),
                                "reference_sha256": hashlib.sha256(data).hexdigest()})
                lines.append(f"{new} {mode} {key}")
            else:
                lines.append(line)
        manifest.write_text("\n".join(lines) + "\n")
    a.ledger.write_text(json.dumps(records, indent=2) + "\n")
    print(f"Refreshed {len(records)} entries from author KAT files")


if __name__ == "__main__":
    main()
