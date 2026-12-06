"""Gate cached Cedrus160s preparation, measurement and publication separately."""
import json
import os
import subprocess
import sys

phase = sys.argv[1]
assert len(sys.argv) == 2 and phase in ("build", "validate", "publish")
os.environ["PQF_CEDRUS_S_ROUND"] = "r61"
from next_pair import H, PY, paths, reference, candidate
from next_cedrus_verify import prepare
from next_publish import publish

name = "cedrus160s"
_, _, lane = paths(name)
if phase == "build":
    subprocess.run([PY, "-B", H / "next_setup_cedrus_s_cached_words.py"], check=True)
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
print("CEDRUS160S CACHED WORDS PHASE FINISHED", phase, flush=True)
