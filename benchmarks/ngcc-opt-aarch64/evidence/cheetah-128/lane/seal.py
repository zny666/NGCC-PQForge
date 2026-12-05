import hashlib
import json
from pathlib import Path

L = Path(__file__).resolve().parent
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def load(path):
    return json.loads(path.read_text())

proof = load(L/"proof-manifest.json")
lane = L/"lane.py"
added_action = '    elif action == "seal":\n        run("seal", [sys.executable, "-B", LANE/"seal.py"], native=True)\n'
old_lane = lane.read_text().replace(added_action, "", 1).encode()
assert hashlib.sha256(old_lane).hexdigest() == proof["files"]["lane.py"]["sha256"]
proof["files"]["lane.py"] = {"sha256":sha(lane),"bytes":lane.stat().st_size}
for name, entry in proof["files"].items():
    path = L/name
    assert path.stat().st_size == entry["bytes"] and sha(path) == entry["sha256"], name
sources = load(L/"source-manifest.json")
for side, entry in sources["sides"].items():
    assert sha(L/entry["library"]) == entry["library_sha256"]
    for name, info in entry["source_closure"].items():
        assert sha(L/name) == sha(L/info["snapshot"]) == info["sha256"], name
for name, digest in sources["external_dependencies"].items():
    assert sha(Path(name)) == digest, name
for name, digest in load(L/"result.json")["raw_files_sha256"].items():
    assert sha(L/name) == digest
for path in L.glob("*.exit.json"):
    rc = load(path)["exit"]
    assert rc == 0 or (path.name in ("kat-installed.exit.json","kat-candidate.exit.json") and rc == 2)
patch = (L/"promotion.patch").read_text().splitlines()
assert patch[0] == "*** Begin Patch" and patch[-1] == "*** End Patch"
update = patch[1].removeprefix("*** Update File: ")
assert patch[2] == "@@"
end = next(i for i,line in enumerate(patch) if line.startswith("*** Add File: "))
old = "\n".join(line[1:] for line in patch[3:end] if line.startswith("-"))+"\n"
new = "\n".join(line[1:] for line in patch[3:end] if line.startswith("+"))+"\n"
base = (L/"installed/project"/update).read_text()
assert base.count(old) == 1
assert base.replace(old,new,1) == (L/"candidate/project"/update).read_text()
added = patch[end].removeprefix("*** Add File: ")
assert not (L/"installed/project"/added).exists()
assert "\n".join(line[1:] for line in patch[end+1:-1])+"\n" == (L/"candidate/project"/added).read_text()
for name in ("seal.py","finish.command.json","finish.log","finish.exit.json","seal.command.json"):
    path = L/name
    proof["files"][name] = {"sha256":sha(path),"bytes":path.stat().st_size}
proof["note"] = "Self manifest and in-flight seal.log/seal.exit.json excluded; completed finish receipt and seal source/command included."
(L/"proof-manifest.json").write_text(json.dumps(proof,indent=2,sort_keys=True)+"\n")
binding = {"status":"SEALED", "baseline_head":proof["baseline_head"],
           "verified_artifacts":len(proof["files"]), "proof_manifest_sha256":sha(L/"proof-manifest.json"),
           "result_sha256":sha(L/"result.json"), "patch_sha256":sha(L/"promotion.patch"),
           "seal_source_sha256":sha(L/"seal.py"),
           "shared_budget":"/Users/bytedance/Library/Caches/pqforge-supervision/four-worker-budget/budget.py",
           "native_slot_limit":4,"build_jobs":1,"math_threads":1,
           "finish_receipts":{name:sha(L/name) for name in ("finish.command.json","finish.log","finish.exit.json")}}
(L/"FINAL-BINDING.json").write_text(json.dumps(binding,indent=2)+"\n")
print("SEALED", len(proof["files"]), "artifacts; patch replay and source/raw/module hashes verified")
