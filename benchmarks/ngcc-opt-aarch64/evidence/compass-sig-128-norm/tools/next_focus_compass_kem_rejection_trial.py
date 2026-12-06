"""Fresh full KEM trial binding the exact 12/13-bit sampler implementation."""
import inspect
import json
import sys
import next_focus_compass_matrix4_kem as base
import next_focus_compass_kem_rejection_screen as screen
from next_pair import C, R, H, save, sha

t=base.trial
t.LANE=C/"focus-compass-kem-rejection-kem-r190"
t.HEADER=(R/"vendor/ngcc-opt-aarch64/kem-11/matrix_stream.h").read_text()

def setup():
    assert json.loads((screen.L/"completed.json").read_text())["status"]=="PASS"
    source=inspect.getsource(t.setup)
    marker='    shutil.copy2(RUNNER/"timing-runner", LANE/"timing-runner")'
    assert source.count(marker)==1
    source=source.replace(marker,'''    overlay = LANE/"candidate/project/vendor/ngcc-opt-aarch64/kem-11"
    candidate = screen.L/"indcpa_rejection_reference.inc"
    assert sha(candidate) == json.loads((screen.L/"7681/screen.json").read_text())["source_sha256"]
    shutil.copy2(candidate, overlay/"indcpa_rejection_reference.inc")
    old = (overlay/"indcpa_asm.c").read_text()
    include = '#include "../../ngcc/kem-11/Implementations and Test_Vectors/Implementations/Reference_Implementation/COMPASS-KEM-128/indcpa.c"'
    assert old.count(include) == 1
    (overlay/"indcpa_asm.c").write_text(old.replace(include, '#include "indcpa_rejection_reference.inc"'))
'''+marker)
    scope=dict(vars(t),screen=screen)
    exec(compile(source,__file__,"exec"),scope)
    scope["setup"]()
    save(t.LANE/"adapter-freeze.json",dict(sha256=sha(__file__),screen_sha256=sha(screen.__file__),
         base_sha256=sha(base.__file__)))

def cohort():
    freeze=json.loads((t.LANE/"adapter-freeze.json").read_text())
    assert freeze==dict(sha256=sha(__file__),screen_sha256=sha(screen.__file__),base_sha256=sha(base.__file__))
    t.cohort()
    api=R/"vendor/ngcc/api"
    t.run(t.LANE,"compile-kat",["clang","-O2","-std=gnu11","-I"+str(api),api/"ngcc_kat.c",api/"drng.c","-o",t.LANE/"ngcc_kat"])
    sys.path.insert(0,str(R/"tools"))
    from benchmark_arm_optimization import kat_command
    for p in t.PARAMETERS:
        hashes=[]
        for side in ("reference","current","candidate"):
            work=t.LANE/p/("kat-"+side);work.mkdir()
            rec=kat_command(work/"recipe","kem-11",p,t.module(p,side),t.LANE/"ngcc_kat",work)
            assert rec["status"]=="pass",rec
            save(t.LANE/p/("kat-"+side+".json"),rec)
            hashes.append(rec["generated_sha256"])
        assert hashes[0]==hashes[1]==hashes[2]
        print("COMPASS KEM REJECTION FULL AUTHOR KAT PASS",p,flush=True)
    t.check_frozen()
    save(t.LANE/"completed.json",dict(status="PASS",
         decisions=json.loads((t.LANE/"cohort-completed.json").read_text())["decisions"]))

if __name__=="__main__":
    {"setup":setup,"cohort":cohort}[sys.argv[1]]()
