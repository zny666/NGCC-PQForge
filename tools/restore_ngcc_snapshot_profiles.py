#!/usr/bin/env python3
"""Restore omitted reference C/H files from pinned author ZIPs or commits."""
import argparse
from contextlib import ExitStack
import hashlib
import io
import json
from pathlib import Path
import subprocess
import zipfile

from audit_ngcc_snapshot_coverage import audit


def sha(data):
    return hashlib.sha256(data).hexdigest()


def prepare(source, findings):
    pending = {}
    for row in findings:
        if row["archive_status"] not in ("pin_verified", "commit_verified"):
            raise ValueError(f"{row['id']}: an independently pinned source is required")
        available = set(row["profiles_in_pinned_archive"])
        reference = source / row["reference_path"]
        covered = set()
        with ExitStack() as stack:
            if row["archive_status"] == "pin_verified":
                data = Path(row["archive_path"]).read_bytes()
                if sha(data) != row["archive_sha256"]:
                    raise ValueError("author archive changed after coverage audit")
                archive = stack.enter_context(zipfile.ZipFile(io.BytesIO(data)))
                names = [entry.filename for entry in archive.infolist() if not entry.is_dir()]
                read = archive.read
            else:
                repository = row["repository_path"]
                commit = row["author_commit"]
                actual = subprocess.check_output(
                    ["git", "-C", repository, "rev-parse", "HEAD"], text=True).strip()
                if actual != commit:
                    raise ValueError("author repository changed after coverage audit")
                names = subprocess.check_output(
                    ["git", "-C", repository, "ls-tree", "-r", "--name-only", commit],
                    text=True).splitlines()

                def read(name):
                    return subprocess.check_output(
                        ["git", "-C", repository, "show", f"{commit}:{name}"])

            for name in names:
                relative = Path(name)
                if relative.suffix not in (".c", ".h"):
                    continue
                if relative.is_absolute() or ".." in relative.parts:
                    raise ValueError("invalid author archive source path")
                indexes = [i for i, part in enumerate(relative.parts)
                           if part == "Reference_Implementation"]
                if not indexes:
                    continue
                if len(indexes) != 1:
                    raise ValueError("ambiguous reference path in author archive")
                index = indexes[0]
                if len(relative.parts) <= index + 2:
                    continue
                profile = relative.parts[index + 1]
                if profile not in available:
                    continue
                target = reference / Path(*relative.parts[index + 1:])
                if (target.is_symlink() or not target.resolve().is_relative_to(
                        (source / row["id"]).resolve())):
                    raise ValueError("restored source path escapes candidate tree")
                data = read(name)
                if target in pending and pending[target]["data"] != data:
                    raise ValueError("conflicting author files map to the same source path")
                covered.add(profile)
                pending[target] = {
                    "data": data, "id": row["id"],
                    "author_path": name,
                    "source_url": row["source_url"],
                    "source_archive_sha256": row.get("archive_sha256"),
                    "author_commit": row.get("author_commit"),
                }
        if covered != available:
            raise ValueError(f"{row['id']}: available profiles lack reference C/H files")
    return pending


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--authors", type=Path, required=True)
    p.add_argument("--catalog", type=Path, required=True)
    p.add_argument("--archive-roots", nargs="+", type=Path, required=True)
    p.add_argument("--only", nargs="+", required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh restoration receipt directory")
    source = a.source.resolve()
    catalog = json.loads(a.catalog.read_text())
    if not set(a.only) <= {row["id"] for row in catalog}:
        p.error("requested candidates must exist in the pinned catalog")
    coverage = audit(source, a.authors.resolve(), catalog, a.archive_roots)
    findings = [row for row in coverage["findings"] if row["id"] in a.only]
    if not findings:
        p.error("selected candidates have no omitted snapshot profiles")
    pending = prepare(source, findings)
    # Validate the complete archive mapping before changing any source bytes.
    manifests = {row["id"]: (source / row["id"] / "kat.sha256").read_bytes()
                 for row in findings}
    a.output.mkdir(parents=True)
    changes = []
    for target, row in sorted(pending.items()):
        data = row["data"]
        before = target.read_bytes() if target.exists() else None
        if before == data:
            continue
        relative = target.relative_to(source)
        if before is not None:
            backup = a.output / "before" / relative
            backup.parent.mkdir(parents=True, exist_ok=True)
            backup.write_bytes(before)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        changes.append({
            "path": str(relative), "id": row["id"],
            "author_path": row["author_path"], "source_url": row["source_url"],
            "source_archive_sha256": row["source_archive_sha256"],
            "author_commit": row["author_commit"],
            "before_sha256": sha(before) if before is not None else None,
            "after_sha256": sha(data),
        })
    if any((source / identity / "kat.sha256").read_bytes() != data
           for identity, data in manifests.items()):
        raise RuntimeError("KAT expectations changed during source restoration")
    receipt = {
        "scope": "Omitted reference C/H restoration; no execution or KAT pass claim",
        "catalog_sha256": sha(a.catalog.read_bytes()),
        "kat_expectations_modified": False,
        "findings": findings, "changes": changes,
    }
    (a.output / "ledger.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(f"Restored {len(changes)} C/H files from pinned author archives")


if __name__ == "__main__":
    main()
