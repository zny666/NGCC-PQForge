"""Freeze accepted N48 batching and change only its private leaf-prefix C."""
import json
import shutil
from next_pair import H,R,C,paths,sha,save

name="cedrus384f"
identity,parameter,lane=paths(name)
assert lane.name.endswith("r44")
draft=H/"cedrus384f-prefix-draft"
origin=json.loads((draft/"draft-origin.json").read_text())
source=R/f"vendor/ngcc-opt-aarch64/{identity}/private/384f/cedrusc_batch.c"
assert sha(source)==origin["source_sha256"]
assert sha(draft/"cedrusc_batch.c")==origin["kernel_sha256"]
proof=json.loads((draft/"draft-model-verification.json").read_text())
assert proof["status"]=="PASS" and proof["source_sha256"]==sha(draft/"cedrusc_batch.c")
assert proof["constants_sha256"]==sha(H/"cedrus384_constants.c")
prior=R/"benchmarks/ngcc-opt-aarch64/evidence/cedrusc-384f-batch-wots"
assert json.loads((prior/"main-workspace/verified.json").read_text())["status"]=="PASS"
assert json.loads((C/"cedrus384f-breadth-r41/prior-raw-preservation.exit.json").read_text())["exit"]==0
lane.mkdir()
for filename in ("draft-model-verification.json","draft-model-link.log",
                 "draft-model-link.command.json","draft-model-link.exit.json"):
    shutil.copy2(draft/filename,lane/filename)
shutil.copy2(H/"cedrus384_constants.c",lane/"cedrus384_constants.c")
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
shutil.copy2(draft/"cedrusc_batch.c",base/"private/384f/cedrusc_batch.c")
before=lane/"installed/project/vendor/ngcc-opt-aarch64"/identity
diffs=[str(p.relative_to(base)) for p in base.rglob("*")
       if p.is_file() and p.read_bytes()!=(before/p.relative_to(base)).read_bytes()]
assert diffs==["private/384f/cedrusc_batch.c"]
save(lane/"selection.json",{"schema":1,"candidates":[{"id":identity,"parameters":[parameter],"backends":["reference"]}]})
save(lane/"source-preservation.json",dict(status="PASS",changed_files=diffs,
    descriptor_unchanged=True,shared_assembly_unchanged=True,draft_origin=origin,
    change="Reuse the invariant first message block within one WOTS leaf."))
save(lane/"frozen-inputs.json",dict(reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
    reference_root=str(R/"vendor/ngcc"),sources={
        str(p.relative_to(lane)):sha(p) for side in ("installed","candidate")
        for p in (lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
    note="Sparse single-kernel snapshot after original N48 batch acceptance, independent integer and guarded draft proof."))
print("CEDRUS384F PREFIX STAGED",flush=True)
