#!/usr/bin/env python3
"""Restore all twelve NEV references from the full pinned author release."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

from refresh_ngcc_author_kats import canonical


ARCHIVE_SHA256 = "48e6bc5a3b814dc901ac8176c21b6d2460d36380c8f82f06e68134e40b83ebb9"
SOURCE_URL = ("https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/message/"
              "UZPNPPDYL5APZLO573LFHXX2ZLPVLZDE/attachment/4/NEV_Implementations.zip")
PROFILES = {f"NEV-{family}{level}{suffix}"
            for family, suffix in (("C", ""), ("C", "-c"), ("R", ""), ("D", ""))
            for level in (1, 2, 3)}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--author-archive", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh repair receipt directory")
    archive = a.author_archive.read_bytes()
    if sha(archive) != ARCHIVE_SHA256:
        p.error("author archive differs from the full pinned release")
    root = a.source.resolve()
    candidate = root / "kem-25"
    manifest = candidate / "kat.sha256"
    manifest_before = manifest.read_bytes()
    entries = [line.split(maxsplit=2) for line in manifest_before.decode().splitlines()]
    if len(entries) != 12 or len({row[2] for row in entries}) != 12:
        raise ValueError("expected all twelve unique NEV manifest entries")
    pending, profiles, vectors = {}, set(), []
    with zipfile.ZipFile(a.author_archive) as package:
        # Require the submitted vectors to match current expectations before
        # restoring code. No new expected outputs are generated here.
        for expected, mode, key in entries:
            name = "Test_Vectors/" + Path(key).name
            data = package.read(name)
            if canonical(data.decode(), mode) != expected:
                raise ValueError("author vector does not match current manifest")
            vectors.append({"key": key, "author_path": name, "sha256": sha(data),
                            "canonical_sha256": expected})
        for name in package.namelist():
            relative = Path(name)
            if (len(relative.parts) < 4 or relative.parts[:2] !=
                    ("Implementations", "Reference_Implementation") or
                    relative.parts[2] not in PROFILES or
                    relative.suffix not in (".c", ".h")):
                continue
            target = candidate / relative
            if not target.resolve().is_relative_to(candidate.resolve()):
                raise ValueError("author source path escapes candidate directory")
            data = package.read(name)
            if target in pending:
                raise ValueError("duplicate author source entry")
            pending[target] = (data, name)
            profiles.add(relative.parts[2])
    if profiles != PROFILES:
        raise ValueError("full author archive must cover all twelve reference directories")
    a.output.mkdir(parents=True)
    changes = []
    for target, (data, name) in pending.items():
        before = target.read_bytes() if target.exists() else None
        if before == data:
            continue
        relative = target.relative_to(root)
        if before is not None:
            backup = a.output / "before" / relative
            backup.parent.mkdir(parents=True, exist_ok=True)
            backup.write_bytes(before)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        changes.append({"path": str(relative), "author_path": name,
                        "before_sha256": sha(before) if before is not None else None,
                        "after_sha256": sha(data)})
    if manifest.read_bytes() != manifest_before:
        raise RuntimeError("NEV KAT expectations changed during source restoration")
    (a.output / "ledger.json").write_text(json.dumps({
        "basis": "full pinned independent author release",
        "source_url": SOURCE_URL,
        "source_archive_sha256": ARCHIVE_SHA256,
        "reference_profiles": sorted(profiles),
        "kat_expectations_modified": False,
        "manifest_sha256": sha(manifest_before), "vectors": vectors,
        "changes": changes}, indent=2) + "\n")
    print(f"Restored all twelve NEV profiles; recorded {len(changes)} source changes")


if __name__ == "__main__":
    main()
