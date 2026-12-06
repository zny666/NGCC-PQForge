"""Gated ordinary ReSolveD small-profile full acceptance and publication."""
import json
import subprocess
import sys
from next_pair import H, PY, paths, reference, candidate, formal, run
from next_review import review, closure
from next_resolved_s_bound_verify import prepare, check
from next_publish import publish

phase, name = sys.argv[1:]
assert phase in ("build", "validate", "publish")
assert name in ("resolved160s", "resolved256s")
identity, _, lane = paths(name)
if phase == "build":
    subprocess.run([PY, "-B", H / "next_setup_resolved_s.py", name[8:-1]], check=True)
    reference(name)
    candidate(name)
    candidate(name, current=True)
elif phase == "validate":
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
    assert (lane / "workflow-sha256.json").exists()
    if json.loads((lane / "timing-review.json").read_text())["decision"] == "PROMOTE":
        publish(name)
        candidate(name, main=True)
        check(name, "main", True)
        run(lane, "main-receipt", [PY, "-B", H / "next_main_receipt.py", name])
        run(lane, "prior-raw-preservation", [PY, "-B", H / "next_previous_evidence.py", name])
print("RESOLVED SMALL PHASE FINISHED", phase, name, flush=True)
