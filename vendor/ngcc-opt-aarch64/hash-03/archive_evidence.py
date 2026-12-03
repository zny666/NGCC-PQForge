#!/usr/bin/env python3
"""Archive the three owned nibble-hash overlays and unqualified evidence."""
import argparse
import hashlib
import json
from pathlib import Path
import tarfile


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True)
    args = parser.parse_args()
    cache = args.cache.resolve()
    root = Path(__file__).resolve().parents[3]
    assert not cache.is_relative_to(Path("/Users/bytedance/dev"))
    files = {}
    rows = []
    checks = 0
    for identity in ("hash-03", "hash-05", "hash-13"):
        report = json.loads((cache / "build" / f"{identity}.build.json").read_text())
        assert report["build_exit"] == 0
        for path, digest in report["inputs_sha256"].items():
            if path.startswith(f"vendor/ngcc-opt-aarch64/{identity}/"):
                assert sha(root / path) == digest, f"stale source: {path}"
        for module in report["modules"]:
            assert sha(cache / "build/modules" / module["path"]) == module["sha256"]
        diff = json.loads((cache / "differential" / f"{identity}.json").read_text())
        for result in diff["results"]:
            assert result["status"] == "pass"
            checks += result["checks"]
        for path in (root / "vendor/ngcc-opt-aarch64" / identity).rglob("*"):
            if path.is_file():
                assert path.suffix not in (".pyc", ".o", ".so")
                files["source/" + str(path.relative_to(root))] = path
        for path in (root / "vendor/ngcc" / identity).rglob("*"):
            if path.is_file() and path.suffix in (".c", ".h"):
                files["reference/" + str(path.relative_to(root))] = path
    for name in ("arm_optimization.py", "benchmark_arm_optimization.py"):
        files["source/tools/" + name] = root / "tools" / name
    for directory in ("build", "differential", "exploratory-paired", "exploratory-4096"):
        for path in (cache / directory).rglob("*"):
            # Recipe work contains symlinks to submission inputs; archive only
            # the actual KAT outputs, logs, measurements, and receipts.
            if "recipe-work" in path.parts or path.is_symlink():
                continue
            if path.is_file():
                files["evidence/" + str(path.relative_to(cache))] = path
    short = json.loads((cache / "exploratory-paired/results.json").read_text())
    long = json.loads((cache / "exploratory-4096/results.json").read_text())
    assert len(short["results"]) == len(long["results"]) == 7
    for a, b in zip(short["results"], long["results"]):
        assert (a["id"], a["parameter"]) == (b["id"], b["parameter"])
        assert a["kat"]["status"] == "pass" and not a["qualified"] and not b["qualified"]
        assert a["status"].startswith("exploratory_") and b["status"].startswith("exploratory_")
        summaries = [next(r for r in result["summary"] if r["operation"] == "end_to_end")
                     for result in (a, b)]
        rows.append({"id": a["id"], "parameter": a["parameter"], "kat": "pass",
                     "wall_speedup_56_bytes": summaries[0]["wall_speedup"],
                     "wall_speedup_4096_bytes": summaries[1]["wall_speedup"]})
    manifest = cache / "archive-manifest.json"
    manifest.write_text(json.dumps({
        "schema": 1, "qualification": False, "status": "exploratory_only",
        "scope": "hash-03/hash-05/hash-13; seven parameters",
        "source_commit": report["source_commit"], "host": short["host"],
        "differential_checks": checks, "results": rows,
        "files_sha256": {name: sha(path) for name, path in sorted(files.items())}
    }, indent=2) + "\n")
    files["archive-manifest.json"] = manifest
    archive = cache / "nibble-hashes-evidence.tar.gz"
    with tarfile.open(archive, "w:gz", dereference=False) as tar:
        for name, path in sorted(files.items()):
            tar.add(path, arcname=name, recursive=False)
    with tarfile.open(archive, "r:gz") as tar:
        for name, path in files.items():
            assert hashlib.sha256(tar.extractfile(name).read()).hexdigest() == sha(path)
    digest = sha(archive)
    archive.with_suffix(archive.suffix + ".sha256").write_text(digest + "  " + archive.name + "\n")
    print(archive)
    print(digest)
    print(f"{len(files)} files; {checks} differential checks; 7 full KATs; unqualified")


if __name__ == "__main__":
    main()
