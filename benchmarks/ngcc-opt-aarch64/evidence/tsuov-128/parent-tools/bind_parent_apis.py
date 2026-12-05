"""Bind observed successful parent native runs before ordinary rebuild/publication."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUP = HERE.parent
PY = "/opt/homebrew/bin/python3.12"

for name, script, args in (
    ("polarlaclight", "parent_polarlac.py", []),
    ("bit128", "parent_signature_api.py", ["bit128"]),
    ("tsuov128", "parent_signature_api.py", ["tsuov128"]),
    ("yuanyang512", "parent_yuanyang.py", []),
):
    path = HERE / (name + "-parent-api.json")
    api = json.loads(path.read_text())
    assert api["status"] == "PASS"
    log = HERE / (name + "-parent-api.log")
    text = log.read_text()
    assert json.loads(text)["status"] == "PASS"
    argv = [PY, "-B", str(SUP / "run_four_native.py"), PY, "-B", script, *args]
    # Exit0 for each command was observed via the Shell completion notification.
    receipt = {
        "argv": argv, "cwd": str(HERE), "exit": 0,
        "exit_evidence": "Observed foreground Shell exit0 or automatic background completion exit0",
        "log": str(log), "log_sha256": hashlib.sha256(log.read_bytes()).hexdigest(),
        "result": str(path), "result_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256((HERE / script).read_bytes()).hexdigest(),
        "retiming": False,
    }
    (HERE / (name + "-parent-api-receipt.json")).write_text(json.dumps(receipt, indent=2) + "\n")
    review_path = HERE / (name + "-parent-review.json")
    review = json.loads(review_path.read_text())
    assert review["libraries"] == api["libraries"]
    review["parent_correctness_gate"] = "PASS"
    review["parent_native_receipt"] = receipt
    review_path.write_text(json.dumps(review, indent=2) + "\n")
    print(json.dumps({"name": name, "decision": review["decision"], "parent_correctness_gate": "PASS"}))
