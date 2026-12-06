"""Stage one encoding only after model, independent audit and original replay."""
import csv
import fcntl
import json
from pathlib import Path
import shutil
import sys
from next_pair import H, R, C, save, sha

assert len(sys.argv) == 2
parameter = sys.argv[1]
profile = parameter.removeprefix("SQISign2Dsquare-Level").split("_")[0]
assert profile in ("1-eff", "1-sec", "2-eff", "2-sec", "3-eff", "3-sec", "5-eff", "5-sec")
assert parameter in ("SQISign2Dsquare-Level" + profile + "_" + encoding
                     for encoding in ("uncompressed", "compressed"))
lane = C / (parameter.lower() + "-window")
draft = H / ("sqisquare-" + profile + "-window-draft")
with (H.parent / "main-publication.lock").open("a+b") as lease:
    fcntl.flock(lease, fcntl.LOCK_EX)
    proof_path = draft / "component-model-verification.json"
    audit_path = draft / "completed-component-audit.json"
    proof, audit = [json.loads(path.read_text()) for path in (proof_path, audit_path)]
    assert proof["status"] == audit["status"] == "PASS"
    assert proof["profile"] == audit["profile"] == profile
    assert proof["cases"] == audit["cases"] == 240
    assert audit["component_proof_sha256"] == sha(proof_path)
    assert proof["coordinator_sha256"] == sha(H / "next_sqisquare_window_model.py")
    assert proof["guarded_allocator_sha256"] == sha(H / "next_guarded_region.py")
    assert proof["candidate_sha256"] == audit["candidate_sha256"] == sha(draft / "fp_window.c")
    for path, digest in proof["source_sha256"].items():
        assert sha(path) == digest
    for path, digest in audit["compiler_dependencies"].items():
        assert sha(path) == digest
    prior_path = H / "sqisquare-prior-evidence-audit.json"
    prior = json.loads(prior_path.read_text())
    assert prior["status"] == "PASS" and prior["profiles"] == 16
    assert sha(prior["original_results"]) == prior["original_results_sha256"]
    assert sha(prior["original_plan"]) == prior["original_plan_sha256"]
    record = next(r for r in prior["records"] if r["parameter"] == parameter)
    for path, digest in record["raw_sha256"].items():
        assert sha(path) == digest
    with (R / "benchmarks/ngcc-opt-aarch64/comparison.csv").open(newline="") as stream:
        previous = [row for row in csv.DictReader(stream) if
                    (row["candidate_id"], row["parameter"]) == ("sign-25", parameter)]
    assert previous == record["previous_table_rows"]
    interface_path = H / (parameter.lower() + "-interface-preflight.json")
    interface = json.loads(interface_path.read_text())
    assert interface["status"] == "PASS" and interface["parameter"] == parameter
    assert interface["exact_replays"] == 2 and interface["altered_message_rejection"] is True
    assert interface["prior_evidence_audit_sha256"] == sha(prior_path)
    assert interface["coordinator_sha256"] == sha(H / "next_sqisquare_interface_preflight.py")
    assert interface["api_wrapper_sha256"] == sha(H.parent / "breadth-r06/parent_signature_api.py")
    assert sha(interface["library"]) == interface["library_sha256"]
    assert interface["library_sha256"] == record["libraries"]["optimized"]["sha256"]
    harness = H / (parameter.lower() + "-harness-preflight")
    harness_path = harness / "completed-harness-audit.json"
    harness_audit = json.loads(harness_path.read_text())
    assert harness_audit["status"] == "PASS" and harness_audit["parameter"] == parameter
    assert harness_audit["verifier_sha256"] == sha(H / "next_sqisquare_full_verify.py")
    assert harness_audit["prior_evidence_audit_sha256"] == sha(prior_path)
    assert harness_audit["interface_sha256"] == sha(interface_path)
    assert harness_audit["full_original_verification_sha256"] == sha(
        harness / "full-original-verification.json")
    assert harness_audit["abi_source_sha256"] == sha(C / "abi8.S")
    assert harness_audit["abi_library_sha256"] == sha(harness / "abi.dylib")
    assert harness_audit["integer_checks_per_module"] == 192
    assert harness_audit["original_raw_fingerprints_bound"] is True
    assert harness_audit["raw_sha256"] == record["raw_sha256"]
    routing_path = H / "sqisquare-phase-static-preflight.json"
    routing = json.loads(routing_path.read_text())
    assert routing["status"] == "PASS" and routing["routes"] == 16
    assert len(routing["synthetic_contract_checks"]) == 8
    for path, digest in routing["helper_sha256"].items():
        assert sha(path) == digest
    release_path = H / "sqisquare-release-static-preflight.json"
    release_audit = json.loads(release_path.read_text())
    assert release_audit["status"] == "PASS" and release_audit["routes"] == 16
    assert len(release_audit["synthetic_contract_checks"]) == 15
    for path, digest in release_audit["helper_sha256"].items():
        assert sha(path) == digest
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
        base = root / "vendor/ngcc-opt-aarch64/sign-25"
        base.parent.mkdir()
        shutil.copytree(R / "vendor/ngcc-opt-aarch64/sign-25", base)
        shutil.copytree(R / "vendor/ngcc-opt-aarch64/_shared/sm3", base.parent / "_shared/sm3")
    base = lane / "candidate/project/vendor/ngcc-opt-aarch64/sign-25"
    descriptor = json.loads((base / "implementation.json").read_text())
    original = json.loads(json.dumps(descriptor))
    entry = descriptor["overrides"][parameter]
    prefix = "src/" + parameter + "/"
    assert set(entry["replace"]) == {prefix + "drng.c", prefix + "auxfunc.c"}
    target = base / "glue" / parameter / "fp.c"
    assert not target.exists()
    shutil.copy2(draft / "fp_window.c", target)
    entry["replace"][prefix + "fp.c"] = str(target.relative_to(base))
    assert all(descriptor["overrides"][p] == original["overrides"][p]
               for p in original["overrides"] if p != parameter)
    assert {k: v for k, v in descriptor.items() if k != "overrides"} == {
        k: v for k, v in original.items() if k != "overrides"}
    save(base / "implementation.json", descriptor)
    for filename in (
        "component-model-verification.json", "completed-component-audit.json",
        "draft-selection.json", "fp_window.c", "reference_bridge.c", "candidate_bridge.c",
        "reference-link.command.json", "reference-link.log", "reference-link.exit.json",
        "candidate-link.command.json", "candidate-link.log", "candidate-link.exit.json",
        "reference-audit-dependencies.command.json", "reference-audit-dependencies.log",
        "reference-audit-dependencies.exit.json", "candidate-audit-dependencies.command.json",
        "candidate-audit-dependencies.log", "candidate-audit-dependencies.exit.json"):
        shutil.copy2(draft / filename, lane / filename)
    shutil.copy2(prior_path, lane / "prior-evidence-audit.json")
    shutil.copy2(interface_path, lane / "interface-preflight.json")
    shutil.copy2(harness_path, lane / "completed-harness-audit.json")
    shutil.copy2(harness / "full-original-verification.json", lane / "full-original-verification.json")
    shutil.copy2(routing_path, lane / "phase-static-preflight.json")
    shutil.copy2(release_path, lane / "release-static-preflight.json")
    helpers = [H / "next_sqisquare_full_verify.py", H / "next_guarded_region.py",
               H / "next_sqisquare_window_model.py", H / "next_sqisquare_window_audit.py",
               H / "next_sqisquare_interface_preflight.py", H / "next_sqisquare_harness_preflight.py",
               H / "next_sqisquare_build_support.py", H / "next_sqisquare_timing_review.py",
               H / "next_sqisquare_window_phase.py",
               H / "next_sqisquare_release.py", H / "next_sqisquare_release_preflight.py",
               H / "next_sqisquare_report_evidence.py",
               Path("/tmp/pqforge_progress.py"),
               H / "next_setup_sqisquare_window.py", H / "next_sqisquare_phase_preflight.py",
               H / "next_pair.py", H / "next_review.py",
               H / "next_current_receipt.py", H / "next_reference_closure.py",
               H / "next_archive_trial.py",
               H.parent / "breadth-r06/parent_signature_api.py",
               H.parent / "breadth-r03/parent_kem_api.py"]
    helper_hashes = {str(path): sha(path) for path in helpers}
    helper_dir = lane / "verification-helpers"
    helper_dir.mkdir()
    for path in helpers:
        shutil.copy2(path, helper_dir / path.name)
    save(lane / "selection.json", dict(schema=1, candidates=[
        dict(id="sign-25", parameters=[parameter], backends=["reference"])]))
    save(lane / "previous-table-rows.json", previous)
    save(lane / "source-preservation.json", dict(status="PASS",
        selected_parameter=parameter,
        changed_scope="Only selected fp.c private public-exponent routine.",
        original_source_unchanged=True, other_profile_overrides_unchanged=True,
        candidate_sha256=sha(target), component_proof_sha256=sha(proof_path),
        completed_audit_sha256=sha(audit_path), helper_sha256=helper_hashes,
        full_api_acceptance_pending=True, performance_acceptance_pending=True))
    save(lane / "frozen-inputs.json", dict(
        reference_receipt=sha(R / "vendor/ngcc/upstream.json"),
        reference_root=str(R / "vendor/ngcc"),
        sources={str(p.relative_to(lane)): sha(p) for side in ("installed", "candidate")
                 for p in (lane / side / "project").rglob("*")
                 if p.is_file() and not p.is_symlink()},
        note="Sparse selected SQISign encoding snapshots, immutable original reference shared."))
print("SQISQUARE WINDOW STAGED", parameter, str(lane), flush=True)
