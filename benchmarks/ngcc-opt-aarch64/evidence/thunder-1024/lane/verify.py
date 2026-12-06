"""Verify the final SHA-256 binding and all recorded proof/source identities."""
import hashlib
import json
from pathlib import Path

L = Path(__file__).resolve().parent


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load(p):
    return json.loads(p.read_text())


binding = load(L / "FINAL-BINDING.json")
for name, digest in binding["files"].items():
    assert sha(L / name) == digest, name
proof = load(L / "proof-manifest.json")
for name, digest in proof["files"].items():
    assert sha(L / name) == digest, name
source = load(L / "source-manifest.json")
for name, item in source["files"].items():
    original = L / name if not name.startswith("/") else Path(name)
    assert sha(original) == sha(L / item["snapshot"]) == item["sha256"], name
for item in source["tools"].values():
    assert sha(Path(item["resolved"])) == item["sha256"]
for item in proof["binary_identities"].values():
    assert sha(Path(item["path"])) == item["sha256"]
assert sha(L / "head.tar") == source["archive_sha256"]
assert source["old_config_entries_exact"] is True
assert load(L / "patch-check.exit.json")["exit"] == 0
result = load(L / "result.json")
assert result["decision"] == binding["decision"] == "PROMOTE"
assert result["correctness"]["complete_generated_kat_records_per_side"] == 4100
assert result["performance"]["actual_samples_per_side"] == 90
assert result["approaches"][0]["formal_sequences"] == 1
assert result["baseline_counts"]["actual_csv_rows"] == source["table_rows"]
output = {"status": "PASS", "decision": result["decision"],
          "binding_files": len(binding["files"]), "proof_files": len(proof["files"]),
          "source_snapshots": len(source["files"]), "native_timing_sequences": 1,
          "patch_reconstruction": "PASS"}
(L / "seal-verification.json").write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps(output))
