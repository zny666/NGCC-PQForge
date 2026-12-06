"""Attach actual main-workspace build verification to published evidence."""
import json
from pathlib import Path
import sys
from next_pair import H, R, paths, libraries, sha, save

name = sys.argv[1]
identity,parameter,lane = paths(name)
folder = parameter.lower() if name.startswith("thunderxof") else "yuanyang-2048" if name=="yuanyang2048" else "tsuov-512"
dest = R / "benchmarks/ngcc-opt-aarch64/evidence" / folder
accepted = json.loads((lane / "candidate/build" / f"{identity}.build.json").read_text())
main_path = lane / "main/build" / f"{identity}.build.json"
main = json.loads(main_path.read_text())
assert main["build_exit"]==0 and main["inputs_sha256"]==accepted["inputs_sha256"]
for key in ("compile_flags","cxxflags","assembly_flags"):
    assert main[key].replace(str(R),"<ROOT>")==accepted[key].replace(str(lane / "candidate/project"),"<ROOT>")
api = json.loads((lane / "api-main-bound.json").read_text())
assert api["status"]=="PASS"
assert json.loads((lane / "abi-main.exit.json").read_text())["exit"]==0
lib = lane / "main/build/modules" / identity / "lib" / f"lib{parameter}.so"
assert sha(lib)==main["modules"][0]["sha256"]
report = dict(status="PASS",source_inputs_equal_accepted=True,normal_flags_equal=True,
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
