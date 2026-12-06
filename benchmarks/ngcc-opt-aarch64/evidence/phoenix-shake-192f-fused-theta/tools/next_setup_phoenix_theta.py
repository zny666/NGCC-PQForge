"""Freeze the current fused overlay; change only shared theta assembly."""
import json
import shutil
import sys
from next_pair import H,R,paths,sha,save

name=sys.argv[1]
identity,parameter,lane=paths(name)
assert name.startswith("phoenix") and lane.name.endswith("r28")
origin=json.loads((H/"phoenix-theta-draft/draft-origin.json").read_text())
source=R/"vendor/ngcc-opt-aarch64/sign-19/asm/keccak.S"
assert sha(source)==origin["source_sha256"]
for profile in ("128f","192f","256f","384f"):
    prior=R/"benchmarks/ngcc-opt-aarch64/evidence"/f"phoenix-shake-{profile}-compact-chi"
    assert json.loads((prior/"main-workspace/verified.json").read_text())["status"]=="PASS"
config=json.loads((R/"vendor/ngcc-opt-aarch64/sign-19/implementation.json").read_text())
profiles=[f"Phoenix-SHAKE-{p}" for p in ("128f","192f","256f","384f")]
assert all(config["overrides"][p]["add"]==["asm/keccak.S"] for p in profiles)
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
shutil.copy2(H/"phoenix-theta-draft/keccak.S",base/"asm/keccak.S")
prior=lane/"installed/project/vendor/ngcc-opt-aarch64"/identity
diffs=[str(p.relative_to(base)) for p in base.rglob("*") if p.is_file() and p.read_bytes()!=(prior/p.relative_to(base)).read_bytes()]
assert diffs==["asm/keccak.S"]
save(lane/"selection.json",{"schema":1,"candidates":[{"id":identity,"parameters":[parameter],"backends":["reference"]}]})
save(lane/"source-preservation.json",dict(status="PASS",changed_files=diffs,
    descriptor_unchanged=True,all_glue_sources_unchanged=True,
    promotion_requires_profiles=profiles,theta_draft_origin=origin,
    change="Theta XAR and EOR3 with zero register initialized once per round.",
    shared_assembly_gate="All four current fused profiles must independently PROMOTE; no rejected-profile projection permitted."))
save(lane/"frozen-inputs.json",dict(reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
    reference_root=str(R/"vendor/ngcc"),
    sources={str(p.relative_to(lane)):sha(p) for side in ("installed","candidate")
             for p in (lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
    note="Sparse snapshots. Reference, frozen current compact chi, and candidate theta each use ordinary O2 builds."))
print("THETA STAGED",name,lane,flush=True)
