"""Bind same-batch current timing to frozen workspace overlay and compiler inputs."""
import json
import shlex
import sys
from next_pair import paths, R, sha, save, run

name=sys.argv[1]
identity,parameter,lane=paths(name)
root=lane/"installed/project"
receipt=json.loads((lane/"current/build"/f"{identity}.build.json").read_text())
frozen=json.loads((lane/"frozen-inputs.json").read_text())
assert receipt["build_exit"]==0
for rel,digest in receipt["inputs_sha256"].items():
    assert sha(root/rel)==digest
    assert sha(receipt["source_snapshot"]+"/"+rel)==digest
    if rel.startswith("vendor/ngcc-opt-aarch64/"):
        assert frozen["sources"]["installed/project/"+rel]==digest
accepted=json.loads((lane/"candidate/build"/f"{identity}.build.json").read_text())
for key in ("compile_flags","cxxflags","assembly_flags"):
    assert receipt[key].replace(str(root),"<PROJECT>")==accepted[key].replace(str(lane/"candidate/project"),"<PROJECT>")
lib=lane/"current/build/modules"/identity/"lib"/f"lib{parameter}.so"
assert sha(lib)==receipt["modules"][0]["sha256"]
api=json.loads((lane/"api-current-bound.json").read_text())
assert api["status"]=="PASS" and len(api["raw_sha256"])==9
assert any(entry["path"]==str(lib) and entry["sha256"]==sha(lib) for entry in api["libraries"])
save(lane/"current-baseline-verification.json",dict(status="PASS",
    frozen_current_overlay=True,all_inputs_verified=True,ordinary_flags_equal=True,
    library=dict(path=str(lib),sha256=sha(lib)),
    compiler_receipt_sha256=sha(lane/"current/build"/f"{identity}.build.json"),
    full_api_checks=api["paired_exact_checks"],raw_sha256=api["raw_sha256"]))
print("CURRENT VERIFIED",name,flush=True)
