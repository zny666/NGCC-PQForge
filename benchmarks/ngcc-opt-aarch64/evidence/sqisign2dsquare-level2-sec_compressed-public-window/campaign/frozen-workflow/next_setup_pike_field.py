"""Freeze a higher-level PIKE descriptor trial after independently audited proof."""
import csv
import fcntl
import json
import shutil
import sys
from next_pair import H, R, C, save, sha
from next_pike_support import freeze


def setup(level):
    assert level in (2, 3)
    name = f"pike{level}"
    parameter = f"NGCC-{level}"
    lane = C / f"{name}-breadth-r{74 if level == 2 else 75}"
    draft = H / (f"{name}-field-guarded-draft" if level == 3 else f"{name}-field-draft")
    with (H.parent / "main-publication.lock").open("a+b") as lease:
        fcntl.flock(lease, fcntl.LOCK_EX)
        proof_path = draft / "field-model-verification.json"
        audit_path = draft / "completed-field-audit.json"
        proof = json.loads(proof_path.read_text())
        audited = json.loads(audit_path.read_text())
        assert proof["status"] == audited["status"] == "PASS"
        assert proof["level"] == audited["level"] == level
        if level == 3:
            # The original draft used a single active page, smaller than its
            # 26624-byte maximum batch on this machine. Require corrected proof.
            assert proof["guarded_allocator"] == "multi-page-end-region"
            assert proof["guarded_allocator_sha256"] == sha(H / "next_guarded_region.py")
        assert audited["field_proof_sha256"] == sha(proof_path)
        assert audited["source_sha256"] == proof["source_sha256"] == sha(
            R / "vendor/ngcc-opt-aarch64/kem-31/field_fused.c")
        for path, value in audited["compiler_dependencies"].items():
            assert sha(path) == value
        coordinator = "next_pike3_guarded_model.py" if level == 3 else "next_pike_field_draft_model.py"
        assert proof["coordinator_sha256"] == sha(H / coordinator)
        if level == 3:
            assert proof["original_coordinator_sha256"] == sha(H / "next_pike_field_draft_model.py")
        with (R / "benchmarks/ngcc-opt-aarch64/comparison.csv").open(newline="") as stream:
            previous = [row for row in csv.DictReader(stream)
                        if (row["candidate_id"], row["parameter"]) == ("kem-31", parameter)]
        assert len(previous) == 4
        assert {r["operation"] for r in previous} == {"keygen", "encaps", "decaps", "end_to_end"}
        prior_path = H / f"{name}-prior-evidence-audit.json"
        prior = json.loads(prior_path.read_text())
        assert prior["status"] == "PASS" and prior["previous_table_rows"] == previous
        assert prior["original_results_sha256"] == sha(prior["original_results"])
        for path, value in prior["raw_sha256"].items():
            assert sha(path) == value
        interface_path = H / f"{name}-interface-preflight.json"
        interface = json.loads(interface_path.read_text())
        assert interface["status"] == "PASS" and interface["level"] == level
        assert interface["coordinator_sha256"] == sha(H / "next_pike_verify.py")
        assert interface["library_sha256"] == sha(interface["library"])
        assert interface["library_sha256"] == prior["original_optimized_library_sha256"]
        lane.mkdir()
        freeze(lane)
        for side in ("installed", "candidate"):
            root = lane / side / "project"
            root.mkdir(parents=True)
            for folder in ("tools", "src", "include", "cmake", "tests", "metadata"):
                shutil.copytree(R / folder, root / folder,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            shutil.copy2(R / "CMakeLists.txt", root / "CMakeLists.txt")
            (root / "vendor").mkdir()
            (root / "vendor/ngcc").symlink_to(R / "vendor/ngcc", target_is_directory=True)
            base = root / "vendor/ngcc-opt-aarch64/kem-31"
            base.parent.mkdir()
            shutil.copytree(R / "vendor/ngcc-opt-aarch64/kem-31", base)
            shutil.copytree(R / "vendor/ngcc-opt-aarch64/_shared/sm3", base.parent / "_shared/sm3")
        base = lane / "candidate/project/vendor/ngcc-opt-aarch64/kem-31"
        descriptor = json.loads((base / "implementation.json").read_text())
        original = json.loads(json.dumps(descriptor))
        entry = descriptor["overrides"][parameter]
        assert set(entry["replace"]) == {"drng.c", "auxfunc.c"}
        entry["replace"].update({
            f"fp_p{765 if level == 2 else 1534}.c": "field_fused.c",
            "fp2.c": "fp2_fused.c",
        })
        assert entry["include_dirs"] == ["."]
        assert all(descriptor["overrides"][p] == original["overrides"][p]
                   for p in original["overrides"] if p != parameter)
        save(base / "implementation.json", descriptor)
        for filename in ("field-model-verification.json", "completed-field-audit.json",
                         "reference-link.command.json", "reference-link.log",
                         "reference-link.exit.json", "fused-link.command.json",
                         "fused-link.log", "fused-link.exit.json", "standalone_field.c",
                         "reference-audit-dependencies.command.json",
                         "reference-audit-dependencies.log",
                         "reference-audit-dependencies.exit.json",
                         "fused-audit-dependencies.command.json",
                         "fused-audit-dependencies.log",
                         "fused-audit-dependencies.exit.json"):
            shutil.copy2(draft / filename, lane / filename)
        if level == 3:
            for filename in ("guarded-model.py", "guarded-audit.py", "guarded-coordinator.json"):
                shutil.copy2(draft / filename, lane / filename)
        save(lane / "selection.json", {"schema": 1, "candidates": [
            {"id": "kem-31", "parameters": [parameter], "backends": ["reference"]}]})
        save(lane / "previous-table-rows.json", previous)
        shutil.copy2(prior_path, lane / "prior-evidence-audit.json")
        shutil.copy2(interface_path, lane / "interface-preflight.json")
        save(lane / "source-preservation.json", dict(status="PASS", level=level,
            changed_scope="Selected descriptor field and Fp2 replacements only.",
            all_existing_source_bytes_unchanged=True, other_profile_overrides_unchanged=True,
            field_proof_sha256=sha(proof_path), completed_field_audit_sha256=sha(audit_path),
            full_api_acceptance_pending=True))
        save(lane / "frozen-inputs.json", dict(
            reference_receipt=sha(R / "vendor/ngcc/upstream.json"),
            reference_root=str(R / "vendor/ngcc"),
            sources={str(p.relative_to(lane)): sha(p) for side in ("installed", "candidate")
                     for p in (lane / side / "project").rglob("*")
                     if p.is_file() and not p.is_symlink()},
            note="Sparse PIKE snapshots with immutable submitted reference; selected descriptor only."))
    print("PIKE FIELD STAGED", level, str(lane), flush=True)


if __name__ == "__main__":
    assert len(sys.argv) == 2
    setup(int(sys.argv[1]))
