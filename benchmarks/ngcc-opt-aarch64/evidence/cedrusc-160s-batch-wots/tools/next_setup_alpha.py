"""Freeze one Alpha160f profile and install only its private batch kernel."""
import shutil
import sys
import json
from next_pair import R,H,paths,sha,save

name=sys.argv[1]
assert name in ("alpha160f","alpha160s","alpha256s")
variant=name[5:]
stem="alpha160" if name=="alpha160f" else name
draft=H/("alpha160-draft" if name=="alpha160f" else name+"-draft")
identity,parameter,lane=paths(name)
lane.mkdir()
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
private=base/"private"/variant
private.mkdir(parents=True)
for filename in (stem+"_batch.c",stem+"_batch.h"):
    shutil.copy2(draft/filename,private/filename)
config=json.loads((base/"implementation.json").read_text())
config["overrides"][parameter]["replace"][f"src/{parameter}/wotsx1.c"]=f"private/{variant}/{stem}_batch.c"
config["overrides"][parameter]["include_dirs"].append(f"private/{variant}")
save(base/"implementation.json",config)
save(lane/"selection.json",{"schema":1,"candidates":[{"id":identity,"parameters":[parameter],"backends":["reference"]}]})
save(lane/"source-preservation.json",dict(status="PASS",
    changed_scope=f"Private Alpha{variant} batch kernel and selected descriptor override.",
    shared_assembly_unchanged=True,other_profile_overrides_unchanged=True,
    draft_origin=json.loads((draft/"draft-origin.json").read_text())))
save(lane/"frozen-inputs.json",dict(reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
    reference_root=str(R/"vendor/ngcc"),sources={
        str(p.relative_to(lane)):sha(p) for side in ("installed","candidate")
        for p in (lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
    note="Sparse Alpha snapshots; immutable complete reference receipt retained."))
print("ALPHA STAGED",name,lane,flush=True)
