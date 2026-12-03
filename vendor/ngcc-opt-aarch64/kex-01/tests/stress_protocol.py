"""Long deterministic protocol comparison; timings are exploratory only."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--runner", type=Path, required=True)
p.add_argument("--baseline", type=Path, required=True)
p.add_argument("--optimized", type=Path, required=True)
p.add_argument("--parameter", choices=("128", "256", "512"), required=True)
p.add_argument("--samples", type=int, default=10000)
p.add_argument("--output", type=Path, required=True)
a = p.parse_args()
if a.output.exists():
    p.error("use a fresh evidence directory")
a.output.mkdir(parents=True)
records = []
data = {}
env = dict(os.environ)
for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    env[key] = "1"
for kind, root in (("baseline", a.baseline), ("optimized", a.optimized)):
    module = root / f"kex-01/lib/libADKEX-{a.parameter}.so"
    raw = a.output / f"{kind}.json"
    command = [str(a.runner), "speed-cpu", str(module), str(a.samples), str(raw), "56"]
    with (a.output / f"{kind}.log").open("w") as log:
        code = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, env=env).returncode
    records.append({"kind": kind, "command": command, "exit_code": code,
                    "module_sha256": hashlib.sha256(module.read_bytes()).hexdigest()})
    if code == 0:
        data[kind] = json.loads(raw.read_text())
passed = len(data) == 2 and all(
    row.get("validation") == "pass" and row.get("samples") == a.samples
    for row in data.values())
passed = passed and data["baseline"]["public_case_fnv1a64"] == data["optimized"]["public_case_fnv1a64"]
result = {"status": "pass" if passed else "failed", "qualified": False,
          "parameter": a.parameter, "samples": a.samples, "records": records,
          "purpose": "correctness stress; concurrent workload, not qualification",
          "runner_sha256": hashlib.sha256(a.runner.read_bytes()).hexdigest()}
(a.output / "result.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result))
raise SystemExit(0 if passed else 1)
