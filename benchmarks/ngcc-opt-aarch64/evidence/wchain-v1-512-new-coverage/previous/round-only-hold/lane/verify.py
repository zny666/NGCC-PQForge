import json
from pathlib import Path
from lane import L, sha, save
proof = json.loads((L/"proof-manifest.json").read_text())
for relative,digest in proof["files"].items():
    assert sha(L/relative) == digest, relative
for identity in proof["cache_only_binary_identities"].values():
    assert sha(Path(identity["path"])) == identity["sha256"]
manifest = json.loads((L/"source-manifest.json").read_text())
for key,identity in manifest["files"].items():
    assert sha(L/identity["snapshot"]) == identity["sha256"], key
for identity in manifest["tools"].values():
    assert sha(Path(identity["resolved"])) == identity["sha256"]
assert json.loads((L/"patch-check.exit.json").read_text())["exit"] == 0
assert json.loads((L/"seal.exit.json").read_text())["exit"] == 0
save(L/"seal-verification.json",{"schema":1,"status":"PASS","decision":"HOLD",
     "proof_manifest_sha256":sha(L/"proof-manifest.json"),"proof_files":len(proof["files"]),
     "source_files":len(manifest["files"]),"patch_check_exit":0})
print((L/"seal-verification.json").read_text())
