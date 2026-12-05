"""Run the inspected AES/OpenSSL and exact API checks on parent-built code."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
LANE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/greatwall128f-breadth-r02")
source = (LANE / "check.py").read_text()
old = 'C.CDLL(str(L / side / "build/modules/sign-13/lib/libGreatWall128f.so"))'
assert source.count(old) == 1
source = source.replace(old, "C.CDLL(paths[side])", 1)
definitions = source[:source.index("\nlibs = [load(s)")]
namespace = {"__file__": str(LANE / "check.py")}
exec(compile(definitions, str(LANE / "check.py"), "exec"), namespace)
namespace["L"] = HERE / "greatwall128f-parent-build"
namespace["paths"] = {
    "installed": str(LANE / "installed/build/modules/sign-13/lib/libGreatWall128f.so"),
    "candidate": str(HERE / "greatwall128f-parent-build/build/modules/sign-13/lib/libGreatWall128f.so"),
}
libs = [namespace["load"](s) for s in ("installed", "candidate")]
result = {"oracle": namespace["oracle"](libs), "api": namespace["api"](libs), "pass": True}
(namespace["L"] / "correctness.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result))
