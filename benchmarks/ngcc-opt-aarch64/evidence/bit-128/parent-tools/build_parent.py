"""Apply byte-exact reviewed overlays, then build with shared native admission."""
import json
from pathlib import Path
import subprocess
import sys
import time
from review_signatures import patch_outputs, load, HERE, REPO
from review_api_samples import sha

name = sys.argv[1]
entry = next(e for e in load(HERE / "agents.json")["agents"] if e["name"] == name)
parent = load(HERE / (name + "-parent-review.json"))
assert parent["decision"] == "PROMOTE"
assert all(parent[k] == "PASS" for k in ("parent_source_gate", "parent_evidence_gate",
    "parent_correctness_gate", "parent_timing_gate"))
lane = Path(entry["lane"])
sealed = lane / "sealed" if name == "bit128" else lane
outputs = patch_outputs(sealed / "promotion.patch")
assert set(outputs) == set(parent["patch_outputs_sha256"])
for relative, content in outputs.items():
    assert __import__("hashlib").sha256(content).hexdigest() == parent["patch_outputs_sha256"][relative]
    path = REPO / relative
    assert not path.exists() or path.read_bytes() == content
for relative, content in outputs.items():
    path = REPO / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        with path.open("xb") as stream:
            stream.write(content)
    assert sha(path) == parent["patch_outputs_sha256"][relative]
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
    elapsed_s=time.monotonic()-start), indent=2) + "\n")
print(json.dumps(dict(name=name, exit=result.returncode, log=str(out / "build-output.txt"))))
raise SystemExit(result.returncode)
