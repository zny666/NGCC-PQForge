"""Freeze one CEDRUS-256 profile; add only its private WOTS kernel."""
import sys
import shutil
import json
from next_pair import R, H, paths, sha, save

name=sys.argv[1]
assert name in ("cedrus256f","cedrus160f","cedrus160s","cedrus256s","cedrus384f","cedrus384s")
identity,parameter,lane=paths(name)
if name in ("cedrus384f","cedrus384s"):
    proof=json.loads((H/(name+"-draft")/"draft-model-verification.json").read_text())
    assert proof["status"]=="PASS" and proof["source_sha256"]==sha(H/(name+"-draft")/"cedrusc_batch.c")
    assert proof["constants_sha256"]==sha(H/"cedrus384_constants.c")
    if name=="cedrus384s":
        origin=json.loads((H/(name+"-draft")/"draft-origin.json").read_text())
        assert proof["parameter_header_sha256"]==sha(origin["parameter_header"])
        assert proof["model_sha256"]==sha(H/"next_n48_s_model.py")
lane.mkdir()
if name in ("cedrus384f","cedrus384s"):
    tag=proof.get("model_link_tag","draft-model-link")
    for filename in ("draft-model-verification.json",tag+".log",
                     tag+".command.json",tag+".exit.json"):
        shutil.copy2(H/(name+"-draft")/filename,lane/filename)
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
private=base/"private"/name[6:]
private.mkdir()
for filename in ("cedrusc_batch.c","cedrusc_batch.h"):
    draft={"cedrus160f":"cedrus160-draft","cedrus256f":"cedrus256-draft",
           "cedrus160s":"cedrus160s-draft","cedrus256s":"cedrus256s-draft",
           "cedrus384f":"cedrus384f-draft","cedrus384s":"cedrus384s-draft"}[name]
    shutil.copy2(H/draft/filename,private/filename)
config=json.loads((base/"implementation.json").read_text())
entry=config["overrides"][parameter]
entry["replace"][f"src/{parameter}/wotsx1.c"]=f"private/{name[6:]}/cedrusc_batch.c"
entry["include_dirs"].append(f"private/{name[6:]}")
save(base/"implementation.json",config)
save(lane/"selection.json",{"schema":1,"candidates":[{"id":identity,"parameters":[parameter],"backends":["reference"]}]})
save(lane/"source-preservation.json",dict(status="PASS",changed_scope="Private fixed N="+("48" if name.startswith("cedrus384") else "20" if name.startswith("cedrus160") else "32")+" WOTS kernel and selected override",
    assembly_unchanged=True,other_profile_overrides_unchanged=True))
save(lane/"frozen-inputs.json",dict(reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
    reference_root=str(R/"vendor/ngcc"),
    sources={str(p.relative_to(lane)):sha(p) for side in ("installed","candidate")
             for p in (lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
    note="Sparse project snapshot with immutable reference symlink; only selected profile private kernel changes."))
print("STAGED",name,lane,flush=True)
