"""Rebuild reviewed frozen inputs with the unchanged ordinary ARM builder."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "four-worker-budget"))
import budget
os.environ["PQF_THREE_SLOT_BUDGET"] = str(budget.BUDGET)
budget.install()
name, identity, parameter, root_arg = sys.argv[1:]
root = Path(root_arg)
out = HERE / (name + "-parent-build")
out.mkdir(exist_ok=True)
sys.path.insert(0, str(root / "tools"))
spec = importlib.util.spec_from_file_location("ordinary_arm", root / "tools/arm_optimization.py")
arm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(arm)
def checked(argv, **kwargs):
    return budget.run(argv, check=True, stdout=subprocess.PIPE, **kwargs).stdout
arm.subprocess.check_output = checked
argv = [sys.executable, "-B", __file__, name, identity, parameter, str(root)]
(out / "build-command.json").write_text(json.dumps({"argv":argv,"cwd":str(root),"builder":"unchanged tools/arm_optimization.py build","jobs":1})+"\n")
start = time.monotonic()
try:
    arm.build(identity, [parameter], out / "work", out / "build", jobs=1)
except BaseException:
    (out / "build-exit.json").write_text(json.dumps({"exit":1,"elapsed_s":time.monotonic()-start})+"\n")
    raise
(out / "build-exit.json").write_text(json.dumps({"exit":0,"elapsed_s":time.monotonic()-start})+"\n")
print(json.dumps({"name":name,"root":str(root),"exit":0}))
