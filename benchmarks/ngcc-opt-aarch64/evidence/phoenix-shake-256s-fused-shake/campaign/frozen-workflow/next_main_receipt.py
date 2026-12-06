"""Attach actual main-workspace build verification to published evidence."""
import json
import fcntl
from pathlib import Path
import re
import shlex
import sys
from next_pair import H, R, paths, libraries, sha, save, run, evidence_folder, selected_config_equal
from next_parameter_descriptor import published_profile, published_compiled_source

name = sys.argv[1]
identity,parameter,lane = paths(name)
folder = evidence_folder(name)
dest = R / "benchmarks/ngcc-opt-aarch64/evidence" / folder
accepted = json.loads((lane / "candidate/build" / f"{identity}.build.json").read_text())
main_path = lane / "main/build" / f"{identity}.build.json"
main = json.loads(main_path.read_text())
assert main["build_exit"]==0
differences={rel:dict(accepted=accepted["inputs_sha256"].get(rel),main=main["inputs_sha256"].get(rel))
    for rel in set(main["inputs_sha256"])|set(accepted["inputs_sha256"])
    if main["inputs_sha256"].get(rel)!=accepted["inputs_sha256"].get(rel)}
dependencies={}
cwd=lane/"main/work"/identity
for index,line in enumerate((lane/"main/build"/f"{identity}.build.log").read_text().splitlines()):
    if not line.startswith("clang ") or " -c " not in line: continue
    argv=shlex.split(line); argv.remove("-c")
    out=argv.index("-o"); del argv[out:out+2]
    tag=f"dependency-main-{index}"
    run(lane,tag,[*argv,"-M","-MT","proof"],cwd)
    text=(lane/(tag+".log")).read_text().replace("\\\n","")
    for rule in re.split(r"(?:^|\n)[^\n:]+:\s*",text)[1:]:
        for item in shlex.split(rule):
            p=Path(item); p=(p if p.is_absolute() else cwd/p).resolve()
            if p.is_file(): dependencies[str(p)]=sha(p)
assert dependencies
lease=(H.parent/"main-publication.lock").open("a+b")
fcntl.flock(lease,fcntl.LOCK_EX)
for rel,digest in main["inputs_sha256"].items():
    assert sha(Path(main["source_snapshot"])/rel)==digest,rel
descriptor_bindings={}
added_peer_sources={}
if name.startswith(("cedrus","alpha","pike","resolved")):
    descriptor_rel=f"vendor/ngcc-opt-aarch64/{identity}/implementation.json"
    selected_config_equal(json.loads((lane/"candidate/project"/descriptor_rel).read_text()),
                          json.loads((R/descriptor_rel).read_text()),parameter)
for rel in differences:
    assert str((R/rel).resolve()) not in dependencies
    if rel==f"vendor/ngcc-opt-aarch64/{identity}/implementation.json" and name.startswith("phoenix") and lane.name.endswith(("r25","r26")):
        a=json.loads((lane/"candidate/project"/rel).read_text())
        b=json.loads((R/rel).read_text())
        projection=json.loads((dest/"publication.json").read_text())["descriptor_projection"]
        assert set(selected_config_equal(a,b,parameter))==set(projection["disabled_trial_profiles"])
    elif rel==f"vendor/ngcc-opt-aarch64/{identity}/implementation.json" and name.startswith(("cedrus","alpha","pike","resolved")):
        a=json.loads((lane/"candidate/project"/rel).read_text())
        b=json.loads((Path(main["source_snapshot"])/rel).read_text())
        peers=selected_config_equal(a,b,parameter)
        descriptor_bindings={p:published_profile(R,identity,p,b["overrides"][p]) for p in peers}
        live=json.loads((R/rel).read_text())
        selected_config_equal(a,live,parameter)
    else:
        assert Path(rel).suffix in (".c",".h")
    assert rel in main["inputs_sha256"]
    if rel not in accepted["inputs_sha256"]:
        assert name.startswith(("cedrus","alpha","pike","resolved")) and Path(rel).suffix in (".c",".h")
        added_peer_sources[rel]=published_compiled_source(R,identity,parameter,rel,main["inputs_sha256"][rel])
for path in dependencies:
    p=Path(path)
    if p.is_relative_to(R/"vendor/ngcc-opt-aarch64"):
        rel=str(p.relative_to(R))
        assert dependencies[path]==accepted["inputs_sha256"][rel]==main["inputs_sha256"][rel]
for key in ("compile_flags","cxxflags","assembly_flags"):
    assert main[key].replace(str(R),"<ROOT>")==accepted[key].replace(str(lane / "candidate/project"),"<ROOT>")
api = json.loads((lane / "api-main-bound.json").read_text())
assert api["status"]=="PASS"
assert json.loads((lane / "abi-main.exit.json").read_text())["exit"]==0
lib = lane / "main/build/modules" / identity / "lib" / f"lib{parameter}.so"
assert sha(lib)==main["modules"][0]["sha256"]
report = dict(status="PASS",source_inputs_equal_accepted=not differences,compiled_source_inputs_equal_accepted=True,
    unrelated_parameter_source_differences=differences,main_dependency_closure=dependencies,normal_flags_equal=True,
    preserved_other_profile_descriptor_publications=descriptor_bindings,
    added_other_profile_source_publications=added_peer_sources,
    actual_workspace=str(R),library=dict(path=str(lib),sha256=sha(lib)),
    api_checks=api["paired_exact_checks"],integer_checks=api["integer_checks"])
files = {"main-workspace/build.json":main_path.read_bytes(),
    "main-workspace/verified.json":(json.dumps(report,indent=2)+"\n").encode(),
    "main-workspace/api.json":(lane / "api-main-bound.json").read_bytes(),
    "main-workspace/abi.log":(lane / "abi-main.log").read_bytes()}
publication = json.loads((dest / "publication.json").read_text())
publication["comparison_scope"]="参考实现→当前优化实现（同批测量）"
files["publication.json"]=(json.dumps(publication,indent=2)+"\n").encode()
for source in (H.parent / "breadth-r03/parent_hash_api.py",H.parent / "breadth-r03/parent_kem_api.py",H.parent / "breadth-r06/parent_polarlac.py",
               H.parent / "breadth-r06/parent_signature_api.py"):
    files["tools/api-dependencies/"+source.name]=source.read_bytes()
files["tools/abi8.S"]=(Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/abi8.S")).read_bytes()
for source in H.glob("next_*.py"):
    files["tools/"+source.name]=source.read_bytes()
manifest = json.loads((dest / "manifest.json").read_text())
import hashlib
origins = json.loads((dest / "artifact-origins.json").read_text())
for rel,data in files.items():
    origins[rel]={"sha256":hashlib.sha256(data).hexdigest(),"generated_or_refreshed_by":str(Path(__file__).resolve())}
files["artifact-origins.json"]=(json.dumps(origins,indent=2)+"\n").encode()
for rel,data in files.items():
    p = dest / rel
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes(data)
    manifest[rel]=hashlib.sha256(data).hexdigest()
save(dest / "manifest.json",manifest)
for rel,d in manifest.items(): assert sha(dest / rel)==d
save(lane / "main-verification.json",report)
print(json.dumps(dict(name=name,status="PASS",api=api["paired_exact_checks"],integer=api["integer_checks"])))
lease.close()
