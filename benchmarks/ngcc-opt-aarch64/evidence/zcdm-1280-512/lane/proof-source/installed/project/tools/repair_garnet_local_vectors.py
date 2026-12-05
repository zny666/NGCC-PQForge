#!/usr/bin/env python3
"""Bind the repaired Garnet-1024 aliases to independently frozen bounded KATs."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

from refresh_ngcc_author_kats import canonical
from repair_garnet_reference_profile import PIN


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--receipt", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists() or sha(a.archive) != PIN:
        p.error("provide the pinned archive and a fresh ledger")
    row = json.loads(a.receipt.read_text())
    oracle = Path(row["source_directory"])
    if (row["kind"] != "pqforge-full-state-dm-portable-author-driver" or
            row["source_archive_sha256"] != PIN or row["build_exit"] or row["exit"] or
            not row["published_baseline_cross_check"] or len(row["vectors"]) != 2 or
            any(sha(oracle / name) != digest for name, digest in row["source_files"].items())):
        raise ValueError("oracle provenance or source integrity failed")
    vectors = {}
    for vector in row["vectors"]:
        path = Path(vector["path"])
        data = path.read_bytes()
        if (sha(path) != vector["sha256"] or
                canonical(data.decode(), "strict") != vector["canonical_sha256"] or
                len(re.findall(r"^Dst = ", data.decode(), re.M)) != vector["records"]):
            raise ValueError("frozen local KAT integrity failed")
        vectors[path.name] = vector
    if {v["records"] for v in vectors.values()} != {4097, 3}:
        raise ValueError("short and one-MiB complete records required")
    root = a.source / "hash-11"
    implementation = root / ("Garnet/Implementations/API_CryptHash/Implementations/"
                             "Reference_Implementation/Garnet/Garnet_1024.c")
    if implementation.read_text().count("state[word] = xor128(state[word], previous[word]);") != 2:
        raise ValueError("subject lacks both audited full-state absorbing updates")
    manifest = root / "kat.sha256"
    before = manifest.read_bytes()
    entries = [line.split(maxsplit=2) for line in before.decode().splitlines()]
    changes, writes, retained, removed = [], [], [], []
    with zipfile.ZipFile(a.archive) as z:
        for entry in entries:
            old, mode, key = entry
            label = key.split("/", 1)[0]
            if label not in ("Garnet_1024", "Garnet_1024_DM4x4"):
                retained.append(entry)
                continue
            filename = Path(key).name
            original = z.read("Garnet/Test_Vectors/" + filename)
            reference_name = filename.replace("_DM4x4", "")
            reference = z.read("Garnet/Test_Vectors/" + reference_name)
            if canonical(reference.decode(), mode) != old:
                raise ValueError("prior alias expectation differs from pinned reference")
            writes.append((a.output / ("published-" + filename), original))
            if reference_name not in vectors:
                removed.append({"key": key, "old": old,
                                "reason": "1-GiB/loop not regenerated for the corrected construction"})
                continue
            vector = vectors[reference_name]
            digest = canonical(Path(vector["path"]).read_text(), mode)
            if digest == old:
                raise ValueError("full-state repaired output unexpectedly matches old construction")
            retained.append([digest, mode, key])
            writes.append((root / "Test_Vectors" / filename, Path(vector["path"]).read_bytes()))
            changes.append({"key": key, "old": old, "new": digest,
                            "records": vector["records"], "oracle_vector_sha256": vector["sha256"],
                            "original_vector_sha256": hashlib.sha256(original).hexdigest()})
    if len(changes) != 4 or len(removed) != 4:
        raise ValueError("all bounded and long expectations for both aliases must be accounted for")
    a.output.mkdir(parents=True)
    (a.output / "before.kat.sha256").write_bytes(before)
    for path, data in writes:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    manifest.write_text("\n".join(" ".join(entry) for entry in retained) + "\n")
    (a.output / "ledger.json").write_text(json.dumps({
        "kind": row["kind"], "published_vector": False,
        "source_archive_sha256": PIN, "basis": row["basis"],
        "source_sha256": sha(implementation),
        "receipt_path": str(a.receipt.resolve()), "receipt_sha256": sha(a.receipt),
        "changes": changes, "removed_current_expectations": removed,
        "scope": row["scope"], "original_vectors_retained": True,
    }, indent=2) + "\n")
    print("Bound two Garnet aliases to independent full-state DM KATs; archived old expectations")


if __name__ == "__main__":
    main()
