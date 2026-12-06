"""Ordinary PIKE build, strict three-way acceptance, and gated publication."""
import json
import subprocess
import sys
from next_pair import H, PY, paths, reference, candidate, formal, run
from next_review import review, closure
from next_pike_verify import prepare, check
from next_publish import publish
from next_pike_support import check as support_check

phase, name = sys.argv[1:]
assert phase in ("build", "validate", "publish") and name in ("pike2", "pike3")
identity, _, lane = paths(name)
if phase == "build":
    subprocess.run([PY, "-B", H / "next_setup_pike_field.py", name[-1]], check=True)
    reference(name)
    candidate(name)
    candidate(name, current=True)
elif phase == "validate":
    support_check(lane)
    assert (lane / "current/build" / (identity + ".build.json")).exists()
    prepare(name)
    formal(name)
    review(name)
    check(name, bound=True)
    check(name, "current", True)
    run(lane, "current-provenance", [PY, "-B", H / "next_current_receipt.py", name])
    run(lane, "reference-closure", [PY, "-B", H / "next_reference_closure.py", name])
    if json.loads((lane / "timing-review.json").read_text())["decision"] == "PROMOTE":
        candidate(name, parent=True)
        check(name, "parent", True)
        closure(name)
    run(lane, "archive-workflow", [PY, "-B", H / "next_archive_trial.py", name])
else:
    support_check(lane)
    assert (lane / "workflow-sha256.json").exists()
    if json.loads((lane / "timing-review.json").read_text())["decision"] == "PROMOTE":
        publish(name)
        candidate(name, main=True)
        check(name, "main", True)
        run(lane, "main-receipt", [PY, "-B", H / "next_main_receipt.py", name])
        run(lane, "prior-raw-preservation", [PY, "-B", H / "next_previous_evidence.py", name])
print("PIKE FIELD PHASE FINISHED", phase, name, flush=True)
