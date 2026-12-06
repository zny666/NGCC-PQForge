"""Read-only verification of the lane seal, closure and timing gate."""
import hashlib
import json
from pathlib import Path
import sys

L = Path(__file__).resolve().parent


def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def check(item):
    assert sha(L / item["path"]) == item["sha256"], item["path"]


seal = json.loads((L / "sealed.json").read_text())
for relative, digest in seal["artifacts"].items():
    assert sha(L / relative) == digest
result = json.loads((L / "result.json").read_text())
assert result["schema"] == 1 and result["status"] == "PROMOTE"
proof = json.loads((L / "proof-manifest.json").read_text())
for relative, digest in proof["artifact_hashes"].items():
    assert sha(L / relative) == digest, relative
for record in proof["command_records"]:
    for item in record["artifacts"]:
        check(item)
source = json.loads((L / "source-manifest.json").read_text())
for selected in source["selected"].values():
    for item in selected.values():
        check(item)
for item in source["overlay"].values():
    check(item)
for deps in source["dependencies"].values():
    for item in deps:
        check(item)
for item in source["runner"]["dependencies"] + source["runner"]["toolchain"]:
    check(item)
for item in source["runner"]["sources"].values():
    check(item)
for library in result["libraries"].values():
    assert sha(L / library["lane_path"]) == library["sha256"]
sys.path.insert(0, str(L / "parent-tools"))
from review_hash_samples import review
paths = {side: [str(L / f"formal-{side}-{i}.json") for i in range(3)]
         for side in ("installed", "candidate")}
recomputed = review("hash-27", "Vedak-512", paths, 256)
assert recomputed == json.loads((L / "timing-review.json").read_text())
assert recomputed["parent_timing_gate"] == "PASS"
print(json.dumps({"status": "PASS", "result_schema": 1, "runner_schema": 1,
                  "decision": "PROMOTE", "sealed_sha256": sha(L / "sealed.json"),
                  "command_records": len(proof["command_records"]),
                  "proof_artifacts": len(proof["artifact_hashes"]),
                  "dependency_groups": len(source["dependencies"]),
                  "result": str(L / "result.json")}))
