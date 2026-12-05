"""Ordinary parent build for one accepted ZC overlay with admitted children."""
import json
from pathlib import Path
import subprocess
import sys
import time
from review_completed import load, sha, HERE, REPO

name = sys.argv[1]
entry = next(e for e in load(HERE / "agents.json")["agents"] if e["name"] == name)
parent = load(HERE / (name + "-parent-review.json"))
assert parent["parent_source_gate"] == parent["parent_timing_gate"] == "PASS"
assert load(HERE / (name + "-parent-api.json"))["status"] == "PASS"
for side in ("installed", "candidate"):
    assert load(HERE / (name + "-" + side + "-oracle.json"))["status"] == "PASS"
for relative, digest in parent["patch_outputs_sha256"].items():
    assert sha(REPO / relative) == digest
out = HERE / (name + "-parent-build")
out.mkdir(exist_ok=True)
argv = [sys.executable, "-B", str(REPO / "tools/arm_optimization.py"), "build",
        "--id", entry["candidate_id"], "--parameter", entry["parameter"], "--jobs", "1",
        "--work", str(out / "work"), "--output", str(out / "build")]
(out / "build-command.json").write_text(json.dumps(dict(argv=argv, cwd=str(REPO)), indent=2) + "\n")
started = time.monotonic()
with (out / "build-output.txt").open("wb") as log:
    result = subprocess.run(argv, cwd=REPO, stdout=log, stderr=subprocess.STDOUT)
(out / "build-exit.json").write_text(json.dumps(dict(exit=result.returncode,
    elapsed_s=time.monotonic() - started), indent=2) + "\n")
print(json.dumps(dict(parameter=entry["parameter"], build_exit=result.returncode,
                     log=str(out / "build-output.txt"))))
raise SystemExit(result.returncode)
