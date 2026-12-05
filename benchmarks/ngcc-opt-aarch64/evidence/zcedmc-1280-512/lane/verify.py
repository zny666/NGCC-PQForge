"""Read-only sealed byte audit with independent raw-statistic recalculation."""
import json
from pathlib import Path
import sys
from lane import LANE, SUP, sha, write

sys.path.insert(0, str(SUP / "breadth-r05"))
from review_hash_samples import review


def load(path):
    return json.loads(path.read_text())


binding = load(LANE / "FINAL-BINDING.json")
for name, digest in binding["files"].items():
    assert sha(LANE / name) == digest, name
proof = load(LANE / "proof-manifest.json")
for name, digest in proof["files"].items():
    assert sha(LANE / name) == digest, name
for value in proof["cache_only_binary_identities"].values():
    assert sha(Path(value["path"])) == value["sha256"]
assert sha(Path(proof["archive"]["path"])) == proof["archive"]["sha256"]
manifest = load(LANE / "source-manifest.json")
for name, value in manifest["files"].items():
    assert sha(LANE / value["snapshot"]) == value["sha256"], name
for value in manifest["tools"].values():
    assert sha(Path(value["resolved"])) == value["sha256"]
for relative, digest in manifest["installed_libraries"].items():
    assert sha(LANE / relative) == digest
for name in ("seal", "patch-check"):
    assert load(LANE / (name + ".exit.json"))["exit"] == 0
paths = {side: [str(LANE / f"formal-{side}-{batch}.json") for batch in range(3)] for side in ("installed", "candidate")}
assert review("hash-32", "ZC-EDMC-1280-512", paths, 256) == load(LANE / "timing-review.json")
result = {"schema": 1, "status": "PASS", "decision": binding["decision"],
    "binding_sha256": sha(LANE / "FINAL-BINDING.json"), "verified_proof_files": len(proof["files"]),
    "verified_source_files": len(manifest["files"]), "raw_statistics_reproduced_exactly": True,
    "patch_check_exit": 0}
write(LANE / "seal-verification.json", result)
print(json.dumps(result))
