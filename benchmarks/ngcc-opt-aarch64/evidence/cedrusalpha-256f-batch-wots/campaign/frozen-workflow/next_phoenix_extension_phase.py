"""Prepare a frozen Phoenix extension, then gate its acceptance separately."""
import json
import subprocess
import sys
from next_pair import H, PY, paths, reference, candidate, formal, run
from next_phoenix_verify import prepare, check
from next_review import review, closure
from next_publish import publish

phase, name = sys.argv[1:]
assert phase in ("build", "validate", "publish")
_, _, lane = paths(name)
assert lane.name.endswith("r43")
if phase == "build":
    subprocess.run([PY, "-B", H / "next_setup_phoenix_extension.py", name], check=True)
    reference(name)
    candidate(name)
    candidate(name, current=True)
elif phase == "validate":
    assert (lane / "current/build/sign-19.build.json").exists()
    prepare(name)
    formal(name)
    review(name)
    check(name, bound=True)
    check(name, "current", True)
    run(lane, "current-provenance", [PY, "-B", H / "next_current_receipt.py", name])
    run(lane, "reference-closure", [PY, "-B", H / "next_reference_closure.py", name])
    promote = json.loads((lane / "timing-review.json").read_text())["decision"] == "PROMOTE"
    if promote:
        candidate(name, parent=True)
        check(name, "parent", True)
        closure(name)
    run(lane, "archive-workflow", [PY, "-B", H / "next_archive_trial.py", name])
else:
    assert (lane / "workflow-sha256.json").exists()
    promote = json.loads((lane / "timing-review.json").read_text())["decision"] == "PROMOTE"
    if promote:
        publish(name)
        subprocess.run([PY, "-B", H / "next_phoenix_main.py", name], check=True)
print("PHOENIX EXTENSION PHASE FINISHED", phase, name, flush=True)
