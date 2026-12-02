#!/usr/bin/env python3
"""Verify completed per-parameter results while their mixed coordinators continue."""
import argparse
import ctypes
import hashlib
import json
from pathlib import Path

from validate_repair_trial import verify_results


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--trial", type=Path, required=True)
    p.add_argument("--build-report", type=Path, required=True)
    p.add_argument("--native-runner", type=Path, required=True)
    p.add_argument("--native-directory", required=True)
    p.add_argument("--controls-directory", required=True)
    p.add_argument("--kat-directory", required=True)
    p.add_argument("--only", nargs="+", required=True)
    p.add_argument("--instances", nargs="+",
                   help="Select exact module stems within the requested candidates")
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists() or len(a.only) != len(set(a.only)):
        p.error("use unique candidates and a fresh receipt path")
    full = json.loads(a.build_report.read_text())
    requested = [row for row in full["candidates"] if row["id"] in a.only]
    if {row["id"] for row in requested} != set(a.only):
        p.error("candidate absent from full manifest")
    if a.instances:
        if len(a.instances) != len(set(a.instances)):
            p.error("instance names must be unique")
        selected = set(a.instances)
        requested = [{**row, "libraries": [module for module in row["libraries"]
                                          if Path(module).stem.removeprefix("lib") in selected]}
                     for row in requested]
        found = {Path(module).stem.removeprefix("lib")
                 for row in requested for module in row["libraries"]}
        if found != selected or any(not row["libraries"] for row in requested):
            p.error("instances must exist in every selected candidate")
    source = (a.trial / "source").resolve()
    modes = {"native": a.native_directory, "controls": a.controls_directory,
             "kat": a.kat_directory}
    records, origins, candidates = {mode: [] for mode in modes}, [], []
    for row in requested:
        modules = []
        for original in row["libraries"]:
            module = source / row["id"] / "lib" / Path(original).name
            library = ctypes.CDLL(str(module))
            library.ngcc_build_flags.restype = ctypes.c_char_p
            actual = library.ngcc_build_flags().decode()
            if not actual.startswith(full["cflags"]):
                raise ValueError("compiled flags differ from full manifest")
            modules.append(str(module))
            for mode, directory in modes.items():
                path = a.trial / directory / f"{row['id']}.{module.stem}.{mode}.json"
                data = path.read_bytes()
                result = json.loads(data)
                if (result.get("mode", mode if mode == "kat" else None) != mode or
                        result["module_sha256"] != hashlib.sha256(module.read_bytes()).hexdigest() or
                        result["exit"]):
                    raise ValueError("parameter evidence incomplete, failed, or stale")
                if mode == "kat" and any(result.get(key) != full[key]
                                         for key in ("source_commit", "architecture")):
                    raise ValueError("KAT provenance differs")
                records[mode].append(result)
                origins.append({"path": str(path.resolve()),
                                "sha256": hashlib.sha256(data).hexdigest()})
        candidates.append({**row, "libraries": modules, "build_exit": 0,
                           "evidence_basis": "existing modules with full flags and completed per-parameter results"})
    a.output.mkdir(parents=True)
    (a.output / "source").symlink_to(source, target_is_directory=True)
    (a.output / "build.json").write_text(json.dumps({
        **full, "candidates": candidates, "source_origin": str(source),
        "scope": "Recovered exact module evidence; no build or test rerun"}, indent=2) + "\n")
    for mode, rows in records.items():
        directory = a.output / f"validated-{mode}"
        directory.mkdir()
        (directory / f"{mode}.json").write_text(json.dumps({
            "source_commit": full["source_commit"], "architecture": full["architecture"],
            "mode": mode, "results": rows}, indent=2) + "\n")
    receipt = verify_results(a.output, requested, a.native_runner)
    (a.output / "validation-complete.json").write_text(json.dumps(receipt, indent=2) + "\n")
    (a.output / "parameter-origins.json").write_text(json.dumps(origins, indent=2) + "\n")
    print(f"Verified {receipt['expected_parameters']} completed parameter records in three modes")


if __name__ == "__main__":
    main()
