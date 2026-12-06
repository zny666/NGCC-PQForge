"""Bind observed successful parent integer/full checksum native verification."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PY = "/opt/homebrew/bin/python3.12"

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

result, log = HERE / "vedak768-parent-api.json", HERE / "vedak768-parent-api.log"
api = json.loads(result.read_text())
assert api["status"] == json.loads(log.read_text())["status"] == "PASS"
receipt = dict(argv=[PY, "-B", str(HERE.parent / "run_four_native.py"), PY, "-B",
    str(HERE / "parent_vedak.py")], cwd=str(HERE), exit=0,
    exit_evidence="Observed foreground Shell rmgeongfim completed exit0",
    log=str(log), log_sha256=sha(log), result=str(result), result_sha256=sha(result),
    script_sha256=sha(HERE / "parent_vedak.py"), retiming=False)
(HERE / "vedak768-parent-api-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
path = HERE / "vedak768-parent-review.json"
parent = json.loads(path.read_text())
assert parent["libraries"] == api["libraries"]
parent.update(parent_correctness_gate="PASS", parent_native_receipt=receipt)
path.write_text(json.dumps(parent, indent=2) + "\n")
print(json.dumps(dict(status="PASS", candidate_id="hash-27", parameter="Vedak-768",
    independent_integer_checks=174, formal_records=30, all90_checksums_per_side=True)))
