"""Fresh, resumable full release gates for the immutable matrix4 KEM trial."""
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path
import next_focus_compass_matrix4_kem as wrapper
from next_pair import R,C,H,budget,run,save,sha
from next_hash_direct_acceptance_resume import dependencies

t=wrapper.trial
G=C/"focus-compass-matrix4-gates-r126"
BASE=Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202")
CLEAN=BASE.parent/"bundled-delivery-clean-20261202"

def invoke(directory,tag,argv,cwd=None):
    if (directory/(tag+".exit.json")).exists():
        rec=json.loads((directory/(tag+".command.json")).read_text())
        assert rec["argv"]==list(map(str,argv)) and rec["cwd"]==str(cwd or directory)
        assert json.loads((directory/(tag+".exit.json")).read_text())["exit"]==0
        return
    run(directory,tag,argv,cwd)

def build(root,p,side):
    base=G/side/p
    report=base/"build/kem-11.build.json"
    if report.exists():
        rec=json.loads(report.read_text())
        assert rec["build_exit"]==0
        assert sha(base/"build/modules"/rec["modules"][0]["path"])==rec["modules"][0]["sha256"]
        return
    spec=importlib.util.spec_from_file_location("compass_gates_"+side,root/"tools/arm_optimization.py")
    arm=importlib.util.module_from_spec(spec); spec.loader.exec_module(arm)
    arm.subprocess.check_output=lambda argv,**kw:budget.run(argv,check=True,stdout=subprocess.PIPE,**kw).stdout
    arm.build("kem-11",[p],base/"work",base/"build",jobs=1)

def module(p,side):
    if side in ("parent","main"):return G/side/p/"build/modules/kem-11/lib"/("lib"+p+".so")
    return t.module(p,side)

def kat(p,side):
    work=G/p
    out=work/("kat-"+side)
    receipt=work/("kat-"+side+".json")
    if receipt.exists():
        rec=json.loads(receipt.read_text())
        assert rec["status"]=="pass" and rec["module_sha256"]==sha(module(p,side))
        assert {f.name:sha(f) for f in (out/"kat-generated").glob("*") if f.is_file()}==rec["generated_sha256"]
        return rec["generated_sha256"]
    out.mkdir()
    sys.path.insert(0,str(R/"tools"))
    from benchmark_arm_optimization import kat_command
    rec=kat_command(out/"recipe","kem-11",p,module(p,side),G/"ngcc_kat",out)
    assert rec["status"]=="pass",rec
    # Standard recipe verifies the complete submitted KAT manifest.
    rec["module_sha256"]=sha(module(p,side))
    save(receipt,rec)
    print("COMPASS FULL KAT PASS",p,side,flush=True)
    return rec["generated_sha256"]

def closure(p,side):
    if side=="reference":
        rec=json.loads((BASE/"ngcc-build/build.json").read_text())
        entry=next(x for x in rec["candidates"] if x["id"]=="kem-11")
        assert entry["build_exit"]==0
        manifest=json.loads((BASE/"modules/modules.json").read_text())
        matches=[x for x in manifest["modules"] if x["id"]=="kem-11" and x["path"]=="kem-11/lib/lib"+p+".so"]
        assert len(matches)==1 and matches[0]["sha256"]==sha(module(p,side))
        assert sha(CLEAN/"vendor/ngcc/kem-11/lib"/("lib"+p+".so"))==matches[0]["sha256"]
        lines=[s for s in Path(entry["log"]).read_text().splitlines() if "-Isrc/"+p+" " in s]
        return dependencies(G/p,"dependencies-reference",lines,CLEAN/"vendor/ngcc/kem-11")
    base=(G if side in ("parent","main") else t.LANE)/side/p
    rec=json.loads((base/"build/kem-11.build.json").read_text())
    assert rec["build_exit"]==0 and rec["modules"][0]["sha256"]==sha(module(p,side))
    for rel,value in rec["inputs_sha256"].items():
        assert sha(Path(rec["source_snapshot"])/rel)==value
    return dependencies(G/p,"dependencies-"+side,
        (base/"build/kem-11.build.log").read_text().splitlines(),base/"work/kem-11")

def verify(p,side):
    work=G/p
    invoke(work,"independent-"+side,[t.LANE/"verifier",p.split("-")[-1],
           module(p,"reference"),module(p,"current"),module(p,side),work/("transcript-"+side+".bin")])
    assert sha(work/("transcript-"+side+".bin"))==sha(t.LANE/p/"full-transcript.bin")
    invoke(work,"stream-"+side,[G/"stream-matrix4",module(p,side)])

def prepare():
    t.check_frozen()
    G.mkdir(exist_ok=True)
    if not (G/"parent/project").exists():
        shutil.copytree(t.LANE/"candidate/project",G/"parent/project",symlinks=True)
    tests=R/"vendor/ngcc-opt-aarch64/kem-11/tests"
    pin=G/"test-freeze.json"
    files={str(tests/n):sha(tests/n) for n in ("stream_matrix4_check.c","model.h")}
    if pin.exists():assert json.loads(pin.read_text())==files
    else:save(pin,files)
    invoke(G,"compile-stream",["clang","-O2","-std=gnu11","-UNDEBUG",
           "-I"+str(t.LANE/"candidate/project/vendor/ngcc-opt-aarch64/kem-11"),
           "-I"+str(tests),tests/"stream_matrix4_check.c","-o",G/"stream-matrix4"])
    api=R/"vendor/ngcc/api"
    invoke(G,"compile-kat",["clang","-O2","-std=gnu11","-I"+str(api),
           api/"ngcc_kat.c",api/"drng.c","-o",G/"ngcc_kat"])

def gates():
    prepare()
    for p in t.PARAMETERS:
        work=G/p;work.mkdir(exist_ok=True)
        build(G/"parent/project",p,"parent")
        verify(p,"candidate");verify(p,"parent")
        values=[kat(p,s) for s in ("reference","current","candidate","parent")]
        assert all(v==values[0] for v in values)
        closures={s:closure(p,s) for s in ("reference","current","candidate","parent")}
        a=json.loads((t.LANE/"candidate"/p/"build/kem-11.build.json").read_text())
        b=json.loads((G/"parent"/p/"build/kem-11.build.json").read_text())
        assert a["inputs_sha256"]==b["inputs_sha256"]
        for key in ("compile_flags","cxxflags","assembly_flags"):
            assert a[key].replace(str(t.LANE/"candidate/project"),"<PROJECT>")==b[key].replace(str(G/"parent/project"),"<PROJECT>")
        save(work/"gates.json",dict(status="PASS",parameter=p,full_kat_sha256=values[0],
             closures=closures,modules={s:sha(module(p,s)) for s in ("reference","current","candidate","parent")},
             stream_test_sha256=sha(R/"vendor/ngcc-opt-aarch64/kem-11/tests/stream_matrix4_check.c"),
             actual_main_verified=False,publication_pending=True))
        print("COMPASS PRIVATE RELEASE GATES PASS",p,flush=True)
    t.check_frozen()
    save(G/"completed.json",dict(status="PASS",parameters=t.PARAMETERS,publication_pending=True))

if __name__=="__main__":gates()
