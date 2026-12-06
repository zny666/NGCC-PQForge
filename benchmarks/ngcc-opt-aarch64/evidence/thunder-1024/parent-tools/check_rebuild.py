"""Validate ordinary rebuild closure and bound native full-output checks."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
H=Path(__file__).resolve().parent
sys.path.insert(0,str(H.parent/"four-worker-budget"))
import budget
os.environ["PQF_THREE_SLOT_BUDGET"]=str(budget.BUDGET)
budget.install()
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p): return json.loads(Path(p).read_text())
name,identity,lane_arg=sys.argv[1:]
lane=Path(lane_arg)
out=H/(name+"-parent-build")
parent=load(H/(name+"-parent-review.json"))
assert parent["decision"]=="PROMOTE"
assert all(parent[k]=="PASS" for k in ("parent_source_gate","parent_evidence_gate","parent_timing_gate"))
report_path=out/f"build/{identity}.build.json"
report,accepted=load(report_path),load(parent["accepted_build_path"])
assert load(out/"build-exit.json")["exit"]==report["build_exit"]==0
assert report["inputs_sha256"]==accepted["inputs_sha256"]==parent["accepted_overlay_sha256"]
for rel,digest in report["inputs_sha256"].items():
    assert sha(Path(report["source_snapshot"])/rel)==sha(lane/"candidate/project"/rel)==digest
for key in ("compile_flags","cxxflags","assembly_flags"):
    assert report[key]==accepted[key]
module=out/"build/modules"/report["modules"][0]["path"]
assert sha(module)==report["modules"][0]["sha256"]
commands=[]
def run(argv,filename,native=False):
    with (out/filename).open("wb") as log:
        r=(budget.native_run if native else budget.run)(argv,cwd=out,stdout=log,stderr=subprocess.STDOUT)
    commands.append({"argv":list(map(str,argv)),"exit":r.returncode,"log":filename,"sha256":sha(out/filename)})
    assert r.returncode==0,filename
if not (out/"integer-api.json").exists():
    script=H/("parent_"+name+".py")
    argv=[sys.executable,"-B",str(script)]
    if name!="bit512": argv += [str(module),str(out/"integer-api.json")]
    run(argv,"integer-api-output.txt",True)
api=load(out/"integer-api.json")
assert api["status"]=="PASS"
assert api.get("all90_checksums_per_side_reconstructed",api.get("formal_checksum_samples_bound")==180 or name=="vedak1024")
if name=="vedak1024":
    assert len(api["actual_formal_records"])==30
    assert all(len(bytes.fromhex(r["digest"]))==128 for r in api["actual_formal_records"])
for side,path in (("parent",module),("candidate",Path(parent["libraries"]["candidate"]["path"]))):
    run(["nm","-g",str(path)],side+"-symbols.txt")
    run(["otool","-L",str(path)],side+"-dependencies.txt")
symbols=lambda s:sorted(tuple(l.split()[-2:]) for l in (out/(s+"-symbols.txt")).read_text().splitlines() if l.strip())
deps=lambda s:sorted(l.strip() for l in (out/(s+"-dependencies.txt")).read_text().splitlines()[1:] if l.strip())
assert symbols("parent")==symbols("candidate") and deps("parent")==deps("candidate")
verified={"status":"PASS","source_inputs_equal_accepted":True,"normal_flags_equal":True,
    "exports_equal":True,"undefined_symbols_equal":True,"native_dependencies_equal":True,
    "build_receipt":{"path":str(report_path),"sha256":sha(report_path)},
    "module":{"path":str(module),"sha256":sha(module)},
    "native_full_output_receipt":{"path":str(out/"integer-api.json"),"sha256":sha(out/"integer-api.json")},
    "commands":commands}
(out/"verified.json").write_text(json.dumps(verified,indent=2)+"\n")
parent.update(parent_correctness_gate="PASS",parent_verification=verified)
(H/(name+"-parent-review.json")).write_text(json.dumps(parent,indent=2)+"\n")
print(json.dumps({"name":name,"status":"PASS","module_sha256":sha(module)}))
