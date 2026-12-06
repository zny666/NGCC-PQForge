#!/usr/bin/env python3
"""Bind repaired Phoenix profiles to independently generated local KATs."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

from check_ngcc_signature_vectors import records
from generate_phoenix_repaired_kats import PIN
from refresh_ngcc_author_kats import canonical
from repair_phoenix_mgf1 import NEW, OLD


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--receipts", nargs=3, type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists() or hashlib.sha256(a.archive.read_bytes()).hexdigest() != PIN:
        p.error("provide the pinned official archive and a fresh local KAT ledger")
    rows = [json.loads(path.read_text()) for path in a.receipts]
    expected = {"Phoenix-SM3-128f", "Phoenix-SM3-192s", "Phoenix-SM3-256s"}
    if {row["instance"] for row in rows} != expected:
        raise ValueError("two local profiles and a matching published-profile cross-check required")
    vectors = {}
    for row in rows:
        root = Path(row["source_directory"])
        vector = Path(row["path"])
        if (row["kind"] != "pqforge-repaired-reference-openssl-author-driver" or
                row["source_archive_sha256"] != PIN or row["build_exit"] or row["exit"] or
                not row["author_parameters_unchanged"] or row["record_count"] != 10 or
                not row["source_unchanged_after_generation"] or
                any(hashlib.sha256((root / name).read_bytes()).hexdigest() != digest
                    for name, digest in row["source_files"].items()) or
                hashlib.sha256(vector.read_bytes()).hexdigest() != row["sha256"] or
                len(records(vector)) != 10):
            raise ValueError("local oracle provenance or complete-record checks failed")
        if row["instance"] == "Phoenix-SM3-128f":
            if not row["matches_original_manifest"]:
                raise ValueError("independent oracle must match a published profile")
        else:
            vectors[row["instance"]] = row
    root = a.source / "sign-19"
    manifest = root / "kat.sha256"
    before = manifest.read_bytes()
    entries = [line.split(maxsplit=2) for line in before.decode().splitlines()]
    changes = []
    pending = []
    for instance, row in vectors.items():
        path = Path(row["path"])
        reference = (root / "Implementations and Test_Vectors/Implementations/"
                     "Reference_Implementation" / instance)
        for name, digest in row["source_files"].items():
            if name == "params.h" or name.startswith("params/"):
                if hashlib.sha256((reference / name).read_bytes()).hexdigest() != digest:
                    raise ValueError("subject parameters differ from the independent current-profile oracle")
        mgf = (reference / "sm3_drng.c").read_text()
        if NEW not in mgf or OLD in mgf:
            raise ValueError("subject does not contain the audited zero-based MGF1 repair")
        matches = [entry for entry in entries if Path(entry[2]).name == path.name]
        if len(matches) != 1 or matches[0][0] != row["original_manifest_sha256"]:
            raise ValueError("subject no longer has the archived original expectation")
        entry = matches[0]
        with zipfile.ZipFile(a.archive) as archive:
            original = archive.read("Implementations and Test_Vectors/Test_Vectors/" + path.name)
        if canonical(original.decode(), entry[1]) != entry[0]:
            raise ValueError("archived published vector differs from original expectation")
        digest = canonical(path.read_text(), entry[1])
        if digest != row["canonical_sha256"]:
            raise ValueError("local KAT canonical digest differs")
        changes.append({"id": "sign-19", "instance": instance, "key": entry[2],
                        "old": entry[0], "new": digest,
                        "kind": "pqforge-repaired-reference-openssl-author-driver",
                        "vector_sha256": row["sha256"], "records": 10})
        entry[0] = digest
        pending.append((root / "Implementations and Test_Vectors/Test_Vectors" / path.name,
                        path.read_bytes(), original))
    a.output.mkdir(parents=True)
    (a.output / "before.kat.sha256").write_bytes(before)
    for path, data, original in pending:
        (a.output / ("before-" + path.name)).write_bytes(original)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    manifest.write_text("\n".join(" ".join(entry) for entry in entries) + "\n")
    (a.output / "ledger.json").write_text(json.dumps({
        "basis": "local repaired KAT with independent OpenSSL MGF1 and author driver",
        "published_vector": False, "published_profile_cross_check": "Phoenix-SM3-128f",
        "source_archive_sha256": PIN, "changes": changes,
        "receipts": [{"path": str(path.resolve()),
                      "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
                     for path in a.receipts],
    }, indent=2) + "\n")
    print("Bound two repaired profiles to 20 independent local KAT records; original files archived")


if __name__ == "__main__":
    main()
