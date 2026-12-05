import json
from pathlib import Path
from lane import L, sha, save

binding = json.loads((L / "FINAL-BINDING.json").read_text())
for name, digest in binding["files"].items(): assert sha(L / name) == digest
proof = json.loads((L / "proof-manifest.json").read_text())
for name, digest in proof["files"].items(): assert sha(L / name) == digest, name
for name, item in proof["binaries"].items(): assert sha(Path(item["path"])) == item["sha256"], name
source = json.loads((L / "source-manifest.json").read_text())
for name, item in source["files"].items():
    assert sha(L / item["snapshot"]) == item["sha256"], name
for name in ("seal", "patch-check"):
    assert json.loads((L / (name + ".exit.json")).read_text())["exit"] == 0
save(L / "seal-verification.json", {"status": "PASS", "decision": binding["decision"],
    "bound_files": len(binding["files"]), "proof_files": len(proof["files"]),
    "source_snapshots": len(source["files"]), "binaries": len(proof["binaries"]),
    "patch_apply_check": "PASS", "formal_retiming": False})
print((L / "seal-verification.json").read_text())
