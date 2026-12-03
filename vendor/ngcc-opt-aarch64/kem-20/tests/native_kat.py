#!/usr/bin/env python3
"""Generate full native KATs with the scalar module and compare optimized bytes."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "tools"))
from arm_optimization import sha, write


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--build-report", type=Path, required=True)
    p.add_argument("--harness", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--count", type=int, default=100)
    args = p.parse_args()
    assert not args.output.exists() and args.count >= 100
    args.output.mkdir(parents=True)
    report = json.loads(args.build_report.read_text())
    profiles = {(r["parameter"], r["mode"], r["kind"]): r for r in report["profiles"]}
    results = []
    for label, mode in sorted({(r["parameter"], r["mode"]) for r in report["profiles"]}):
        folder = args.output / f"{label}-{mode}"
        folder.mkdir()
        commands = []
        for kind in ("baseline", "optimized"):
            module = profiles[label, mode, kind]
            assert sha(module["path"]) == module["sha256"]
            dest = folder / kind
            dest.mkdir()
            command = [str(args.harness), "--count", str(args.count), "--timeout", "0",
                       "--out-dir", str(dest)]
            if kind == "optimized":
                command += ["--kat-dir", str(folder / "baseline")]
            command.append(module["path"])
            log = folder / f"{kind}.log"
            with log.open("w") as file:
                code = subprocess.run(command, stdout=file, stderr=subprocess.STDOUT).returncode
            assert code == (2 if kind == "baseline" else 0), (label, mode, kind, code)
            commands.append({"kind": kind, "command": command, "exit_code": code,
                             "log_sha256": sha(log), "module_sha256": module["sha256"]})
        files = sorted((folder / "baseline").glob("*.txt"))
        assert len(files) == 1
        reference = files[0]
        optimized = folder / "optimized" / reference.name
        assert reference.read_bytes() == optimized.read_bytes(), (label, mode)
        results.append({"parameter": label, "mode": mode, "status": "pass",
                        "records": args.count, "commands": commands,
                        "kat_sha256": sha(reference), "kat_bytes": reference.stat().st_size})
        print(label, mode, "full byte KAT pass", flush=True)
    write(args.output / "results.json", {"schema": 1, "results": results,
          "harness_sha256": sha(args.harness), "build_report_sha256": sha(args.build_report),
          "reference": "Native FIPS202 scalar KAT generation, not submitted API_PKC SM3 KATs"})


if __name__ == "__main__":
    main()
