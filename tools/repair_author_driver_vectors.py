#!/usr/bin/env python3
"""Import independently generated author-driver goldens with explicit provenance."""
import argparse
import hashlib
import json
from pathlib import Path

from check_ngcc_signature_vectors import records
from refresh_ngcc_author_kats import canonical


PINS = {
    "sign-02": ("78c81637e99c33485167a9545ffa28e3ecb928a08c38a3e93bedaf8b3c7c4be9",
                {"BiT-128", "BiT-256", "BiT-512"}),
    "kem-22": ("5e0760538bb4e0d3f9bdcb271f8c3b407f3d465696785e7f6fbcc1ee35f97fcb",
               {"Mithril-256"}),
    "sign-26": ("98b7e4ffddfe31b5fb0f448345b49228c8d8a7c87078688ba1656b28631448c5",
                {"SQIsign2D-lvl3"}),
    "sign-10": ("b3de38fcc2d92ce83290d17cb250dde61f95d3326a49ada36fad3c578f2fc509",
                {"Facto-DSA-512"}),
}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--receipts", nargs="+", type=Path, required=True)
    p.add_argument("--id", choices=tuple(PINS), required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh driver-golden receipt directory")
    archive_hash, expected_instances = PINS[a.id]
    inputs = []
    for path in a.receipts:
        row = json.loads(path.read_text())
        inputs.extend(row if isinstance(row, list) else [row])
    selected = [row for row in inputs if row["id"] == a.id]
    if a.id == "sign-10":
        if ({row["instance"] for row in selected} !=
                {"Facto-DSA-128", "Facto-DSA-256", "Facto-DSA-512"} or
                len(selected) != 3 or any(
                    not row.get("matches_published_vector") for row in selected
                    if row["instance"] != "Facto-DSA-512")):
            p.error("Facto receipt must include successful published-profile cross-checks")
        selected = [row for row in selected if row["instance"] in expected_instances]
    if {row["instance"] for row in selected} != expected_instances or len(selected) != len(expected_instances):
        p.error("receipts must cover every selected parameter exactly once")
    manifest = a.source / a.id / "kat.sha256"
    before = manifest.read_bytes()
    entries = [line.split(maxsplit=2) for line in before.decode().splitlines()]
    facto_recipe = None
    if a.id == "sign-10":
        makefile = a.source / a.id / "Makefile"
        text = makefile.read_text().replace(
            "# Only KAT files for -128 and -256 were submitted; -512 is built but has no KAT.",
            "# Published KATs cover 128/256; 512 uses an independent official-driver golden.")
        start = text.find("# The submission contains KAT files for 128 and 256 only.")
        end = text.find("include ../api/link_finish.mk", start)
        if start < 0 or end <= start:
            raise ValueError("Facto test recipe differs from inspected source")
        facto_recipe = text[:start] + text[end:]
    pending, changes = [], []
    prefix = "SIG" if a.id.startswith("sign-") else "KEM"
    for row in selected:
        if (row.get("kind") != "independent-author-driver-generated" or
                row.get("build_exit", 1) or row.get("exit", 1) or
                row.get("source_archive_sha256") != archive_hash or
                row.get("source_unchanged") is False):
            raise ValueError("receipt lacks successful pinned independent author generation")
        vector = Path(row["path"])
        data = vector.read_bytes()
        if hashlib.sha256(data).hexdigest() != row["sha256"]:
            raise ValueError("driver vector changed after generation")
        if len(records(vector)) != 10:
            raise ValueError("driver must provide all ten KAT records")
        if a.id == "sign-10":
            directory = Path(row["source_directory"])
            if (not row.get("source_unchanged") or not row.get("source_files") or
                    any(hashlib.sha256((directory / name).read_bytes()).hexdigest() != digest
                        for name, digest in row["source_files"].items())):
                raise ValueError("official Facto driver source inputs changed")
        filename = f"KAT_{prefix}_{row['instance']}.txt"
        matches = [entry for entry in entries if Path(entry[2]).name == filename]
        if a.id == "sign-10":
            if matches:
                raise ValueError("Facto-DSA-512 must lack a prior published expectation")
            entry = [None, "strict", f"{row['instance']}/{filename}"]
            entries.append(entry)
        else:
            if len(matches) != 1:
                raise ValueError("expected one manifest entry per instance")
            entry = matches[0]
        new = canonical(data.decode(), entry[1])
        if new != row["canonical_sha256"]:
            raise ValueError("driver receipt canonical hash is inconsistent")
        changes.append({"id": a.id, "instance": row["instance"], "key": entry[2],
                        "old": entry[0], "new": new,
                        "kind": "independent-author-driver-generated",
                        "source_archive_sha256": archive_hash, "vector_sha256": row["sha256"]})
        entry[0] = new
        vector_directory = (a.source / a.id / "Implementations and Test_Vectors/Test_Vectors"
                            if a.id == "sign-10" else a.source / a.id / "Test_Vectors")
        pending.append((vector_directory / filename, data))
    a.output.mkdir(parents=True)
    (a.output / "before.kat.sha256").write_bytes(before)
    for index, (path, data) in enumerate(pending):
        if path.exists():
            (a.output / f"before-vector-{index}.txt").write_bytes(path.read_bytes())
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    manifest.write_text("\n".join(" ".join(entry) for entry in entries) + "\n")
    if facto_recipe is not None:
        makefile.write_text(facto_recipe)
    (a.output / "ledger.json").write_text(json.dumps({
        "basis": "independent untouched author-driver generation",
        "published_vector": False, "changes": changes}, indent=2) + "\n")
    print(f"Imported {len(changes)} independent author-driver goldens; old expectations archived")


if __name__ == "__main__":
    main()
