"""Independently audit a completed original N64 publication before caching."""
import json
import sys
from next_pair import H, R, C, budget, sha

names = sys.argv[1:]
assert names and len(set(names)) == len(names)
assert all(name in ("cedrus512f", "cedrus512s") for name in names)
with budget.slot():
    records = []
    for name in names:
        parameter = "CEDRUSC-" + name[6:]
        suffix = "-partial-batch-wots" if name == "cedrus512f" else "-singleton-seed-prefix-wots"
        round_id = "r56" if name == "cedrus512f" else "r57"
        draft = H / (name + ("-partial-draft" if name == "cedrus512f" else "-singleton-draft"))
        dest = R / "benchmarks/ngcc-opt-aarch64/evidence" / (parameter.lower() + suffix)
        installed = R / "vendor/ngcc-opt-aarch64/sign-03/private" / name[6:] / "cedrusc_batch.c"
        proof = json.loads((draft / "draft-model-verification.json").read_text())
        main = json.loads((dest / "main-workspace/verified.json").read_text())
        prior_exit = json.loads((C / f"{name}-breadth-{round_id}/prior-raw-preservation.exit.json").read_text())
        assert proof["status"] == main["status"] == "PASS" and prior_exit["exit"] == 0
        assert proof["guarded_batch_cases"] == 160 and proof["captured_leaves"] == 8
        assert proof["source_sha256"] == sha(draft / "cedrusc_batch.c") == sha(installed)
        assert proof["model_sha256"] == sha(H / "next_cedrus_n64_model.py")
        assert proof["constants_sha256"] == sha(H / "cedrus384_constants.c")
        assert main["compiled_source_inputs_equal_accepted"] is True
        assert main["main_dependency_closure"][str(installed)] == sha(installed)
        manifest = json.loads((dest / "manifest.json").read_text())
        assert "main-workspace/verified.json" in manifest
        assert any(key.startswith("previous/") for key in manifest)
        for relative, expected in manifest.items():
            assert sha(dest / relative) == expected, relative
        records.append(dict(name=name,status="PASS",original_round=round_id,
            kernel_sha256=sha(installed),manifest_files=len(manifest),
            previous_files=sum(key.startswith("previous/") for key in manifest),
            independently_guarded_cases=160,captured_complete_leaves=8))
    print(json.dumps(records,indent=2),flush=True)
