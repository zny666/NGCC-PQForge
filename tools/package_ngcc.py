#!/usr/bin/env python3
"""Package locally built retained candidate modules without distributing sources."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--build-reports", nargs="+", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--base-package", type=Path, help="Merge replacements into an existing architecture package")
    p.add_argument("--review", type=Path, help="Include source-revision and exact native-test evidence")
    p.add_argument("--inventory", type=Path, default=Path(__file__).resolve().parents[1] / "metadata/ngcc/candidates.json")
    a = p.parse_args()
    inventory = json.loads(a.inventory.read_text())
    included = {r["id"] for r in inventory["candidates"] if r["included"]}
    rows = {}
    architectures = set()
    if a.base_package:
        base = json.loads((a.base_package / "modules.json").read_text())
        if base["source_commit"] != inventory["harness_commit"]:
            p.error("base package source pin mismatch")
        architectures.add(base["architecture"])
        for module in base["modules"]:
            path = a.base_package / module["path"]
            if hashlib.sha256(path.read_bytes()).hexdigest() != module["sha256"]:
                p.error(f"base module hash mismatch: {path}")
            rows.setdefault(module["id"], {"libraries": []})["libraries"].append(str(path))
    for path in a.build_reports:
        report = json.loads(path.read_text())
        if report["source_commit"] != inventory["harness_commit"]:
            p.error("source pin mismatch")
        architectures.add(report["architecture"])
        for row in report["candidates"]:
            rows[row["id"]] = row
    if len(architectures) != 1:
        p.error("one package must contain one architecture")
    modules = []
    reviewed = {}
    if a.review:
        review = json.loads(a.review.read_text())
        reviewed = {m["sha256"]: m for r in review["candidates"] for m in r["modules"]}
    for identity, row in sorted(rows.items()):
        if identity not in included:
            continue
        for source in row["libraries"]:
            source = Path(source)
            dest = a.output / identity / "lib" / source.name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, dest)
            digest = hashlib.sha256(dest.read_bytes()).hexdigest()
            entry = {"id": identity, "path": str(dest.relative_to(a.output)), "sha256": digest}
            if digest in reviewed:
                entry["forum_native_status"] = reviewed[digest]["native_status"]
            modules.append(entry)
    a.output.mkdir(parents=True, exist_ok=True)
    manifest = {"schema": 1, "architecture": next(iter(architectures)),
                "source_commit": inventory["harness_commit"], "as_of": inventory["as_of"],
                "modules": modules}
    if a.review:
        shutil.copy2(a.review, a.output / "forum-review.json")
        manifest["forum_review_sha256"] = hashlib.sha256(a.review.read_bytes()).hexdigest()
    (a.output / "modules.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Packaged {len(modules)} modules from {len({r['id'] for r in modules})} candidates into {a.output}")


if __name__ == "__main__":
    main()
