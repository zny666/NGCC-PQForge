"""Freeze a verified s-profile and change only partial-lane C execution."""
import json
import shutil
import sys
from next_pair import H,R,C,paths,sha,save

name=sys.argv[1]
assert name in ("cedrus160s","cedrus256s")
identity,parameter,lane=paths(name)
assert lane.name.endswith("r38" if name=="cedrus160s" else "r39")
variant=name[6:]
draft=H/f"{name}-partial-draft"
origin=json.loads((draft/"draft-origin.json").read_text())
source=R/f"vendor/ngcc-opt-aarch64/{identity}/private/{variant}/cedrusc_batch.c"
assert sha(source)==origin["source_sha256"]
assert sha(draft/"cedrusc_batch.c")==origin["kernel_sha256"]
assert origin["full_batch_original_path_preserved"]
prior=R/"benchmarks/ngcc-opt-aarch64/evidence"/(parameter.lower()+"-batch-wots")
assert json.loads((prior/"main-workspace/verified.json").read_text())["status"]=="PASS"
original_lane=C/(f"{name}-breadth-"+("r30" if name=="cedrus160s" else "r31"))
assert json.loads((original_lane/"prior-raw-preservation.exit.json").read_text())["exit"]==0
proof=json.loads((draft/"partial-model-verification.json").read_text())
assert proof["status"]=="PASS"
assert proof["source_sha256"]==sha(draft/"cedrusc_batch.c")
assert proof["support_sha256"]==sha(H/"cedrus_partial_support.c")
lane.mkdir()
for filename in ("partial-model-verification.json","partial-model-link-with-utils.log",
                 "partial-model-link-with-utils.command.json","partial-model-link-with-utils.exit.json"):
    shutil.copy2(draft/filename,lane/filename)
shutil.copy2(H/"cedrus_partial_support.c",lane/"cedrus_partial_support.c")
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
shutil.copy2(draft/"cedrusc_batch.c",base/f"private/{variant}/cedrusc_batch.c")
before=lane/"installed/project/vendor/ngcc-opt-aarch64"/identity
diffs=[str(p.relative_to(base)) for p in base.rglob("*")
       if p.is_file() and p.read_bytes()!=(before/p.relative_to(base)).read_bytes()]
assert diffs==[f"private/{variant}/cedrusc_batch.c"]
save(lane/"selection.json",{"schema":1,"candidates":[{"id":identity,"parameters":[parameter],"backends":["reference"]}]})
save(lane/"source-preservation.json",dict(status="PASS",changed_files=diffs,
    descriptor_unchanged=True,shared_assembly_unchanged=True,
    change="Vectorize two and three active lanes; preserve full-batch and singleton paths.",
    draft_origin=origin))
save(lane/"frozen-inputs.json",dict(reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
    reference_root=str(R/"vendor/ngcc"),sources={
        str(p.relative_to(lane)):sha(p) for side in ("installed","candidate")
        for p in (lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
    note="Sparse kernel-only snapshots after original s-profile acceptance and actual-workspace verification."))
print("PARTIAL CEDRUS STAGED",name,lane,flush=True)
