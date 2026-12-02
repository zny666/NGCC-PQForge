#!/usr/bin/env python3
"""Bind QUBE reference modules to their pinned published reference KATs."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

from refresh_ngcc_author_kats import canonical


PIN = "f5eedd8a4bf786cd5a56a21f2c7ad5cf3307939a1bf0aeca5041920067880396"
LEVELS = (128, 192, 256, 384, 512)
EXPECTED = (
    "d20b25b8aa925c2b6204d70bb666cf48a12cd3b416c4d9f16bf93fd7eccf41a1",
    "e4da6201e84a908774a96bf59991dfbf276a7a1357a045f1255471b9b436c8ac",
    "045d07249b7c0065c0e0bc7f46943f19727545be1ca2c4811eac23c710f2e892",
    "a3b0b7e9265a78413ba0b6d8751ff7fe99172a995bb3970ca78e2ad550807255",
    "7301fce13ab68a72b59101ca0e2702186effc8a9ab07cf77621002af844ddc67",
)
URL = ("https://www.niccs.org.cn/niccs/Proposal/Public-Key%20Cryptographic%20"
       "Algorithms/Round%201%20candidates/QUBE.zip")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh vector receipt directory")
    if sha(a.archive.read_bytes()) != PIN:
        p.error("official archive differs from the inspected source pin")
    candidate = a.source / "kem-33"
    manifest = candidate / "kat.sha256"
    before = manifest.read_bytes()
    previous = [line.split(maxsplit=2) for line in before.decode().splitlines()]
    makefile = candidate / "Makefile"
    recipe = makefile.read_text()
    start = recipe.find("# RESULT NOTE (candidate side):")
    end = recipe.find("QUBE_SRCS :=")
    if start < 0 or end <= start:
        raise ValueError("reference recipe differs from inspected KAT binding")
    changes, pending, source_files = [], [], []
    with zipfile.ZipFile(a.archive) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)):
            raise ValueError("archive entries must be unique")
        for level, expected in zip(LEVELS, EXPECTED):
            root = f"Implementations/Reference_Implementation/qube-{level}/"
            files = [n for n in names if n.startswith(root) and n.endswith((".c", ".h"))]
            if len(files) != 36:
                raise ValueError("unexpected reference source coverage")
            for name in files:
                data = archive.read(name)
                if (candidate / name).read_bytes() != data:
                    raise ValueError(f"reference source differs from official archive: {name}")
                source_files.append({"path": name, "sha256": sha(data)})
            filename = f"KAT_KEM_qube_{level}.txt"
            name = root + "KAT/" + filename
            data = archive.read(name)
            checksum = archive.read(root + "KAT/SHA256SUMS").decode().split()
            if checksum != [sha(data), filename]:
                raise ValueError("published checksum differs from vector")
            text = data.decode()
            if re.findall(r"(?m)^Count = (\d+)[ \t\r]*$", text) != list(map(str, range(10))):
                raise ValueError("published vector must contain ten ordered records")
            digest = canonical(text, "strict")
            if digest != expected:
                raise ValueError("published canonical digest differs from inspection")
            key = f"qube-{level}/{filename}"
            old = [row[0] for row in previous if row[2] == key]
            if len(old) != (0 if level == 192 else 1):
                raise ValueError("prior manifest coverage differs from inspection")
            changes.append({
                "id": "kem-33", "instance": f"qube_{level}", "key": key,
                "old": old[0] if old else None, "new": digest,
                "published_vector": True, "archive_entry": name,
                "vector_sha256": sha(data), "source_url": URL,
            })
            pending.append((candidate / "Test_Vectors" / filename, data))
    a.output.mkdir(parents=True)
    (a.output / "before.kat.sha256").write_bytes(before)
    for index, (target, data) in enumerate(pending):
        if target.exists():
            (a.output / f"before-vector-{index}.txt").write_bytes(target.read_bytes())
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    manifest.write_text("".join(f"{row['new']} strict {row['key']}\n" for row in changes))
    recipe = recipe[:start] + (
        "# KAT binding: all five profiles use the official archive's\n"
        "# Reference_Implementation/qube-*/KAT vectors. The prior top-level\n"
        "# vectors belong to a different implementation profile.\n"
    ) + recipe[end:]
    recipe = recipe.replace(
        "NOTE: submitted QUBE reference/tree KATs differ from top-level Test_Vectors; "
        "expect 4 MISMATCH and 1 NOKAT (see README.md)",
        "NOTE: QUBE reference modules use all five official reference-tree KATs (see README.md)")
    makefile.write_text(recipe)
    (candidate / "README.md").write_text(
        "# QUBE reference KAT binding\n\n"
        "All five reference profiles use the official archive's "
        "`Reference_Implementation/qube-*/KAT/` vectors, each with ten records "
        "and an author SHA256SUMS file. All 180 reference C/header files match "
        "that archive exactly.\n\n"
        f"Official archive SHA-256: `{PIN}`.\n\n"
        "The original top-level vectors belong to a different implementation "
        "profile. The binding ledger archives their prior expectations and "
        "records the five published reference vector hashes.\n")
    (a.output / "ledger.json").write_text(json.dumps({
        "basis": "Official published reference vectors for unchanged reference implementation",
        "source_archive_sha256": PIN, "changes": changes,
        "unchanged_reference_source_files": source_files,
        "top_level_optimized_vector_scope": "Different implementation profile; archived separately",
    }, indent=2) + "\n")
    print("Bound five QUBE reference profiles to official reference vectors; 180 source files unchanged")


if __name__ == "__main__":
    main()
