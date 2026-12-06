#!/usr/bin/env python3
"""Compose exact package module origins for hash-attributed verification."""
import argparse
import hashlib
import json
from pathlib import Path

from record_stage4_integration import verify_enumeration


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--build-reports", nargs="+", type=Path, required=True)
    p.add_argument("--package", type=Path, required=True)
    p.add_argument("--integration-receipt", type=Path, required=True)
    p.add_argument("--info-log", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    manifest_path = a.package / "modules.json"
    manifest = json.loads(manifest_path.read_text())
    receipt = json.loads(a.integration_receipt.read_text())
    if (receipt["manifest_sha256"] != sha(manifest_path) or
            receipt["framework_list_log_sha256"] != sha(a.info_log) or
            Path(receipt["package"]).resolve() != a.package.resolve()):
        raise ValueError("integration receipt does not bind this package and list log")
    text = a.info_log.read_text()
    verify_enumeration(text, a.package.resolve(), manifest["modules"])
    labels = {}
    for line in text.splitlines():
        fields, _, path = line.partition(" module=")
        words = fields.split()
        labels[(words[1], Path(path).name)] = words[2]
    origins, base, reports = {}, None, []
    for path in a.build_reports:
        document = json.loads(path.read_text())
        if base is None:
            base = document
        if any(document.get(k) != base.get(k) for k in
               ("source_commit", "architecture", "cflags", "cxxflags")):
            raise ValueError("build report provenance mismatch")
        if any(document.get(k) != manifest.get(k) for k in ("source_commit", "architecture")):
            raise ValueError("package provenance mismatch")
        reports.append({"path": str(path.resolve()), "sha256": sha(path)})
        current = set()
        for row in document["candidates"]:
            if row["build_exit"]:
                raise ValueError("failed build report")
            for module in row["libraries"]:
                key = row["id"], Path(module).name
                if key in current:
                    raise ValueError("duplicate module origin in build report")
                current.add(key)
                origins[key] = Path(module)
    candidates = {}
    for row in manifest["modules"]:
        key = row["id"], Path(row["path"]).name
        source = origins.get(key)
        if source is None or sha(source) != row["sha256"] or sha(a.package / row["path"]) != row["sha256"]:
            raise ValueError(f"missing or mismatched exact module origin: {key}")
        candidate = candidates.setdefault(row["id"], {
            "id": row["id"], "build_exit": 0, "libraries": [], "api_instances": {}})
        candidate["libraries"].append(str(source.resolve()))
        candidate["api_instances"][source.name] = labels[key]
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps({
        **{k: v for k, v in base.items() if k != "candidates"},
        "candidates": [candidates[key] for key in sorted(candidates)],
        "package_manifest_sha256": sha(manifest_path),
        "api_identity_evidence": {
            "integration_receipt_sha256": sha(a.integration_receipt),
            "framework_list_log_sha256": sha(a.info_log)},
        "origin_reports": reports,
        "scope": "Exact packaged bytes at original validated source paths; no rebuild",
    }, indent=2) + "\n")
    print(f"Composed {len(manifest['modules'])} exact module origins and API labels")


if __name__ == "__main__":
    main()
