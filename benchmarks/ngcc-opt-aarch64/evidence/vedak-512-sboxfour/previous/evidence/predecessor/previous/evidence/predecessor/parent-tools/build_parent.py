"""Run ordinary parent hash overlay builds with admitted child commands."""
import json
from pathlib import Path
import subprocess
import sys
import time
from review_samples import sha

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
name = sys.argv[1]
entries = json.loads((HERE / "agents.json").read_text())["agents"]
entry = next(row for row in entries if row["name"] == name)
identity, parameter = entry["candidate_id"], entry["parameter"]
parent_review = json.loads((HERE / (name + "-parent-review.json")).read_text())
assert parent_review["parent_source_gate"] == parent_review["parent_timing_gate"] == "PASS"
for relative, digest in parent_review["patch_outputs_sha256"].items():
    assert sha(REPO / relative) == digest, relative
out = HERE / (name + "-parent-build")
out.mkdir(exist_ok=True)
argv = [sys.executable, "-B", str(REPO / "tools/arm_optimization.py"), "build",
        "--id", identity, "--parameter", parameter, "--jobs", "1",
        "--work", str(out / "work"), "--output", str(out / "build")]
(out / "build-command.json").write_text(json.dumps(
    {"argv": argv, "cwd": str(REPO)}, indent=2) + "\n")
started = time.monotonic()
with (out / "build-output.txt").open("wb") as log:
    command = subprocess.run(argv, cwd=REPO, stdout=log, stderr=subprocess.STDOUT)
(out / "build-exit.json").write_text(json.dumps(
    {"exit": command.returncode, "elapsed_s": time.monotonic() - started}, indent=2) + "\n")
print(json.dumps({"parameter": parameter, "build_exit": command.returncode,
                  "log": str(out / "build-output.txt")}))
raise SystemExit(command.returncode)
