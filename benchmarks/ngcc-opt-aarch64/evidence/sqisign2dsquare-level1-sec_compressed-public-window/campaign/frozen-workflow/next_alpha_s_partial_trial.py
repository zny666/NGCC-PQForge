"""Fully gate and time partial-group refinements of accepted Alpha s profiles."""
import json
import os
import subprocess
import sys

name = sys.argv[1]
assert name in ("alpha160s", "alpha256s")
os.environ["PQF_ALPHA_S_ROUND"] = "r50" if name == "alpha160s" else "r51"
from next_pair import H, PY, paths, reference, candidate
from next_cedrus_verify import prepare
from next_publish import publish

subprocess.run([PY, "-B", H / "next_setup_alpha_s_partial.py", name], check=True)
reference(name)
candidate(name)
candidate(name, current=True)
prepare(name)
subprocess.run([PY, "-B", H / "next_cedrus_measure.py", name], check=True)
_, _, lane = paths(name)
if json.loads((lane / "timing-review.json").read_text())["decision"] == "PROMOTE":
    publish(name)
    subprocess.run([PY, "-B", H / "next_cedrus_main.py", name], check=True)
print("ALPHA S PARTIAL FINISHED", name, flush=True)
