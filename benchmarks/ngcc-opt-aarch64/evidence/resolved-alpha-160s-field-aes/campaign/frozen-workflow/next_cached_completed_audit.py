"""Independently inspect completed cache model receipts and bound inputs."""
import json
import sys
from next_pair import H, sha

names = sys.argv[1:]
assert names and len(set(names)) == len(names)
records = []
for name in names:
    assert name in (
        "alpha256f", "alpha256s", "alpha384f", "alpha384s", "alpha512f",
        "alpha512s", "cedrus256f", "cedrus256s", "cedrus384f", "cedrus384s",
        "cedrus512f", "cedrus512s")
    dest = H / (name + "-cached-words-draft")
    receipt = "cached-model-verification.json" if name in ("cedrus256f", "cedrus256s") else "draft-model-verification.json"
    proof = json.loads((dest / receipt).read_text())
    origin = json.loads((dest / "draft-origin.json").read_text())
    stem = "cedrusc_batch" if name.startswith("cedrus") else name + "_batch"
    assert proof["status"] == "PASS"
    assert proof["guarded_batch_cases"] == 160 and proof["captured_leaves"] == 8
    assert proof["cached_kernel_guard_alias_cases"] == 40
    assert proof["source_sha256"] == origin["kernel_sha256"] == sha(dest / (stem + ".c"))
    assert proof["parameter_header_sha256"] == origin["parameter_header_sha256"] == sha(origin["parameter_header"])
    assert origin["source_sha256"] == sha(origin["source"])
    if name.startswith("alpha"):
        constants = "alpha_draft_constants.c"
        model = "next_alpha_model.py" if "256" in name else "next_alpha_n64_model.py" if "512" in name else "next_alpha384_model.py" if name.endswith("f") else "next_n48_s_model.py"
    else:
        constants = "cedrus384_constants.c" if "384" in name or "512" in name else None
        model = "next_cedrus_n64_model.py" if "512" in name else "next_cedrus_model.py" if "256" in name else "next_cedrus384_model.py" if name.endswith("f") else "next_n48_s_model.py"
    assert proof["model_sha256"] == sha(H / model)
    if constants:
        assert proof["constants_sha256"] == sha(H / constants)
    else:
        assert proof["support_sha256"] == sha(H / "cedrus_partial_support.c")
    if "base_proof_sha256" in origin:
        suffix = "-partial-draft" if name == "cedrus512f" else "-singleton-draft" if name == "cedrus512s" else "-prefix-draft" if "384" in name else "-draft"
        source_proof = H / (name + suffix) / "draft-model-verification.json"
        assert origin["base_proof_sha256"] == sha(source_proof)
    records.append(dict(name=name, status="PASS", public_cases=160, complete_leaves=8,
                        cached_cases=40, source_sha256=proof["source_sha256"]))
print(json.dumps(records, indent=2), flush=True)
