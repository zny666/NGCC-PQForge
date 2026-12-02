#!/usr/bin/env python3
"""Align TRIKE-5/7/9 with independently published v1.6 author vectors."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

from refresh_ngcc_author_kats import canonical


PIN = "c802ddd1158a36f8de126f91fc8e13cc9f56c59aeeaff6fa65b3ab5a8a4b0bc3"
EXPECTED = {
    5: ("e6839c88add34fbd18f1004e40bfd91fe04e97e085681ff4a2a9f1c8145525dc",
        "cecefff7dcaf4973df5a69ff2ccca69eba3bc8c928e30c82dccacc9edb4ad12c"),
    7: ("edef3cf90ca260283f52a773b251d136d110366cc8c2c09144fa0135f3b36ab1",
        "af53dff0e81bea17d07c355c9c3773bd51fb991d49d20395f54a22e42a307f6b"),
    9: ("3269e31846f7609ca7a5d53f39be7392942ff8bc231df5bcbcb8f7c805a07b2a",
        "90f1377588ee479d3db48e85eb2878245f3ccb372c1adc851e41f42de4b922e5"),
}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh published-vector receipt directory")
    if hashlib.sha256(a.archive.read_bytes()).hexdigest() != PIN:
        p.error("author vector archive differs from the inspected v1.6 release")
    manifest = a.source / "kem-36/kat.sha256"
    before = manifest.read_bytes()
    entries = [line.split(maxsplit=2) for line in before.decode().splitlines()]
    pending, changes = [], []
    with zipfile.ZipFile(a.archive) as archive:
        for level, (old, expected) in EXPECTED.items():
            instance = f"TRIKE-{level}"
            name = f"KAT_KEM_{instance}.txt"
            if archive.namelist().count(name) != 1:
                raise ValueError("author archive must contain one vector per selected instance")
            data = archive.read(name)
            text = data.decode()
            if re.findall(r"(?m)^Count = (\d+)[ \t\r]*$", text) != list(map(str, range(10))):
                raise ValueError("author vector must contain exactly ten ordered records")
            matches = [entry for entry in entries if Path(entry[2]).name == name]
            if len(matches) != 1 or matches[0][0] != old:
                raise ValueError("manifest differs from the inspected prior TRIKE version")
            entry = matches[0]
            digest = canonical(text, entry[1])
            if digest != expected:
                raise ValueError("published vector canonical digest differs from inspection")
            entry[0] = digest
            pending.append((a.source / "kem-36/Test_Vectors" / name, data))
            changes.append({
                "id": "kem-36", "instance": instance, "key": entry[2],
                "old": old, "new": digest, "published_vector": True,
                "vector_sha256": hashlib.sha256(data).hexdigest(),
                "source_url": "https://pqc-trike.info/downloads/trike-test-vectors-iccs-v1.6.zip",
            })
    a.output.mkdir(parents=True)
    (a.output / "before.kat.sha256").write_bytes(before)
    for index, (target, data) in enumerate(pending):
        if target.exists():
            (a.output / f"before-vector-{index}.txt").write_bytes(target.read_bytes())
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    manifest.write_text("\n".join(" ".join(entry) for entry in entries) + "\n")
    (a.output / "ledger.json").write_text(json.dumps({
        "basis": "independently downloaded published author v1.6 vectors",
        "source_archive_sha256": PIN, "changes": changes,
        "unchanged_profiles": ["TRIKE-2"],
    }, indent=2) + "\n")
    print("Aligned three TRIKE profiles with published v1.6 vectors; TRIKE-2 unchanged")


if __name__ == "__main__":
    main()
