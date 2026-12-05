"""Read-only hash audit with a separate finalization receipt."""
import hashlib
import json
from pathlib import Path

LANE = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


binding = json.loads((LANE / "FINAL-BINDING.json").read_text())
for relative, digest in binding["files"].items():
    assert sha(LANE / relative) == digest, relative
proof = json.loads((LANE / "proof-manifest.json").read_text())
for relative, digest in proof["files"].items():
    assert sha(LANE / relative) == digest, relative
for identity in proof["cache_only_binary_identities"].values():
    assert sha(Path(identity["path"])) == identity["sha256"]
manifest = json.loads((LANE / "source-manifest.json").read_text())
for original, identity in manifest["files"].items():
    assert sha(LANE / identity["snapshot"]) == identity["sha256"]
for identity in manifest["tools"].values():
    assert sha(Path(identity["resolved"])) == identity["sha256"]
assert json.loads((LANE / "patch-check.exit.json").read_text())["exit"] == 0
assert json.loads((LANE / "seal.exit.json").read_text())["exit"] == 0
result = {"schema": 1, "status": "PASS", "decision": binding["decision"],
          "binding_sha256": sha(LANE / "FINAL-BINDING.json"),
          "verified_proof_files": len(proof["files"]),
          "verified_source_files": len(manifest["files"]),
          "patch_check_exit": 0}
(LANE / "seal-verification.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result))
