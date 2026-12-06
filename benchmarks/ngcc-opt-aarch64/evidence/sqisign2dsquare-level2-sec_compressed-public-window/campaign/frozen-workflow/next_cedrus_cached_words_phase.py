"""Separate cached leaf-word preparation, acceptance and publication."""
import json
import os
import subprocess
import sys

phase = sys.argv[1]
assert phase in ("build", "validate", "publish")
os.environ["PQF_CEDRUS160_ROUND"] = "r58"
from next_pair import H, PY, paths, reference, candidate
from next_cedrus_verify import prepare
from next_publish import publish

name = "cedrus160f"
_, _, lane = paths(name)
if phase == "build":
    subprocess.run([PY, "-B", H / "next_setup_cedrus_cached_words.py"], check=True)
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
print("CEDRUS CACHED WORDS PHASE FINISHED", phase, flush=True)
