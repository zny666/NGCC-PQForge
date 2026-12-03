#!/usr/bin/env python3
"""Archive final evidence, full tests, frozen source, and all tuning artifacts."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools"))
from archive_arm_optimization import collect, pack
from arm_optimization import sha, write


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    cache, output = args.cache.resolve(), args.output.resolve()
    if output.exists() or output.is_relative_to(Path("/Users/bytedance/dev")):
        parser.error("use a fresh archive directory outside /Users/bytedance/dev")
    evidence = cache / "paired-new-runner"
    files, results = collect([evidence])

    def add_tree(folder, prefix):
        for path in sorted(folder.rglob("*")):
            if path.is_file() and not path.is_symlink():
                name = prefix + "/" + str(path.relative_to(folder))
                files[name] = (path, sha(path))

    # Preserve failed audit evidence and earlier complete source archives.
    # Workspaces contain only cache-local generated files; source symlinks
    # are separately captured from the immutable reference tree.
    add_tree(cache, "history")
    for identity in ("hash-35", "hash-22", "hash-11"):
        add_tree(ROOT / "vendor/ngcc" / identity, "reference/vendor/ngcc/" + identity)
    add_tree(ROOT / "vendor/ngcc/api", "reference/vendor/ngcc/api")
    validation = json.loads((cache / "full-validation-final/results.json").read_text())
    if validation["status"] != "pass" or len(validation["results"]) != 13 or validation["frozen_kat_files"] != 48:
        raise ValueError("full validation must cover all 13 parameters and 48 frozen KAT files")
    paired = json.loads((evidence / "results.json").read_text())["results"]
    matched = {(row["id"], row["parameter"]): row for row in paired}
    for row in validation["results"]:
        key = (row["id"], row["parameter"])
        direct = json.loads((cache / "full-validation-final" / key[0] / key[1] / "differential.json").read_text())
        if (direct["optimized_sha256"] != matched[key]["optimized_sha256"] or
                direct["baseline_sha256"] != matched[key]["baseline_sha256"]):
            raise ValueError("full correctness and paired performance modules differ")
    output.mkdir(parents=True)
    summary = {"schema": 1, "results": results,
               "differential_tests": validation["differential_tests"],
               "frozen_kat_files": validation["frozen_kat_files"],
               "qualified": 0, "qualification": "exploratory; no concurrent --qualify",
               "message_bytes": 56, "samples_per_parameter": 1500,
               "runner": str(Path(json.loads((evidence / "plan.json").read_text())["runner"])),
               "scope": ["hash-35", "hash-22", "hash-11"],
               "historical_audit_note": "full-validation failed only its raw-versus-canonical hash audit; "
                                        "full-validation-final corrects that test and reruns all cases"}
    write(output / "summary.json", summary)
    manifest = {"schema": 1, "members_sha256": {
        name: digest for name, (_, digest) in sorted(files.items())}}
    write(output / "manifest.json", manifest)
    for name in ("summary.json", "manifest.json"):
        files[name] = (output / name, sha(output / name))
    archive = output / "evidence.tar.gz"
    pack(files, archive)
    write(output / "archive.json", {"schema": 1, "sha256": sha(archive),
                                   "bytes": archive.stat().st_size, "members": len(files)})
    print(archive)


if __name__ == "__main__":
    main()
