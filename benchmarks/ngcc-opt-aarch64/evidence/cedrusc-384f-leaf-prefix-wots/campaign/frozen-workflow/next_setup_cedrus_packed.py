"""Freeze accepted N20 batching and change only its fixed message word packing."""
import shutil
import json
from next_pair import H,R,paths,sha,save

name="cedrus160f"
identity,parameter,lane=paths(name)
assert lane.name.endswith("r32")
draft=H/"cedrus160-packed-draft"
origin=json.loads((draft/"draft-origin.json").read_text())
source=R/"vendor/ngcc-opt-aarch64/sign-03/private/160f/cedrusc_batch.c"
assert sha(source)==origin["source_sha256"]
prior=R/"benchmarks/ngcc-opt-aarch64/evidence/cedrusc-160f-batch-wots/main-workspace/verified.json"
assert json.loads(prior.read_text())["status"]=="PASS"
proof=json.loads((draft/"packed-model-verification.json").read_text())
assert proof["status"]=="PASS" and proof["source_sha256"]==sha(draft/"cedrusc_batch.c")
assert proof["support_sha256"]==sha(H/"cedrus_partial_support.c")
lane.mkdir()
for filename in ("packed-model-verification.json","packed-model-link-with-utils.log",
                 "packed-model-link-with-utils.command.json","packed-model-link-with-utils.exit.json"):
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
shutil.copy2(draft/"cedrusc_batch.c",base/"private/160f/cedrusc_batch.c")
before=lane/"installed/project/vendor/ngcc-opt-aarch64"/identity
diffs=[str(p.relative_to(base)) for p in base.rglob("*") if p.is_file() and p.read_bytes()!=(before/p.relative_to(base)).read_bytes()]
assert diffs==["private/160f/cedrusc_batch.c"]
save(lane/"selection.json",{"schema":1,"candidates":[{"id":identity,"parameters":[parameter],"backends":["reference"]}]})
save(lane/"source-preservation.json",dict(status="PASS",changed_files=diffs,
    descriptor_unchanged=True,shared_assembly_unchanged=True,
    change="Pack fixed N20 message directly into SM3 words; unchanged four-lane scheduler.",draft_origin=origin))
save(lane/"frozen-inputs.json",dict(reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
    reference_root=str(R/"vendor/ngcc"),sources={
        str(p.relative_to(lane)):sha(p) for side in ("installed","candidate")
        for p in (lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
    note="Sparse N20 kernel-only snapshots; freeze after prior CEDRUS descriptor publications finish."))
print("PACKED CEDRUS STAGED",lane,flush=True)
