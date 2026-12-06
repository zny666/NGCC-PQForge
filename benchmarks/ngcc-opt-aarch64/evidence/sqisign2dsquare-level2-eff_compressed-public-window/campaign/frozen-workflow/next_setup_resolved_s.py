"""Locked sparse selected-profile trial, gated on completed component proof."""
import csv
import fcntl
import json
from pathlib import Path
import shutil
import sys
from next_pair import H, R, C, sha, save

assert len(sys.argv) == 2 and sys.argv[1] in ("160", "256")
csp = int(sys.argv[1])
name = f"resolved{csp}s"
parameter = f"ReSolveD-alpha-{csp}s"
lane = C / f"{name}-breadth-r{76 if csp == 160 else 77}"
draft = H / (name + "-draft")
with (H.parent / "main-publication.lock").open("a+b") as lease:
    fcntl.flock(lease, fcntl.LOCK_EX)
    proof_path = draft / "component-model-verification.json"
    audit_path = draft / "completed-component-audit.json"
    proof = json.loads(proof_path.read_text())
    audit = json.loads(audit_path.read_text())
    assert proof["status"] == audit["status"] == "PASS"
    assert audit["component_proof_sha256"] == sha(proof_path)
    assert proof["coordinator_sha256"] == sha(H / "next_resolved_s_draft_model.py")
    for path, digest in proof["compiler_dependencies"].items():
        assert sha(path) == digest
    for filename, digest in proof["source_sha256"].items():
        assert sha(R / "vendor/ngcc-opt-aarch64/sign-21/glue" / filename) == digest
    prior_path = H / (name + "-prior-evidence-audit.json")
    prior = json.loads(prior_path.read_text())
    assert prior["status"] == "PASS" and prior["parameter"] == parameter
    assert prior["original_results_sha256"] == sha(prior["original_results"])
    for path, digest in prior["raw_sha256"].items():
        assert sha(path) == digest
    with (R / "benchmarks/ngcc-opt-aarch64/comparison.csv").open(newline="") as stream:
        previous = [row for row in csv.DictReader(stream) if
                    (row["candidate_id"], row["parameter"]) == ("sign-21", parameter)]
    assert previous == prior["previous_table_rows"]
    interface_path = H / (name + "-interface-preflight.json")
    interface = json.loads(interface_path.read_text())
    assert interface["status"] == "PASS" and interface["parameter"] == parameter
    assert interface["coordinator_sha256"] == sha(H / "next_resolved_s_verify.py")
    assert interface["prior_audit_sha256"] == sha(prior_path)
    assert sha(interface["library"]) == interface["library_sha256"]
    for path, digest in interface["helper_sha256"].items():
        assert sha(path) == digest
    checksum_path = H / (name + "-checksum-preflight.json")
    checksum_gate = json.loads(checksum_path.read_text())
    assert checksum_gate["status"] == "PASS" and checksum_gate["parameter"] == parameter
    assert checksum_gate["prior_audit_sha256"] == sha(prior_path)
    assert checksum_gate["library_sha256"] == interface["library_sha256"]
    assert checksum_gate["runner_sha256"] == sha(R / "tools/ngcc_runner.c")
    assert checksum_gate["verifier_sha256"] == sha(H / "next_resolved_s_bound_verify.py")
    assert checksum_gate["original_verifier_sha256"] == sha(H / "next_resolved_s_verify.py")
    assert checksum_gate["raw_sha256"] == prior["raw_sha256"]
    harness = H / "resolved-small-harness-preflight"
    harness_proof_path = harness / "compile-preflight.json"
    harness_audit_path = harness / "completed-harness-audit.json"
    harness_proof = json.loads(harness_proof_path.read_text())
    harness_audit = json.loads(harness_audit_path.read_text())
    assert harness_proof["status"] == harness_audit["status"] == "PASS"
    assert harness_audit["compile_proof_sha256"] == sha(harness_proof_path)
    assert harness_audit["records"] == harness_proof["records"]
    assert harness_audit["test_source_sha256"] == harness_proof["test_source_sha256"]
    tests = R / "vendor/ngcc-opt-aarch64/sign-21/tests"
    for filename, digest in harness_audit["test_source_sha256"].items():
        assert sha(tests / filename) == digest
    selected = [record for record in harness_audit["records"]
                if record["parameter"] == parameter]
    assert len(selected) == 1
    headers = R / "vendor/ngcc/sign-21/Implementations/Reference_Implementation" / parameter
    for filename, digest in selected[0]["header_sha256"].items():
        assert sha(headers / filename) == digest
    assert sha(harness / f"page-{csp}") == selected[0]["page_binary_sha256"]
    assert sha(harness / f"bridge-{csp}.dylib") == selected[0]["bridge_binary_sha256"]
    lane.mkdir()
    for side in ("installed", "candidate"):
        root = lane / side / "project"
        root.mkdir(parents=True)
        for folder in ("tools", "src", "include", "cmake", "tests", "metadata"):
            shutil.copytree(R / folder, root / folder,
                ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        shutil.copy2(R / "CMakeLists.txt", root / "CMakeLists.txt")
        (root / "vendor").mkdir()
        (root / "vendor/ngcc").symlink_to(R / "vendor/ngcc", target_is_directory=True)
        base = root / "vendor/ngcc-opt-aarch64/sign-21"
        base.parent.mkdir()
        shutil.copytree(R / "vendor/ngcc-opt-aarch64/sign-21", base)
        shutil.copytree(R / "vendor/ngcc-opt-aarch64/_shared/sm3", base.parent / "_shared/sm3")
    base = lane / "candidate/project/vendor/ngcc-opt-aarch64/sign-21"
    descriptor = json.loads((base / "implementation.json").read_text())
    original = json.loads(json.dumps(descriptor))
    entry = descriptor["overrides"][parameter]
    prefix = f"src/{parameter}/"
    assert set(entry["replace"]) == {prefix + "drng.c", prefix + "auxfunc.c"}
    for filename in ("fields.c", "enc.c", "prg.c", "tccr.c"):
        entry["replace"][prefix + filename] = "glue/" + filename
    assert all(descriptor["overrides"][p] == original["overrides"][p]
               for p in original["overrides"] if p != parameter)
    save(base / "implementation.json", descriptor)
    for filename in (
        "component-model-verification.json", "completed-component-audit.json",
        "reference-link.command.json", "reference-link.log", "reference-link.exit.json",
        "fused-link.command.json", "fused-link.log", "fused-link.exit.json",
        "bridge-link.command.json", "bridge-link.log", "bridge-link.exit.json",
        "reference-dependencies.command.json", "reference-dependencies.log",
        "reference-dependencies.exit.json", "fused-dependencies.command.json",
        "fused-dependencies.log", "fused-dependencies.exit.json",
    ):
        shutil.copy2(draft / filename, lane / filename)
    shutil.copy2(prior_path, lane / "prior-evidence-audit.json")
    shutil.copy2(interface_path, lane / "interface-preflight.json")
    shutil.copy2(checksum_path, lane / "checksum-preflight.json")
    shutil.copy2(harness_proof_path, lane / "harness-compile-preflight.json")
    shutil.copy2(harness_audit_path, lane / "harness-completed-audit.json")
    helper_sha256 = dict(interface["helper_sha256"])
    helper_sha256[str(H / "next_resolved_s_verify.py")] = sha(H / "next_resolved_s_verify.py")
    helper_sha256[str(H / "next_resolved_s_bound_verify.py")] = sha(H / "next_resolved_s_bound_verify.py")
    for path in helper_sha256:
        shutil.copy2(path, lane / Path(path).name)
    save(lane / "selection.json", {"schema": 1, "candidates": [
        {"id": "sign-21", "parameters": [parameter], "backends": ["reference"]}]})
    save(lane / "previous-table-rows.json", previous)
    save(lane / "source-preservation.json", dict(status="PASS",
        selected_parameter=parameter, source_bytes_unchanged=True,
        other_parameter_overrides_unchanged=True,
        changed_scope="Selected override reuses existing fields/AES/PRG/TCCR.",
        component_proof_sha256=sha(proof_path), completed_audit_sha256=sha(audit_path),
        interface_sha256=sha(interface_path), helper_sha256=helper_sha256,
        verifier_sha256=sha(H / "next_resolved_s_bound_verify.py"),
        checksum_replay="Runner flips message byte zero before public checksum; corrected verifier checks rejection and records exact checksum message.",
        full_api_acceptance_pending=True))
    save(lane / "frozen-inputs.json", dict(
        reference_receipt=sha(R / "vendor/ngcc/upstream.json"),
        reference_root=str(R / "vendor/ngcc"),
        sources={str(p.relative_to(lane)): sha(p) for side in ("installed", "candidate")
                 for p in (lane / side / "project").rglob("*")
                 if p.is_file() and not p.is_symlink()},
        note="Sparse selected ReSolveD parameter snapshots; immutable reference shared."))
print("RESOLVED SMALL STAGED", parameter, str(lane), flush=True)
