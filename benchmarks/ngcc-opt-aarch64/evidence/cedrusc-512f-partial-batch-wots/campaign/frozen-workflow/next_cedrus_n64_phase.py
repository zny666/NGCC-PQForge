"""Separate N64 partial batching preparation, verification and publication."""
import json
import subprocess
import sys
from next_pair import H, PY, paths, reference, candidate
from next_cedrus_verify import prepare
from next_publish import publish

phase, name = sys.argv[1:]
assert phase in ("build", "validate", "publish") and name in ("cedrus512f","cedrus512s")
_, _, lane = paths(name)
if phase == "build":
    subprocess.run([PY, "-B", H / "next_setup_cedrus_n64_partial.py", name], check=True)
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
print("CEDRUS N64 PHASE FINISHED", phase, name, flush=True)
