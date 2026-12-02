#!/usr/bin/env python3
"""Extract a verified candidate subset from a completed mixed-result trial."""
import argparse
import hashlib
import json
from pathlib import Path

from validate_repair_trial import verify_results


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--trial", type=Path, required=True)
    p.add_argument("--build-report", type=Path, required=True)
    p.add_argument("--native-runner", type=Path, required=True)
    p.add_argument("--only", nargs="+", required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh evidence subset directory")
    original = a.trial.resolve()
    full = json.loads(a.build_report.read_text())
    build_data = (original / "build.json").read_bytes()
    build = json.loads(build_data)
    selected = set(a.only)
    requested = [row for row in full["candidates"] if row["id"] in selected]
    candidates = [row for row in build["candidates"] if row["id"] in selected]
    if (len(selected) != len(a.only) or
            {row["id"] for row in requested} != selected or
            {row["id"] for row in candidates} != selected):
        p.error("select unique candidates present in both build reports")
    for key in ("source_commit", "architecture", "cflags", "cxxflags"):
        if build.get(key) != full.get(key):
            raise ValueError("original trial provenance differs from the full build")
    expected = {(row["id"], Path(module).name)
                for row in build["candidates"] for module in row["libraries"]}
    records, provenance = {}, []
    for mode in ("native", "controls", "kat"):
        path = original / f"validated-{mode}" / f"{mode}.json"
        if not path.exists():
            path = original / mode / f"{mode}.json"
        data = path.read_bytes()
        document = json.loads(data)
        keys = [(row["id"], Path(row["module"]).name) for row in document["results"]]
        if (len(keys) != len(expected) or set(keys) != expected or
                document["mode"] != mode or
                document["source_commit"] != build["source_commit"] or
                document["architecture"] != build["architecture"]):
            raise ValueError("extract only from complete, provenance-matched mode summaries")
        records[mode] = {**document, "results": [
            row for row in document["results"] if row["id"] in selected]}
        provenance.append({"mode": mode, "path": str(path),
                           "sha256": hashlib.sha256(data).hexdigest()})
    output = a.output.resolve()
    output.mkdir(parents=True)
    # Keep every result bound to the original module and KAT harness paths.
    (output / "source").symlink_to((original / "source").resolve(), target_is_directory=True)
    (output / "build.json").write_text(json.dumps({
        **build, "candidates": candidates, "evidence_origin": str(original),
    }, indent=2) + "\n")
    for mode, document in records.items():
        directory = output / f"validated-{mode}"
        directory.mkdir()
        (directory / f"{mode}.json").write_text(json.dumps(document, indent=2) + "\n")
    receipt = verify_results(output, requested, a.native_runner.resolve())
    (output / "validation-complete.json").write_text(json.dumps(receipt, indent=2) + "\n")
    (output / "subset-origin.json").write_text(json.dumps({
        "scope": "Verified existing candidate subset; no test reruns",
        "trial": str(original), "only": sorted(selected),
        "build_sha256": hashlib.sha256(build_data).hexdigest(), "mode_files": provenance,
    }, indent=2) + "\n")
    print(f"Verified {receipt['expected_parameters']} existing parameters in all three modes")


if __name__ == "__main__":
    main()
