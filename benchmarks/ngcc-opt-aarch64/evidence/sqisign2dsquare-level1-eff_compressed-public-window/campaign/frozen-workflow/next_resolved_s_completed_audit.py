"""Run only after the original draft coordinator completion is observed."""
import json
import sys
from next_pair import H, R, sha, save

assert len(sys.argv) == 2 and sys.argv[1] in ("160", "256")
csp = int(sys.argv[1])
dest = H / f"resolved{csp}s-draft"
proof_path = dest / "component-model-verification.json"
proof = json.loads(proof_path.read_text())
assert proof["status"] == "PASS" and proof["csp"] == csp
assert proof["full_api_acceptance_pending"] is True
assert proof["coordinator_sha256"] == sha(H / "next_resolved_s_draft_model.py")
base = R / "vendor/ngcc-opt-aarch64/sign-21"
ref = R / "vendor/ngcc/sign-21/Implementations/Reference_Implementation"
for filename, digest in proof["reference_fast_small_equal_sha256"].items():
    for suffix in ("f", "s"):
        assert sha(ref / f"ReSolveD-alpha-{csp}{suffix}" / filename) == digest
for filename, digest in proof["source_sha256"].items():
    assert sha(dest / filename) == sha(base / "glue" / filename) == digest
for path, digest in proof["compiler_dependencies"].items():
    assert sha(path) == digest
for side, digest in proof["libraries"].items():
    assert sha(dest / (side + ".dylib")) == digest
    assert json.loads((dest / (side + "-link.exit.json")).read_text())["exit"] == 0
records = proof["protocol_records"]
assert len(records) == 376
assert {side: {op: sum(r["side"] == side and r["op"] == op for r in records)
               for op in ("enc", "prg", "tccr")}
        for side in ("reference", "fused")} == {
            side: dict(enc=32, prg=84, tccr=72) for side in ("reference", "fused")}
assert len(proof["guarded_prg_records"]) == 28
assert all(r["trailing_guard"] for r in proof["guarded_prg_records"])
expected = {
    "64": 12528, "128": 540, "160": 77232, "192": 540, "256": 197040,
    "384": 348, "512": 348, "576": 348, "768": 348,
}
assert proof["integer_field_checks"] == {side: expected for side in ("reference", "fused")}
save(dest / "completed-component-audit.json", dict(
    status="PASS", parameter=proof["parameter"],
    component_proof_sha256=sha(proof_path),
    source_sha256=proof["source_sha256"],
    compiler_dependencies=proof["compiler_dependencies"],
    protocol_checks=376, guarded_prg_checks=28,
    integer_field_checks_per_side=sum(expected.values()),
    full_api_acceptance_pending=True))
print("RESOLVED SMALL COMPLETED COMPONENT AUDIT PASS", csp, sum(expected.values()), flush=True)
