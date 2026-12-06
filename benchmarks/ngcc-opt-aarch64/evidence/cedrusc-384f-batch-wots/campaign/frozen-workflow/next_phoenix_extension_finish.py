"""Continue after a baseline-oracle selection correction without retiming."""
import json
import subprocess
import sys
from next_pair import H, PY, paths, candidate, run, sha, save
from next_phoenix_verify import check
from next_review import closure
from next_publish import publish

name = sys.argv[1]
_, _, lane = paths(name)
assert lane.name.endswith("r43")
assert json.loads((lane / "abi-current.exit.json").read_text())["exit"] == -6
assert "Assertion failed: (kernel)" in (lane / "abi-current.log").read_text()
assert json.loads((lane / "api-candidate-bound.json").read_text())["status"] == "PASS"
raw_files = [lane / (f"formal-{side}-{batch}.json") for side in ("installed","candidate") for batch in range(3)]
raw_files += [lane / f"incremental-current-{batch}.json" for batch in range(3)]
raw_sha256 = {str(p): sha(p) for p in raw_files}
preserved = lane / "initial-current-oracle"
preserved.mkdir()
for suffix in (".log", ".command.json", ".exit.json"):
    (lane / ("abi-current" + suffix)).rename(preserved / ("abi-current" + suffix))
save(lane / "harness-correction.json", dict(status="CORRECTED",
    error="Candidate-only oracle required an optimized kernel symbol in the frozen baseline.",
    correction="Use the reference scalar integer/ABI oracle for r43 frozen current profiles.",
    algorithm_sources_unchanged=True, formal_measurements_unchanged=raw_sha256,
    failed_attempt_preserved=str(preserved), corrected_verifier_sha256=sha(H / "next_phoenix_verify.py")))
check(name, "current", True)
run(lane, "current-provenance", [PY, "-B", H / "next_current_receipt.py", name])
run(lane, "reference-closure", [PY, "-B", H / "next_reference_closure.py", name])
promote = json.loads((lane / "timing-review.json").read_text())["decision"] == "PROMOTE"
if promote:
    candidate(name, parent=True)
    check(name, "parent", True)
    closure(name)
run(lane, "archive-workflow", [PY, "-B", H / "next_archive_trial.py", name])
assert all(sha(p) == digest for p, digest in raw_sha256.items())
if promote:
    publish(name)
    subprocess.run([PY, "-B", H / "next_phoenix_main.py", name], check=True)
print("PHOENIX EXTENSION RESUMED", name, flush=True)
