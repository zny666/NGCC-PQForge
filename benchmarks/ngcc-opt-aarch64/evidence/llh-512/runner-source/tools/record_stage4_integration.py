#!/usr/bin/env python3
"""Record module integration counts, hashes, and actual framework enumeration."""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import subprocess


def verify_enumeration(text, package, modules):
    expected = {(package / row["path"]).resolve(): row["id"] for row in modules}
    if len(expected) != len(modules):
        raise ValueError("duplicate manifest paths")
    found, identities = {}, collections.Counter()
    for line in text.splitlines():
        prefix, separator, path = line.partition(" module=")
        fields = prefix.split()
        if not separator or len(fields) < 3 or fields[0] != "INFO":
            raise ValueError("framework enumeration lacks module identity")
        module = Path(path).resolve()
        if module not in expected or module in found or fields[1] != expected[module]:
            raise ValueError("unexpected, duplicate or misidentified framework module")
        found[module] = fields[1]
        identities[(fields[1], fields[2])] += 1
    if found != expected:
        raise ValueError("framework enumeration omitted modules")
    return [{"id": identity[0], "instance": identity[1], "module_count": count}
            for identity, count in sorted(identities.items()) if count > 1]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--package", type=Path, required=True)
    p.add_argument("--runner", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    path = a.package / "modules.json"
    data = path.read_bytes()
    manifest = json.loads(data)
    modules = manifest["modules"]
    if (len(modules) != 589 or manifest["official_module_count"] != 585 or
            manifest["experimental_module_count"] != 4 or
            manifest["unsupported_official_module_count"] != 4 or
            len({row["id"] for row in modules}) != 119):
        raise ValueError("expected 119 candidates, 585 official and four experimental modules")
    for row in modules:
        if hashlib.sha256((a.package / row["path"]).read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError("module hash differs from package manifest")
    log = a.output.with_suffix(".list.log")
    with log.open("w") as out:
        code = subprocess.run([str(a.runner), "list", str(a.package)],
                              stdout=out, stderr=subprocess.STDOUT).returncode
    if code:
        raise ValueError("actual framework enumeration failed or omitted modules")
    shared_labels = verify_enumeration(log.read_text(), a.package.resolve(), modules)
    repaired = [row for row in modules if row.get("repair_validation")]
    a.output.write_text(json.dumps({
        "schema": 1, "scope": "Verified module integration; remaining full batches tracked separately",
        "source_commit": manifest["source_commit"], "architecture": manifest["architecture"],
        "package": str(a.package.resolve()), "manifest_sha256": hashlib.sha256(data).hexdigest(),
        "candidate_count": 119, "official_module_count": 585, "experimental_module_count": 4,
        "unsupported_official_module_count": 4, "hash_checks": 589, "framework_load_checks": 589,
        "complete_three_mode_repair_count": len(repaired),
        "complete_three_mode_repairs_by_candidate": dict(collections.Counter(row["id"] for row in repaired)),
        "framework_list_log_sha256": hashlib.sha256(log.read_bytes()).hexdigest(),
        "shared_author_instance_labels": shared_labels,
        "experimental_modules": [{k: row[k] for k in
                                 ("id", "path", "sha256", "status", "security_level", "original_kat_status")}
                                 for row in modules if row.get("status") == "experimental"],
        "original_guarded_modules": [{k: row[k] for k in
                                     ("id", "path", "sha256", "status", "api_guard_status")}
                                     for row in modules if row.get("status") == "unsupported"],
    }, indent=2) + "\n")
    print(f"Integration: 119 candidates, 589 module hashes and loads PASS; "
          f"{len(repaired)} three-mode repairs, four experimental, four original guarded")


if __name__ == "__main__":
    main()
