"""Run parent API and ABI commands without holding a coordinator slot."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
BASE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume")
sys.path.insert(0, str(HERE.parent / "four-worker-budget"))
import budget

cases = {"greatwall128f": ("sign-13", "GreatWall128f"),
         "lynxer160f": ("sign-14", "Lynxer-160f"),
         "tins128": ("sign-29", "Tins128")}
name = sys.argv[1]
identity, parameter = cases[name]
lane = BASE / (name + "-breadth-r02")
out = HERE / (name + "-parent-build")
module = out / f"build/modules/{identity}/lib/lib{parameter}.so"
installed = (lane / (f"build-installed/modules/{identity}/lib/lib{parameter}.so" if name == "lynxer160f"
                     else f"installed/build/modules/{identity}/lib/lib{parameter}.so"))
commands = [
    ("symbols", ["nm", "-g", str(module)]),
    ("dependencies", ["otool", "-L", str(module)]),
]
if name == "greatwall128f":
    commands.insert(0, ("public-api", ["/opt/homebrew/bin/python3.12", "-B", str(HERE / "greatwall_parent_check.py")]))
elif name == "lynxer160f":
    commands[:0] = [("public-api", [str(lane / "api-test"), str(installed), str(module)]),
                    ("kernel-oracle", [str(lane / "kernel-test"), str(installed), str(module)])]
else:
    commands.insert(0, ("public-api", [str(lane / "api-parity-r1"), str(installed), str(module)]))
receipts = []
for label, argv in commands:
    with (out / (label + ".txt")).open("wb") as stream:
        proc = budget.native_run(argv, cwd=out, stdout=stream, stderr=subprocess.STDOUT)
    rec = {"argv": argv, "cwd": str(out), "exit": proc.returncode, "log": label + ".txt"}
    (out / (label + ".command.json")).write_text(json.dumps(rec, indent=2) + "\n")
    receipts.append(rec)
    assert proc.returncode == 0, rec
(out / "commands.json").write_text(json.dumps(receipts, indent=2) + "\n")
print(json.dumps({"parameter": parameter, "commands": len(receipts), "exit": 0}))
