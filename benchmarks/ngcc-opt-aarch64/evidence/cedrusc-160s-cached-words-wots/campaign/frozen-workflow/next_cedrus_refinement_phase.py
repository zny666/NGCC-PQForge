"""Separate frozen build preparation from fully gated refinement acceptance."""
import json
import os
import subprocess
import sys

phase, name = sys.argv[1:]
assert phase in ("build", "validate", "publish")
assert name in ("cedrus160f", "cedrus160s", "cedrus256s")
if name == "cedrus160f":
    os.environ["PQF_CEDRUS160_ROUND"] = "r32"
else:
    os.environ["PQF_CEDRUS_S_ROUND"] = "r38" if name == "cedrus160s" else "r39"
from next_pair import H, PY, paths, reference, candidate
from next_cedrus_verify import prepare
from next_publish import publish

_, _, lane = paths(name)
if phase == "build":
    setup = "next_setup_cedrus_packed.py" if name == "cedrus160f" else "next_setup_cedrus_partial.py"
    args = [] if name == "cedrus160f" else [name]
    subprocess.run([PY, "-B", H / setup, *args], check=True)
    reference(name)
    candidate(name)
    candidate(name, current=True)
elif phase == "validate":
    assert (lane / "current/build/sign-03.build.json").exists()
    prepare(name)
    subprocess.run([PY, "-B", H / "next_cedrus_measure.py", name], check=True)
else:
    assert (lane / "workflow-sha256.json").exists()
    if json.loads((lane / "timing-review.json").read_text())["decision"] == "PROMOTE":
        publish(name)
        subprocess.run([PY, "-B", H / "next_cedrus_main.py", name], check=True)
print("CEDRUS REFINEMENT PHASE FINISHED", phase, name, flush=True)
