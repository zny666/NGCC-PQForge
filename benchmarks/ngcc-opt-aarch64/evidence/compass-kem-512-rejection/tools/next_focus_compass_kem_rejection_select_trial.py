"""Fresh selective 384/512 KEM sampler trial retaining the lower parameters."""
import inspect
import json
import sys
import next_focus_compass_matrix4_kem as base
import next_focus_compass_kem_rejection_screen as screen
import next_focus_compass_kem_rejection_trial as full
from next_pair import R, C, sha, save

t=base.trial
t.LANE=C/"focus-compass-kem-rejection-select-r192"
t.PARAMETERS=("COMPASS-KEM-384","COMPASS-KEM-512")
t.HEADER=(R/"vendor/ngcc-opt-aarch64/kem-11/matrix_stream.h").read_text()

def setup():
    completed=json.loads((C/"focus-compass-kem-rejection-kem-r191/completed.json").read_text())
    assert all(completed["decisions"][p]=="PROMOTE" for p in t.PARAMETERS)
    source=inspect.getsource(t.setup)
    marker='    shutil.copy2(RUNNER/"timing-runner", LANE/"timing-runner")'
    assert source.count(marker)==1
    source=source.replace(marker,'''    overlay = LANE/"candidate/project/vendor/ngcc-opt-aarch64/kem-11"
    candidate = screen.L/"indcpa_rejection_reference.inc"
    assert sha(candidate) == json.loads((screen.L/"7681/screen.json").read_text())["source_sha256"]
    (overlay/"indcpa_rejection_reference.inc").write_text(
        "#define gen_a(A,B) gen_matrix(A,B,0)\\n#define gen_at(A,B) gen_matrix(A,B,1)\\n"+candidate.read_text())
    original = (overlay/"indcpa_asm.c").read_text()
    include = '#include "../../ngcc/kem-11/Implementations and Test_Vectors/Implementations/Reference_Implementation/COMPASS-KEM-128/indcpa.c"'
    assert original.count(include) == 1
    (overlay/"indcpa_rejection_asm.c").write_text(original.replace(include, '#include "indcpa_rejection_reference.inc"'))
    config = json.loads((overlay/"implementation.json").read_text())
    for p in PARAMETERS:
        config["overrides"][p] = json.loads(json.dumps(config["default"]))
        config["overrides"][p]["replace"]["indcpa.c"] = "indcpa_rejection_asm.c"
    save(overlay/"implementation.json", config)
'''+marker)
    scope=dict(vars(t),screen=screen)
    exec(compile(source,__file__,"exec"),scope)
    scope["setup"]()
    save(t.LANE/"adapter-freeze.json",dict(sha256=sha(__file__),screen_sha256=sha(screen.__file__),base_sha256=sha(base.__file__)))

def cohort():
    scope=dict(vars(full),__file__=__file__)
    exec(compile(inspect.getsource(full.cohort),__file__,"exec"),scope)
    scope["cohort"]()

if __name__=="__main__":
    {"setup":setup,"cohort":cohort}[sys.argv[1]]()
