"""Read-only byte and statistics verification; never retimes."""
import json
from pathlib import Path
import sys
from lane import L, S, sha

binding = json.loads((L / "FINAL-BINDING.json").read_text())
for name, digest in binding["files"].items():
    assert sha(L / name) == digest, name
proof = json.loads((L / "proof-manifest.json").read_text())
for name, digest in proof["files"].items():
    assert sha(L / name) == digest, name
for identity in proof["cache_only_binary_identities"].values():
    assert sha(Path(identity["path"])) == identity["sha256"]
manifest = json.loads((L / "source-manifest.json").read_text())
for identity in manifest["files"].values():
    assert sha(L / identity["snapshot"]) == identity["sha256"]
for identity in manifest["tools"].values():
    assert sha(Path(identity["resolved"])) == identity["sha256"]
sys.path.insert(0, str(S / "breadth-r05"))
from review_hash_samples import review
paths = {side: [str(L / f"formal-{side}-{batch}.json") for batch in range(3)]
         for side in ("installed", "candidate")}
statistics = review("hash-30", "ZC-DM-1280-512", paths, 256)
assert statistics == json.loads((L / "timing-review.json").read_text())
assert json.loads((L / "patch-check.exit.json").read_text())["exit"] == 0
assert json.loads((L / "seal.exit.json").read_text())["exit"] == 0
result = {"schema": 1, "status": "PASS", "decision": binding["decision"],
    "binding_sha256": sha(L / "FINAL-BINDING.json"), "verified_proof_files": len(proof["files"]),
    "verified_source_files": len(manifest["files"]), "raw_statistics_reproduced": True, "patch_check_exit": 0}
(L / "seal-verification.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result))
