"""Separate Alpha preparation and acceptance from serialized publication."""
import json
import fcntl
import os
import subprocess
import sys

phase, name, variant = sys.argv[1:]
assert phase in ("build", "validate", "publish")
assert variant in ("batch", "partial")
if variant == "partial":
    assert name in ("alpha160s", "alpha256s")
    os.environ["PQF_ALPHA_S_ROUND"] = "r50" if name == "alpha160s" else "r51"
else:
    assert name in ("alpha256f", "alpha384f", "alpha384s", "alpha512f", "alpha512s")

from next_pair import H, PY, paths, reference, candidate
from next_cedrus_verify import prepare
from next_publish import publish

identity, _, lane = paths(name)
if phase == "build":
    setup = "next_setup_alpha_s_partial.py" if variant == "partial" else "next_setup_alpha.py"
    with (H.parent / "main-publication.lock").open("a+b") as lease:
        fcntl.flock(lease, fcntl.LOCK_EX)
        subprocess.run([PY, "-B", H / setup, name], check=True)
    reference(name)
    candidate(name)
    candidate(name, current=True)
elif phase == "validate":
    assert (lane / "current/build" / (identity + ".build.json")).exists()
    prepare(name)
    subprocess.run([PY, "-B", H / "next_cedrus_measure.py", name], check=True)
else:
    assert (lane / "workflow-sha256.json").exists()
    if json.loads((lane / "timing-review.json").read_text())["decision"] == "PROMOTE":
        publish(name)
        subprocess.run([PY, "-B", H / "next_cedrus_main.py", name], check=True)
print("ALPHA PHASE FINISHED", phase, name, variant, flush=True)
