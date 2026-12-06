#!/usr/bin/env python3
"""Verify a pinned COMPASS build against reference and predecessor libraries."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
TESTS = Path(__file__).resolve().parent
OVERLAY = TESTS.parent
sys.path.insert(0, str(ROOT / "tools"))
from benchmark_arm_optimization import kat_command

sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--build-report", type=Path, required=True)
    p.add_argument("--predecessor-plan", type=Path, required=True)
    p.add_argument("--baseline", type=Path, required=True)
    p.add_argument("--harness", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    a.output = a.output.resolve()
    if a.output.exists() or a.output.is_relative_to(ROOT):
        p.error("use a fresh evidence directory outside the repository")
    report = json.loads(a.build_report.read_text())
    assert report["id"] == "kem-11" and report["build_exit"] == 0
    assert all(sha(ROOT / path) == digest for path, digest in report["inputs_sha256"].items())
    old = {r["label"]: r for r in json.loads(a.predecessor_plan.read_text())["profiles"]}
    a.output.mkdir(parents=True)
    pins = {str(path): sha(path) for path in TESTS.iterdir() if path.is_file()}
    def run(command, name, cwd=ROOT):
        with (a.output / (name + ".log")).open("w") as log:
            subprocess.run(list(map(str, command)), cwd=cwd, stdout=log,
                           stderr=subprocess.STDOUT, check=True)
        print(name, "PASS", flush=True)
    verifier = a.output / "verify"
    stream = a.output / "stream"
    run(["clang", "-O2", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing",
         TESTS / "verify.c", TESTS / "abi.S", "-o", verifier], "build-verifier")
    run(["clang", "-O2", "-std=gnu11", "-UNDEBUG", "-I" + str(OVERLAY),
         TESTS / "stream_matrix4_check.c", "-o", stream], "build-stream")
    rows = []
    for row in report["modules"]:
        label = row["parameter"]
        candidate = a.build_report.parent / "modules" / row["path"]
        reference = a.baseline / row["path"]
        predecessor = Path(old[label]["optimized_path"])
        assert sha(candidate) == row["sha256"]
        assert sha(predecessor) == old[label]["sha256"]
        run([stream, candidate], label + "-forced-stream")
        transcript = a.output / (label + ".bin")
        run([verifier, int(label.split("-")[-1]), reference, predecessor,
             candidate, transcript], label + "-independent")
        kat_output = a.output / (label + "-kat")
        kat_output.mkdir()
        kat = kat_command(kat_output / "work", "kem-11", label, candidate,
                          a.harness, kat_output)
        assert kat["status"] == "pass", (label, kat)
        rows.append({"parameter": label, "candidate_sha256": sha(candidate),
                     "reference_sha256": sha(reference),
                     "predecessor_sha256": sha(predecessor),
                     "transcript_sha256": sha(transcript), "kat": kat})
    assert all(sha(ROOT / path) == digest for path, digest in report["inputs_sha256"].items())
    assert all(sha(Path(path)) == digest for path, digest in pins.items())
    (a.output / "results.json").write_text(json.dumps({
        "status": "pass", "build_sha256": sha(a.build_report),
        "predecessor_plan_sha256": sha(a.predecessor_plan),
        "verifier_sha256": sha(verifier), "stream_sha256": sha(stream),
        "test_source_sha256": pins, "results": rows}, indent=2) + "\n")

if __name__ == "__main__":
    main()
