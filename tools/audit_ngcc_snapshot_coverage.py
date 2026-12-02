#!/usr/bin/env python3
"""Identify reference directories omitted from extracted author snapshots."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import zipfile


def audit(source, authors, catalog, archive_roots):
    findings = []
    for row in catalog:
        if row.get("source_kind") != "latest-author-revision" or row.get("withdrawn"):
            continue
        for reference in (authors / row["id"]).rglob("Reference_Implementation"):
            target = source / reference.relative_to(authors)
            if not target.is_dir():
                continue
            extracted = {path.name for path in reference.iterdir() if path.is_dir()}
            omitted = sorted(path.name for path in target.iterdir()
                             if path.is_dir() and path.name not in extracted)
            if not omitted:
                continue
            item = {
                "id": row["id"], "reference_path": str(reference.relative_to(authors)),
                "source_url": row["source_url"],
                "snapshot_omits_target_profiles": omitted,
                "archive_status": "not_available",
                "profiles_in_pinned_archive": [],
                "profiles_absent_from_pinned_archive": [],
            }
            archives = [root / row["id"] / "release.zip" for root in archive_roots]
            existing = [path for path in archives if path.is_file()]
            expected_hashes = {entry["sha256"] for entry in row.get("archives", [])}
            if existing:
                hashes = {hashlib.sha256(path.read_bytes()).hexdigest() for path in existing}
                if len(hashes) != 1 or not expected_hashes or not hashes <= expected_hashes:
                    raise ValueError(f"{row['id']}: archive pin mismatch or conflicting downloads")
                with zipfile.ZipFile(existing[0]) as package:
                    directories = set()
                    for name in package.namelist():
                        parts = Path(name).parts
                        for index, part in enumerate(parts[:-1]):
                            if part == "Reference_Implementation":
                                directories.add(parts[index + 1])
                item.update(
                    archive_status="pin_verified",
                    archive_path=str(existing[0]),
                    archive_sha256=next(iter(hashes)),
                    profiles_in_pinned_archive=sorted(set(omitted) & directories),
                    profiles_absent_from_pinned_archive=sorted(set(omitted) - directories))
            else:
                pin = re.fullmatch(
                    r"https://github.com/[^/]+/[^/]+/(?:tree|commit)/([0-9a-f]{40})/?",
                    row["source_url"])
                repositories = [root / row["id"] / "repository" for root in archive_roots]
                repositories = [path for path in repositories if (path / ".git").exists()]
                if pin and repositories:
                    names = set()
                    for repository in repositories:
                        actual = subprocess.check_output(
                            ["git", "-C", str(repository), "rev-parse", "HEAD"],
                            text=True).strip()
                        if actual != pin[1]:
                            raise ValueError(f"{row['id']}: author repository pin mismatch")
                        paths = subprocess.check_output(
                            ["git", "-C", str(repository), "ls-tree", "-r",
                             "--name-only", pin[1]], text=True).splitlines()
                        for name in paths:
                            parts = Path(name).parts
                            for index, part in enumerate(parts[:-1]):
                                if part == "Reference_Implementation":
                                    names.add(parts[index + 1])
                    item.update(
                        archive_status="commit_verified",
                        repository_path=str(repositories[0]), author_commit=pin[1],
                        profiles_in_pinned_archive=sorted(set(omitted) & names),
                        profiles_absent_from_pinned_archive=sorted(set(omitted) - names))
            findings.append(item)
    return {
        "scope": "Author snapshot directory coverage; no parameter execution or KAT claims",
        "omitted_profile_count": sum(len(row["snapshot_omits_target_profiles"]) for row in findings),
        "profiles_available_in_pinned_archives": sum(
            len(row["profiles_in_pinned_archive"]) for row in findings),
        "findings": findings,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--authors", type=Path, required=True)
    parser.add_argument("--catalog", type=Path, required=True)
    parser.add_argument("--archive-roots", nargs="+", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = audit(args.source.resolve(), args.authors.resolve(),
                   json.loads(args.catalog.read_text()), args.archive_roots)
    result["catalog_sha256"] = hashlib.sha256(args.catalog.read_bytes()).hexdigest()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in
                      ("omitted_profile_count", "profiles_available_in_pinned_archives")}))


if __name__ == "__main__":
    main()
