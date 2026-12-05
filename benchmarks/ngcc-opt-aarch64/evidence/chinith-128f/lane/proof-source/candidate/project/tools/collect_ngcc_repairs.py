#!/usr/bin/env python3
"""Collect fully verified isolated repairs into a package overlay build report."""
import argparse
import hashlib
import json
from pathlib import Path

from validate_repair_trial import verify_results


def collect(manifest, trials, runner):
    expected = {row["id"]: row for row in manifest["candidates"]}
    replacements, receipts = {}, []
    for trial in trials:
        build_path = trial / "build.json"
        build = json.loads(build_path.read_text())
        for key in ("source_commit", "architecture", "cflags", "cxxflags"):
            if build.get(key) != manifest.get(key):
                raise ValueError(f"{trial}: {key} differs from the full build")
        identities = [row["id"] for row in build["candidates"]]
        if (not identities or len(set(identities)) != len(identities) or
                not set(identities) <= expected.keys() or
                set(identities) & replacements.keys()):
            raise ValueError("repair trials must contain unique known candidates")
        verified = verify_results(trial, [expected[key] for key in identities], runner)
        stored_path = trial / "validation-complete.json"
        stored = json.loads(stored_path.read_text())
        if stored != verified:
            raise ValueError(f"{trial}: completion receipt differs from current evidence")
        receipts.append({
            "trial": str(trial), "receipt_sha256": hashlib.sha256(
                stored_path.read_bytes()).hexdigest(),
            "build_sha256": hashlib.sha256(build_path.read_bytes()).hexdigest(),
            "validation": verified,
        })
        replacements.update((row["id"], row) for row in build["candidates"])
    if not replacements:
        raise ValueError("at least one completed repair trial is required")
    return {
        **manifest,
        "candidates": [replacements[key] for key in sorted(replacements)],
        "repair_evidence": receipts,
        "scope": "Verified isolated replacement modules; no main-source promotion",
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--build-report", type=Path, required=True)
    p.add_argument("--trials", nargs="+", type=Path, required=True)
    p.add_argument("--native-runner", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh overlay report path")
    manifest = json.loads(a.build_report.read_text())
    report = collect(manifest, [path.resolve() for path in a.trials],
                     a.native_runner.resolve())
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(report, indent=2) + "\n")
    print(f"Collected {len(report['candidates'])} candidates and "
          f"{sum(len(row['libraries']) for row in report['candidates'])} verified modules")


if __name__ == "__main__":
    main()
