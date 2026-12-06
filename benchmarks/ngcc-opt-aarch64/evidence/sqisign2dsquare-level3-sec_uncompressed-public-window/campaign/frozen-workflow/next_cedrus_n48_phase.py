"""Freeze disjoint N48 profiles under the shared publication lock."""
import fcntl
import json
import subprocess
import sys
from next_pair import H, PY, paths, reference, candidate
from next_cedrus_verify import prepare
from next_publish import publish

phase, name = sys.argv[1:]
assert phase in ("build", "validate", "publish") and name == "cedrus384s"
identity, _, lane = paths(name)
assert lane.name.endswith("r45")
if phase == "build":
    with (H.parent / "main-publication.lock").open("a+b") as lease:
        fcntl.flock(lease, fcntl.LOCK_EX)
        subprocess.run([PY, "-B", H / "next_setup_cedrus.py", name], check=True)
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
print("CEDRUS N48 PHASE FINISHED", phase, name, flush=True)
