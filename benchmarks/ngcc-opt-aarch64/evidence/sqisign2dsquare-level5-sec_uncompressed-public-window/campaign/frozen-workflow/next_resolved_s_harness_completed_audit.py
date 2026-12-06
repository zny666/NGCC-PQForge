"""Audit observed completed header-specific harness compiles."""
import json
from next_pair import H, R, sha, save

dest = H / "resolved-small-harness-preflight"
proof_path = dest / "compile-preflight.json"
proof = json.loads(proof_path.read_text())
assert proof["status"] == "PASS" and len(proof["records"]) == 2
tests = R / "vendor/ngcc-opt-aarch64/sign-21/tests"
for filename, digest in proof["test_source_sha256"].items():
    assert sha(tests / filename) == digest
for csp, record in zip((160, 256), proof["records"]):
    parameter = f"ReSolveD-alpha-{csp}s"
    assert record["parameter"] == parameter and record["status"] == "PASS"
    headers = R / "vendor/ngcc/sign-21/Implementations/Reference_Implementation" / parameter
    for filename, digest in record["header_sha256"].items():
        assert sha(headers / filename) == digest
    assert sha(dest / f"page-{csp}") == record["page_binary_sha256"]
    assert sha(dest / f"bridge-{csp}.dylib") == record["bridge_binary_sha256"]
    for tag in (f"page-compile-{csp}", f"bridge-compile-{csp}"):
        assert json.loads((dest / (tag + ".exit.json")).read_text())["exit"] == 0
        print((dest / (tag + ".log")).read_text(), end="", flush=True)
save(dest / "completed-harness-audit.json", dict(status="PASS",
    compile_proof_sha256=sha(proof_path), records=proof["records"],
    test_source_sha256=proof["test_source_sha256"], runtime_checks_pending=True))
print("PASS completed ReSolveD harness binaries, headers, sources and exits", flush=True)
