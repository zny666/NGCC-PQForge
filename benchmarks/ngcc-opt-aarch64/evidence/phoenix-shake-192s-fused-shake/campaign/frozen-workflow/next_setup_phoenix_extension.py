"""Enable accepted fused SHAKE for one profile; preserve all shared assembly."""
import json
import shutil
import sys
from next_pair import H,R,paths,sha,save

name=sys.argv[1]
assert name in ("phoenix128s","phoenix192s","phoenix256s","phoenix384s","phoenix512f","phoenix512s")
identity,parameter,lane=paths(name)
accepted=R/"benchmarks/ngcc-opt-aarch64/evidence/phoenix-shake-128f-fused-theta"
assert json.loads((accepted/"main-workspace/verified.json").read_text())["status"]=="PASS"
config=json.loads((R/"vendor/ngcc-opt-aarch64/sign-19/implementation.json").read_text())
assert config["overrides"][parameter]["add"]==[]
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
entry=config["overrides"][parameter]
assert not entry["defines"]
entry["replace"].update({"hash_shake.c":"glue/phoenix-shake/hash.c",
    "fips202.c":"glue/phoenix-shake/fips202.c",
    "thash_shake_simple.c":"glue/phoenix-shake/thash.c"})
entry["add"]=["asm/keccak.S"]
save(base/"implementation.json",config)
prior=lane/"installed/project/vendor/ngcc-opt-aarch64"/identity
diffs=[str(p.relative_to(base)) for p in base.rglob("*")
       if p.is_file() and p.read_bytes()!=(prior/p.relative_to(base)).read_bytes()]
assert diffs==["implementation.json"]
save(lane/"selection.json",{"schema":1,"candidates":[{"id":identity,"parameters":[parameter],"backends":["reference"]}]})
save(lane/"source-preservation.json",dict(status="PASS",changed_files=diffs,
    all_assembly_unchanged=True,all_glue_sources_unchanged=True,
    promotion_requires_profiles=[parameter],other_profile_overrides_unchanged=True,
    change="Enable existing accepted fused SHAKE paths for one additional parameter, including the reference context reseeding behavior.",
    accepted_assembly_sha256=sha(base/"asm/keccak.S")))
save(lane/"frozen-inputs.json",dict(reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
    reference_root=str(R/"vendor/ngcc"),sources={
        str(p.relative_to(lane)):sha(p) for side in ("installed","candidate")
        for p in (lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
    note="Sparse single-profile descriptor extension; shared assembly and glue unchanged; reference/current/new same-batch comparison required."))
print("PHOENIX EXTENSION STAGED",name,flush=True)
