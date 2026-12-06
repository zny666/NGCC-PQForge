"""Compile and exercise the verifier on completed original reference/optimized."""
import json
from pathlib import Path
import sys
from next_pair import H, C, PY, run, save, sha

assert len(sys.argv) == 2
parameter = sys.argv[1]
prior_path = H / "sqisquare-prior-evidence-audit.json"
prior = json.loads(prior_path.read_text())
assert prior["status"] == "PASS"
record = next(r for r in prior["records"] if r["parameter"] == parameter)
interface_path = H / (parameter.lower() + "-interface-preflight.json")
interface = json.loads(interface_path.read_text())
assert interface["status"] == "PASS" and interface["parameter"] == parameter
assert interface["prior_evidence_audit_sha256"] == sha(prior_path)
assert interface["coordinator_sha256"] == sha(H / "next_sqisquare_interface_preflight.py")
assert interface["api_wrapper_sha256"] == sha(H.parent / "breadth-r06/parent_signature_api.py")
dest = H / (parameter.lower() + "-harness-preflight")
dest.mkdir()
source = C / "abi8.S"
abi = dest / "abi.dylib"
run(dest, "abi-compile", ["clang", "-O2", "-dynamiclib", "-Wl,-undefined,error",
                         source, "-o", abi])
libraries = [Path(record["libraries"][side]["path"])
             for side in ("baseline", "optimized")]
for side, path in zip(("baseline", "optimized"), libraries):
    assert sha(path) == record["libraries"][side]["sha256"]
output = dest / "full-original-verification.json"
run(dest, "full-original-verify", [PY, "-B", H / "next_sqisquare_full_verify.py",
                                 parameter, *libraries, abi, output])
proof = json.loads(output.read_text())
assert proof["status"] == "PASS" and proof["parameter"] == parameter
assert proof["integer_checks"] == 192 and proof["altered_message_rejections"] == 30
assert proof["formal_full_records_per_side"] == 30 and len(proof["formal_full_records"]) == 30
assert proof["coordinator_sha256"] == sha(H / "next_sqisquare_full_verify.py")
assert proof["abi_library_sha256"] == sha(abi)
fingerprints = [row["public_case_fnv1a64"] for row in proof["formal_full_records"]]
assert all(values == fingerprints for values in record["public_case_fingerprints"].values())
for path, digest in record["raw_sha256"].items():
    assert sha(path) == digest
    assert json.loads(Path(path).read_text())["public_case_fnv1a64"] == fingerprints
for component, path in zip(proof["component_checks"], libraries):
    assert component["integer_checks"] == 192 and len(component["records"]) == 192
    assert component["library"]["sha256"] == sha(path)
    assert component["abi_entries"] == ["inv", "sqrt", "is_square", "half"]
save(dest / "completed-harness-audit.json", dict(status="PASS", parameter=parameter,
    full_original_verification_sha256=sha(output),
    prior_evidence_audit_sha256=sha(prior_path), interface_sha256=sha(interface_path),
    verifier_sha256=sha(H / "next_sqisquare_full_verify.py"),
    abi_source_sha256=sha(source), abi_library_sha256=sha(abi),
    raw_sha256=record["raw_sha256"], paired_exact_checks=proof["paired_exact_checks"],
    integer_checks_per_module=192, formal_fingerprints=30,
    original_raw_fingerprints_bound=True,
    full_candidate_acceptance_pending=True, performance_acceptance_pending=True))
print("SQISQUARE ORIGINAL HARNESS PREFLIGHT PASS", parameter, flush=True)
