"""Install only independently reviewed exact snapshot bytes and build O2."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
name = sys.argv[1]
entry = next(x for x in json.loads((HERE / "agents.json").read_bytes())["agents"] if x["name"] == name)
parent = json.loads((HERE / (name + "-parent-review.json")).read_bytes())
assert parent["decision"] == "PROMOTE"
assert all(parent[k] == "PASS" for k in ("parent_source_gate", "parent_evidence_gate", "parent_timing_gate"))
accepted = json.loads(Path(parent["accepted_build_path"]).read_bytes())
snapshot = Path(accepted["source_snapshot"])
for relative, expected in parent["patch_outputs_sha256"].items():
    data = (snapshot / relative).read_bytes()
    assert hashlib.sha256(data).hexdigest() == expected
    destination = REPO / relative
    if destination.exists():
        old = subprocess.check_output(["git", "show", "HEAD:" + relative], cwd=REPO)
        assert destination.read_bytes() in (old, data)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)
out = HERE / (name + "-parent-build")
out.mkdir(exist_ok=True)
argv = [sys.executable, "-B", str(REPO / "tools/arm_optimization.py"), "build",
        "--id", entry["candidate_id"], "--parameter", entry["parameter"], "--jobs", "1",
        "--work", str(out / "work"), "--output", str(out / "build")]
(out / "build-command.json").write_text(json.dumps(dict(argv=argv, cwd=str(REPO)), indent=2) + "\n")
start = time.monotonic()
with (out / "build-output.txt").open("wb") as log:
    result = subprocess.run(argv, cwd=REPO, stdout=log, stderr=subprocess.STDOUT)
(out / "build-exit.json").write_text(json.dumps(dict(exit=result.returncode,
    elapsed_s=time.monotonic() - start), indent=2) + "\n")
print(json.dumps(dict(name=name, exit=result.returncode, log=str(out / "build-output.txt"))))
raise SystemExit(result.returncode)
