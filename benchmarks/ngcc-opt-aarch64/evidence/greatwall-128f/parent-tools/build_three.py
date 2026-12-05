"""Normal build coordinator; native subprocesses use sitecustomize admission."""
import json
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/bytedance/dev/PQForge")
cases = {"greatwall128f": ("sign-13", "GreatWall128f"),
         "lynxer160f": ("sign-14", "Lynxer-160f"),
         "tins128": ("sign-29", "Tins128")}
name = sys.argv[1]
identity, parameter = cases[name]
out = HERE / (name + "-parent-build")
out.mkdir(exist_ok=True)
argv = ["/opt/homebrew/bin/python3.12", "-B", str(REPO / "tools/arm_optimization.py"),
        "build", "--id", identity, "--parameter", parameter, "--work", str(out / "work"),
        "--output", str(out / "build"), "--jobs", "1"]
(out / "build-command.json").write_text(json.dumps({"argv": argv, "cwd": str(REPO),
                                                    "native_slots": 4}, indent=2) + "\n")
start = time.monotonic()
with (out / "build-output.txt").open("wb") as log:
    result = subprocess.run(argv, cwd=REPO, stdout=log, stderr=subprocess.STDOUT)
(out / "build-exit.json").write_text(json.dumps({"exit": result.returncode,
                                                "elapsed_s": time.monotonic() - start}, indent=2) + "\n")
print(json.dumps({"parameter": parameter, "build_exit": result.returncode,
                  "output": str(out / "build-output.txt")}))
raise SystemExit(result.returncode)
