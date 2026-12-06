"""Freeze all current theta sources; replace only the shared unrolled assembly."""
import json
import shutil
import sys
from next_pair import H,R,paths,sha,save

name=sys.argv[1]
identity,parameter,lane=paths(name)
assert name.startswith("phoenix") and lane.name.endswith("r34")
draft=H/"phoenix-rename-draft"
origin=json.loads((draft/"draft-origin.json").read_text())
assert sha(R/"vendor/ngcc-opt-aarch64/sign-19/asm/keccak.S")==origin["source_sha256"]
for gate in ("integer-model.json","native-model.json"):
    proof=json.loads((draft/gate).read_text())
    assert proof["status"]=="PASS" and proof["assembly_sha256"]==sha(draft/"keccak.S")
profiles=[f"Phoenix-SHAKE-{p}" for p in ("128f","192f","256f","384f")]
for profile in profiles:
    prior=R/"benchmarks/ngcc-opt-aarch64/evidence"/(profile.lower()+"-fused-theta")
    assert json.loads((prior/"main-workspace/verified.json").read_text())["status"]=="PASS"
config=json.loads((R/"vendor/ngcc-opt-aarch64/sign-19/implementation.json").read_text())
assert all(config["overrides"][p]["add"]==["asm/keccak.S"] for p in profiles)
lane.mkdir()
for filename in ("integer-model.json","native-model.json","program.json","draft-origin.json"):
    shutil.copy2(draft/filename,lane/("renaming-"+filename))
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
shutil.copy2(draft/"keccak.S",base/"asm/keccak.S")
prior=lane/"installed/project/vendor/ngcc-opt-aarch64"/identity
diffs=[str(p.relative_to(base)) for p in base.rglob("*") if p.is_file() and p.read_bytes()!=(prior/p.relative_to(base)).read_bytes()]
assert diffs==["asm/keccak.S"]
save(lane/"selection.json",{"schema":1,"candidates":[{"id":identity,"parameters":[parameter],"backends":["reference"]}]})
save(lane/"source-preservation.json",dict(status="PASS",changed_files=diffs,
    descriptor_unchanged=True,all_glue_sources_unchanged=True,
    promotion_requires_profiles=profiles,renaming_draft_origin=origin,
    change="24 rounds unrolled; rho/pi and chi reuse physical registers, restore canonical state at return.",
    shared_assembly_gate="All four frozen current profiles must independently PROMOTE."))
save(lane/"frozen-inputs.json",dict(reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
    reference_root=str(R/"vendor/ngcc"),sources={
        str(p.relative_to(lane)):sha(p) for side in ("installed","candidate")
        for p in (lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
    note="Sparse snapshots, current accepted theta baseline, ordinary O2, all four affected profiles gated."))
print("RENAMING STAGED",name,lane,flush=True)
