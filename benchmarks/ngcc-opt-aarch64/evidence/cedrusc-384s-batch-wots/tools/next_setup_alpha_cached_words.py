"""Freeze accepted Alpha code and replace only its guarded word cache."""
import fcntl
import json
import shutil
import sys
from next_pair import H, R, C, paths, sha, save

name = sys.argv[1]
assert name in ("alpha160f", "alpha160s", "alpha256f", "alpha256s", "alpha384f", "alpha384s", "alpha512f", "alpha512s")
identity, parameter, lane = paths(name)
assert lane.name.endswith({"alpha160f":"r59","alpha160s":"r60","alpha256f":"r62","alpha256s":"r63","alpha384f":"r68","alpha384s":"r69","alpha512f":"r64","alpha512s":"r65"}[name])
prefix = "alpha160" if name=="alpha160f" else name
draft = H / (name+"-cached-words-draft")
proof = json.loads((draft/"draft-model-verification.json").read_text())
origin = json.loads((draft/"draft-origin.json").read_text())
assert proof["status"]=="PASS" and proof["cached_kernel_guard_alias_cases"]==40
assert proof["guarded_batch_cases"]==160 and proof["captured_leaves"]==8
model={"alpha384f":"next_alpha384_model.py","alpha384s":"next_n48_s_model.py"}.get(name,"next_alpha_n64_model.py" if name in ("alpha512f","alpha512s") else "next_alpha_model.py")
assert proof["model_sha256"]==sha(H/model)
assert proof["source_sha256"]==sha(draft/(prefix+"_batch.c"))==origin["kernel_sha256"]
assert proof["parameter_header_sha256"]==sha(origin["parameter_header"])
assert proof["constants_sha256"]==sha(H/"alpha_draft_constants.c")
prior_round={"alpha160f":"r33","alpha160s":"r36","alpha256f":"r40","alpha256s":"r37","alpha384f":"r47","alpha384s":"r49","alpha512f":"r54","alpha512s":"r55"}[name]
with (H.parent/"main-publication.lock").open("a+b") as lease:
    fcntl.flock(lease,fcntl.LOCK_EX)
    assert sha(origin["source"])==origin["source_sha256"]
    accepted_source=R/"vendor/ngcc-opt-aarch64"/identity/"private"/name[5:]/(prefix+"_batch.c")
    assert sha(accepted_source)==origin["source_sha256"]
    prior_suffix="-leaf-prefix-wots" if name in ("alpha384f","alpha384s") else "-seed-prefix-wots" if name in ("alpha512f","alpha512s") else "-batch-wots"
    prior=R/"benchmarks/ngcc-opt-aarch64/evidence"/(parameter.lower()+prior_suffix)
    if name in ("alpha512f","alpha512s"):
        assert sha(H/(name+"-draft")/"draft-model-verification.json")==origin["base_proof_sha256"]
    if name in ("alpha384f","alpha384s"):
        assert sha(H/(name+"-prefix-draft")/"draft-model-verification.json")==origin["base_proof_sha256"]
    assert json.loads((prior/"main-workspace/verified.json").read_text())["status"]=="PASS"
    assert json.loads((C/f"{name}-breadth-{prior_round}/prior-raw-preservation.exit.json").read_text())["exit"]==0
    lane.mkdir()
    for filename in ("draft-model-verification.json","draft-model-link.log",
                     "draft-model-link.command.json","draft-model-link.exit.json"):
        shutil.copy2(draft/filename,lane/filename)
    shutil.copy2(H/"alpha_draft_constants.c",lane/"alpha_draft_constants.c")
    for side in ("installed","candidate"):
        root=lane/side/"project"
        root.mkdir(parents=True)
        for folder in ("tools","src","include","cmake","tests","metadata"):
            shutil.copytree(R/folder,root/folder,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
        shutil.copy2(R/"CMakeLists.txt",root/"CMakeLists.txt")
        (root/"vendor").mkdir()
        (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
        base=root/"vendor/ngcc-opt-aarch64"/identity
        base.parent.mkdir()
        shutil.copytree(R/"vendor/ngcc-opt-aarch64"/identity,base)
        shutil.copytree(R/"vendor/ngcc-opt-aarch64/_shared/sm3",base.parent/"_shared/sm3")
    base=lane/"candidate/project/vendor/ngcc-opt-aarch64"/identity
    relative=f"private/{name[5:]}/{prefix}_batch.c"
    shutil.copy2(draft/(prefix+"_batch.c"),base/relative)
    before=lane/"installed/project/vendor/ngcc-opt-aarch64"/identity
    diffs=[str(p.relative_to(base)) for p in base.rglob("*") if p.is_file() and
           p.read_bytes()!=(before/p.relative_to(base)).read_bytes()]
    assert diffs==[relative]
    save(lane/"selection.json",{"schema":1,"candidates":[
        {"id":identity,"parameters":[parameter],"backends":["reference"]}]})
    save(lane/"source-preservation.json",dict(status="PASS",changed_files=diffs,
        descriptor_unchanged=True,shared_assembly_unchanged=True,draft_origin=origin,
        change=origin["changed_scope"]))
    save(lane/"frozen-inputs.json",dict(reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
        reference_root=str(R/"vendor/ngcc"),sources={
            str(p.relative_to(lane)):sha(p) for side in ("installed","candidate")
            for p in (lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
        note="Sparse kernel-only snapshots captured together under publication lock."))
print("ALPHA CACHED WORDS STAGED",name,flush=True)
