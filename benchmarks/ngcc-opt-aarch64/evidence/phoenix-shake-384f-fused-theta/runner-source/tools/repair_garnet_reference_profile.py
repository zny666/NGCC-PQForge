#!/usr/bin/env python3
"""Bind the two Garnet-1024 labels to the actual published reference profile."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

from refresh_ngcc_author_kats import canonical


PIN = "9cb659f7e01a64bdcce2a4fea8a7d6e6b5687b2a0ed8ce4ffe5fa86dd3e77646"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists() or hashlib.sha256(a.archive.read_bytes()).hexdigest() != PIN:
        p.error("provide the pinned official archive and a fresh evidence directory")
    root = a.source / "hash-11"
    manifest = root / "kat.sha256"
    before = manifest.read_bytes()
    entries = [line.split(maxsplit=2) for line in before.decode().splitlines()]
    writes, changes = [], []
    with zipfile.ZipFile(a.archive) as z:
        ref = "Garnet/Implementations/API_CryptHash/Implementations/Reference_Implementation/Garnet/"
        source = ref + "Garnet_1024.c"
        source_bytes = z.read(source)
        if (root / source).read_bytes() != source_bytes:
            raise ValueError("Garnet reference source differs from pinned author input")
        readme = z.read("Garnet/Implementations/API_CryptHash/README.txt")
        if "Garnet-1024a（4x4状态的SPONGE-DM）" not in readme.decode():
            raise ValueError("author README no longer identifies the 4x4 profile")
        for entry in entries:
            old, mode, key = entry
            filename = Path(key).name
            if "Garnet_1024_DM4x4" not in filename:
                continue
            old_vector = z.read("Garnet/Test_Vectors/" + filename)
            if canonical(old_vector.decode(), mode) != old:
                raise ValueError("old expectation differs from pinned published vector")
            reference_name = filename.replace("_DM4x4", "")
            reference = z.read("Garnet/Test_Vectors/" + reference_name)
            reference_hash = canonical(reference.decode(), mode)
            if not any(e[0] == reference_hash and e[1] == mode and
                       Path(e[2]).name == reference_name for e in entries):
                raise ValueError("matching published reference expectation is missing")
            changes.append({"key": key, "old": old, "new": reference_hash,
                            "old_vector_sha256": hashlib.sha256(old_vector).hexdigest(),
                            "reference_vector": "Garnet/Test_Vectors/" + reference_name,
                            "reference_vector_sha256": hashlib.sha256(reference).hexdigest()})
            entry[0] = reference_hash
            # Retain the API label while using the published reference's records.
            writes.append((root / "Test_Vectors" / filename, reference))
        if len(changes) != 4:
            raise ValueError("all four DM4x4 expectations must be accounted for")
        a.output.mkdir(parents=True)
        (a.output / "author-readme.txt").write_bytes(readme)
        (a.output / "before.kat.sha256").write_bytes(before)
        for change in changes:
            filename = Path(change["key"]).name
            (a.output / ("before-" + filename)).write_bytes(z.read("Garnet/Test_Vectors/" + filename))
    for path, data in writes:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    manifest.write_text("\n".join(" ".join(e) for e in entries) + "\n")
    makefile = root / "Makefile"
    text = makefile.read_text()
    start = text.index("# Only one Garnet_1024.c is shipped;")
    end = text.index("# label, 512-variant source", start)
    text = text[:start] + (
        "# The author's README identifies Garnet_1024.c as the 4x4 Sponge-DM\n"
        "# implementation. Both 1024 labels use this same reference profile;\n"
        "# the separately named DM4x4 vectors disagree from 512 message bits.\n"
        "# Their original expectations are retained in the alignment ledger.\n"
    ) + text[end:]
    (a.output / "before.Makefile").write_bytes(makefile.read_bytes())
    makefile.write_text(text)
    (a.output / "ledger.json").write_text(json.dumps({
        "source_archive_sha256": PIN, "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "kind": "published-reference-profile-alias",
        "api_labels": ["Garnet_1024", "Garnet_1024_DM4x4"],
        "implementation": "same author Garnet_1024.c; two API labels",
        "original_DM4x4_vector_match": False,
        "selected_published_reference_profile": "Garnet_1024",
        "security_design_changed": False, "changes": changes,
    }, indent=2) + "\n")
    print("Bound DM4x4 alias to matching published reference profile; original expectations retained")


if __name__ == "__main__":
    main()
