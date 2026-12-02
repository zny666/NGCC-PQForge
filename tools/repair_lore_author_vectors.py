#!/usr/bin/env python3
"""Align revised Lore SM3 L1/L2 expectations with separately published vectors."""
import argparse
import hashlib
import json
from pathlib import Path

from refresh_ngcc_author_kats import canonical


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--vectors", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh repair receipt directory")
    receipts = json.loads(a.vectors.read_text())
    manifest = a.source / "kem-19/kat.sha256"
    before = manifest.read_bytes()
    pending, lines = [], []
    for line in before.decode().splitlines():
        old, mode, key = line.split(maxsplit=2)
        level = next((n for n in (1, 2)
                      if key == f"Lore-SM3-L{n}/KAT_KEM_Lore-L{n}.txt"), None)
        if level is None:
            lines.append(line)
            continue
        matches = [r for r in receipts if r["id"] == "kem-19" and
                   Path(r["path"]).name == f"KAT_KEM_Lore-SM3-L{level}.txt"]
        if len(matches) != 1:
            raise ValueError("expected one separately published vector per revised level")
        row = matches[0]
        path = Path(row["path"])
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != row["sha256"]:
            raise ValueError("author vector differs from download receipt")
        new = canonical(data.decode(), mode)
        target = (a.source / "kem-19/Implementations and Test_Vectors/Test_Vectors"
                  / f"Lore-SM3/KAT_KEM_Lore-L{level}.txt")
        if not target.resolve().is_relative_to((a.source / "kem-19").resolve()):
            raise ValueError("manifest vector path escapes candidate directory")
        pending.append((target, data, {"key": key, "old": old, "new": new,
                                      "source_url": row["source_url"],
                                      "author_vector_sha256": row["sha256"],
                                      "reference_previously_present": target.exists()}))
        lines.append(f"{new} {mode} {key}")
    if len(pending) != 2:
        raise ValueError("manifest must contain exactly the two revised Lore SM3 levels")
    a.output.mkdir(parents=True)
    (a.output / "before.kat.sha256").write_bytes(before)
    for index, (path, data, _) in enumerate(pending):
        if path.exists():
            (a.output / f"before-vector-{index}.txt").write_bytes(path.read_bytes())
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    manifest.write_text("\n".join(lines) + "\n")
    (a.output / "ledger.json").write_text(json.dumps({
        "basis": "independently downloaded pinned author release",
        "changes": [row for _, _, row in pending]}, indent=2) + "\n")
    print("Aligned two revised Lore SM3 parameters with published author vectors")


if __name__ == "__main__":
    main()
