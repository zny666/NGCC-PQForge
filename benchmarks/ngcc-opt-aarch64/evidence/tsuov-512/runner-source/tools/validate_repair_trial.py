#!/usr/bin/env python3
"""Build an existing isolated repair and validate every selected parameter."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def verify_results(trial, requested, native_runner=None):
    expected = {(row["id"], Path(module).name)
                for row in requested for module in row["libraries"]}
    expected_count = sum(len(row["libraries"]) for row in requested)
    if not expected or len(expected) != expected_count:
        raise RuntimeError("expected parameter modules must be nonempty and unique")
    build = json.loads((trial / "build.json").read_text())
    modules = {(row["id"], Path(module).name): Path(module).resolve()
               for row in build["candidates"] for module in row["libraries"]}
    if set(modules) != expected or any(row["build_exit"] for row in build["candidates"]):
        raise RuntimeError("trial build does not match the full manifest's parameters")
    hashes = {key: hashlib.sha256(path.read_bytes()).hexdigest()
              for key, path in modules.items()}
    identities = {}
    if native_runner:
        for key, path in modules.items():
            output = subprocess.check_output(
                [str(native_runner), "info", str(path)], text=True).split()
            if len(output) < 3 or output[0] != "INFO" or output[1] != key[0]:
                raise RuntimeError("module API identity does not match manifest")
            identities[key] = output[2]
    counts = {}
    for mode in ("native", "controls", "kat"):
        directory = trial / f"validated-{mode}"
        if not directory.exists():
            directory = trial / mode
        result = json.loads((directory / f"{mode}.json").read_text())
        if (result.get("mode") != mode or
                not build.get("source_commit") or not build.get("architecture") or
                result.get("source_commit") != build["source_commit"] or
                result.get("architecture") != build["architecture"]):
            raise RuntimeError(f"{mode}: result provenance does not match trial build")
        rows = result["results"]
        keys = [(row["id"], Path(row["module"]).name) for row in rows]
        if len(keys) != expected_count or set(keys) != expected:
            raise RuntimeError(f"{mode}: missing, duplicate or unexpected parameter results")
        for row, key in zip(rows, keys):
            lines = row["results"]
            label = identities.get(key, modules[key].stem.removeprefix("lib"))
            labels = {label.removeprefix("lib")}
            if mode == "kat":
                labels.add(row.get("expected_result_label", label).removeprefix("lib"))
            if (row["exit"] or not lines or
                    any(len(parts := line.split()) < 4 or parts[0] != "RESULT" or
                        parts[1] != row["id"] or
                        parts[2].removeprefix("lib") not in labels or
                        parts[3] != "PASS" for line in lines)):
                raise RuntimeError(f"{mode}: parameter failure; see complete result file")
            if (Path(row["module"]).resolve() != modules[key] or
                    row.get("module_sha256") != hashes[key] or
                    row.get("evidence_error") or
                    (mode == "kat" and not row.get("evidence_intact"))):
                raise RuntimeError(f"{mode}: stale or changed module evidence")
            if mode == "kat" and native_runner:
                source = trial / "source"
                if (row.get("harness_sha256") != hashlib.sha256(
                        (source / "bin/ngcc_kat").read_bytes()).hexdigest() or
                        row.get("manifest_sha256") != hashlib.sha256(
                            (source / key[0] / "kat.sha256").read_bytes()).hexdigest()):
                    raise RuntimeError("kat: harness or expected manifest changed")
        counts[mode] = len(rows)
    return {"status": "PASS", "expected_parameters": expected_count,
            "mode_counts": counts, "module_evidence_verified": True,
            "modules": [{"id": key[0], "file": key[1], "sha256": hashes[key]}
                        for key in sorted(modules)]}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--trial", type=Path, required=True)
    p.add_argument("--build-report", type=Path, required=True)
    p.add_argument("--native-runner", type=Path, required=True)
    p.add_argument("--control-runner", type=Path, required=True)
    p.add_argument("--only", nargs="+", required=True)
    p.add_argument("--verify-existing", action="store_true",
                   help="Verify completed result identities and hashes without rerunning tests")
    a = p.parse_args()
    tools = Path(__file__).resolve().parent
    source = a.trial / "source"
    manifest = json.loads(a.build_report.read_text())
    requested = [row for row in manifest["candidates"] if row["id"] in a.only]
    if {row["id"] for row in requested} != set(a.only):
        p.error("full build manifest must contain every requested candidate")
    if a.verify_existing:
        receipt = verify_results(a.trial, requested, a.native_runner)
        (a.trial / "validation-complete.json").write_text(json.dumps(receipt, indent=2) + "\n")
        print(f"Verified existing evidence for {receipt['expected_parameters']} parameters", flush=True)
        return
    for mode in ("native", "controls", "kat"):
        if (a.trial / f"validated-{mode}").exists():
            p.error("validation outputs already exist")
    def run(script, *arguments):
        subprocess.run([sys.executable, str(tools / script), *map(str, arguments)],
                       check=True)
    run("prepare_repair_trial.py", "--source", source,
        "--build-report", a.build_report, "--output", a.trial,
        "--only", *a.only, "--build-existing")
    build_report = a.trial / "build.json"
    for mode, runner in (("native", a.native_runner), ("controls", a.control_runner)):
        run("test_ngcc.py", "--build-report", build_report, "--source", source,
            "--output", a.trial / f"validated-{mode}", "--runner", runner,
            "--mode", mode, "--only", *a.only, "--workers", 1)
    run("test_ngcc_kats.py", "--build-report", build_report, "--source", source,
        "--output", a.trial / "validated-kat", "--only", *a.only, "--workers", 1)
    receipt = verify_results(a.trial, requested, a.native_runner)
    (a.trial / "validation-complete.json").write_text(
        json.dumps(receipt, indent=2) + "\n")
    print(f"Validated {receipt['expected_parameters']} parameters in all three modes", flush=True)


if __name__ == "__main__":
    main()
