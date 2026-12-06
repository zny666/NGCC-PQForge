#!/usr/bin/env python3
"""Replay upstream KAT recipes against existing modules without rebuilding."""
import argparse
import concurrent.futures
import hashlib
import json
from pathlib import Path
import shlex
import subprocess
import tempfile


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--build-report", type=Path, required=True)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--workers", type=int, default=1)
    p.add_argument("--only", nargs="+")
    p.add_argument("--exclude", nargs="+", default=[])
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh output directory")
    report = json.loads(a.build_report.read_text())
    available = {r["id"] for r in report["candidates"]}
    missing = set(a.only or []) - available
    if missing:
        p.error("build report lacks requested candidates: " + ", ".join(sorted(missing)))
    source = a.source.resolve()
    harness = source / "bin/ngcc_kat"
    harness_hash = sha(harness)
    candidates = [r for r in report["candidates"]
                  if (not a.only or r["id"] in a.only) and r["id"] not in a.exclude]
    if not candidates or any(not r["libraries"] for r in candidates):
        p.error("KAT validation requires candidates with built parameter modules")
    a.output.mkdir(parents=True)

    def candidate(row):
        identity = row["id"]
        directory = source / identity
        records = []
        for module_text in row["libraries"]:
            module = Path(module_text).resolve()
            instance = module.stem.removeprefix("lib")
            recipe_log = a.output / f"{identity}.{module.stem}.recipe.log"
            # -n expands parameter-specific KAT options; no compilation is performed.
            with recipe_log.open("w") as log:
                code = subprocess.run(["make", "-n", f"test-{instance}", "NGCC_TESTFLAGS=--timeout 0"],
                                      cwd=directory, stdout=log, stderr=subprocess.STDOUT).returncode
            if code:
                raise RuntimeError(f"KAT recipe failed: {recipe_log}")
            lines = [line for line in recipe_log.read_text().splitlines()
                     if line.startswith("../bin/ngcc_kat ")]
            if len(lines) != 1:
                raise RuntimeError(f"expected one direct KAT recipe: {recipe_log}")
            # Only the executable arguments are used, never the shell recipe body.
            command = shlex.split(lines[0].split(" > ", 1)[0])
            if command[-1] != f"lib/{module.name}":
                raise RuntimeError(f"KAT recipe module mismatch: {recipe_log}")
            command[0], command[-1] = str(harness), str(module)
            expected_result_label = (command[command.index("--label") + 1]
                                     if "--label" in command else instance)
            before = sha(module)
            manifest = directory / command[command.index("--kat-sha") + 1] if "--kat-sha" in command else None
            manifest_hash = sha(manifest) if manifest else None
            log = a.output / f"{identity}.{module.stem}.kat.log"
            generated = []
            with tempfile.TemporaryDirectory(prefix="generated-", dir=a.output) as folder:
                command[command.index("--out-dir") + 1] = folder
                with log.open("w") as out:
                    code = subprocess.run(command, cwd=directory, stdout=out,
                                          stderr=subprocess.STDOUT).returncode
                for path in sorted(Path(folder).rglob("*")):
                    if path.is_file():
                        generated.append({"file": str(path.relative_to(folder)), "bytes": path.stat().st_size,
                                          "sha256": sha(path)})
            results = [line for line in log.read_text(errors="replace").splitlines()
                       if line.startswith("RESULT ")]
            if not results:
                results = [f"RESULT {identity} {instance} PROCESSFAIL exit={code}"]
                with log.open("a") as out:
                    out.write("\n" + results[0] + "\n")
            intact = (sha(module) == before and sha(harness) == harness_hash
                      and (manifest is None or sha(manifest) == manifest_hash))
            record = {"id": identity, "module": str(module), "module_sha256": before if intact else None,
                      "architecture": report["architecture"], "source_commit": report["source_commit"],
                      "harness_sha256": harness_hash, "manifest_sha256": manifest_hash,
                      "exit": code, "results": results, "log": str(log),
                      "expected_result_label": expected_result_label,
                      "generated_files": generated, "evidence_intact": intact}
            (a.output / f"{identity}.{module.stem}.kat.json").write_text(json.dumps(record, indent=2) + "\n")
            records.append(record)
            print(results[-1], flush=True)
        return records

    with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:
        records = [r for group in pool.map(candidate, candidates) for r in group]
    (a.output / "kat.json").write_text(json.dumps({
        "source_commit": report["source_commit"], "architecture": report["architecture"],
        "mode": "kat", "existing_modules_only": True, "results": records}, indent=2) + "\n")


if __name__ == "__main__":
    main()
