"""Parent normal build; coordinator subprocesses receive shared admission."""
import json
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
name = sys.argv[1]
cases = {"cheetah128": ("kem-09", "Cheetah128"),
         "weaver128": ("kem-39", "WeaverKEM-128"),
         "bwkem128": ("kem-08", "BW_KEM_C128")}
identity, parameter = cases[name]
out = HERE / (name + "-parent-build")
out.mkdir(exist_ok=True)
argv = [sys.executable, "-B", str(REPO / "tools/arm_optimization.py"),
        "build", "--id", identity, "--parameter", parameter, "--jobs", "1",
        "--work", str(out / "work"), "--output", str(out / "build")]
(out / "build-command.json").write_text(json.dumps({"argv": argv, "cwd": str(REPO)}, indent=2) + "\n")
started = time.monotonic()
with (out / "build-output.txt").open("wb") as log:
    command = subprocess.run(argv, cwd=REPO, stdout=log, stderr=subprocess.STDOUT)
(out / "build-exit.json").write_text(json.dumps(
    {"exit": command.returncode, "elapsed_s": time.monotonic() - started}, indent=2) + "\n")
print(json.dumps({"parameter": parameter, "build_exit": command.returncode,
                  "log": str(out / "build-output.txt")}))
raise SystemExit(command.returncode)
