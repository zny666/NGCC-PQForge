#!/usr/bin/env python3
"""Define zero-bit rotations in all six pinned MoFang reference instances."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile


PIN = "dfdd7dd54361fb09e6d0bc47ae6245a9f992f284c56b04ff55d528e2339c9acc"
OLD = "return (x << shift) | (x >> (64 - shift));"
NEW = """unsigned int amount = (unsigned int)shift & 63U;
    return (x << amount) | (x >> ((64U - amount) & 63U));"""


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists() or hashlib.sha256(a.archive.read_bytes()).hexdigest() != PIN:
        p.error("provide the pinned official archive and a fresh evidence directory")
    pending = []
    with zipfile.ZipFile(a.archive) as archive:
        for instance in ("MoFang-256", "MoFang-512", "MoFang-768", "MoFang-1024",
                         "MoFang-256-XOF", "MoFang-768-XOF"):
            name = f"MoFang/Implementations/Reference_Implementation/{instance}/CryptHash_AlgorithmInstance.c"
            data = archive.read(name)
            path = a.source / "hash-19" / name
            if path.read_bytes() != data or data.decode().count(OLD) != 1:
                raise ValueError("reference source differs from official input")
            repaired = data.decode().replace(OLD, NEW).encode()
            pending.append((path, data, repaired, instance))
    a.output.mkdir(parents=True)
    changes = []
    for path, before, after, instance in pending:
        (a.output / (instance + ".before.c")).write_bytes(before)
        path.write_bytes(after)
        changes.append({"id": "hash-19", "instance": instance,
                        "file": str(path.relative_to(a.source / "hash-19")),
                        "before_sha256": hashlib.sha256(before).hexdigest(),
                        "after_sha256": hashlib.sha256(after).hexdigest()})
    (a.output / "ledger.json").write_text(json.dumps({
        "source_archive_sha256": PIN, "kind": "defined-zero-rotation",
        "published_expectations_changed": False, "changes": changes,
    }, indent=2) + "\n")
    print("Defined rotations in all six untouched official MoFang inputs")


if __name__ == "__main__":
    main()
