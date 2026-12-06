"""Full signatures with only the validated infinity-norm vector check."""
import json
import shutil
import sys
from pathlib import Path
import next_focus_compass_sig_trial as trial
from next_small_hash_trial import HashTrial
from next_pair import R,C,H,sha,save

L=C/"focus-compass-norm-signature-r206"
SCREEN=C/"focus-compass-norm-r204"
T=HashTrial("sign-06",tuple(f"COMPASS-SIG-{n}" for n in (128,256,384,512)),
            L,C/"feilian512-breadth-r23",__file__)
trial.T=T

def setup():
    for n in ("256","512"):
        rec=json.loads((SCREEN/n/"screen.json").read_text())
        assert rec["status"]=="PASS"
        assert all(v>=1 for v in rec["reductions_percent"]["0"].values())
    L.mkdir()
    for side in ("current","candidate"):
        root=L/side/"project";root.mkdir(parents=True)
        for name in ("tools","metadata"):
            shutil.copytree(R/name,root/name,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
        (root/"vendor").mkdir()
        (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
        shutil.copytree(R/"vendor/ngcc-opt-aarch64/sign-06",root/"vendor/ngcc-opt-aarch64/sign-06")
    target=L/"candidate/project/vendor/ngcc-opt-aarch64/sign-06"
    body=(SCREEN/"poly_norms.inc").read_text().split("uint64_t poly_sqnorm(")[0]
    assert "poly_sqnorm" not in body
    (target/"poly_norm_check.inc").write_text(body)
    for name in ("poly_stream_asm.c","poly_rejection_asm.c"):
        text=(target/name).read_text()
        marker='#include "poly_reference.inc"'
        assert text.count(marker)==1
        text=text.replace(marker,
            '#undef poly_chknorm\n#define poly_chknorm pqf_compass_reference_chknorm\n'+marker+
            '\n#undef poly_chknorm\n#define poly_chknorm COMPASS_SIG_NAMESPACE(poly_chknorm)\n#include "poly_norm_check.inc"')
        (target/name).write_text(text)
    for name in ("timing-runner","runner-freeze.json"):
        shutil.copy2(T.runner_lane/name,L/name)
    shutil.copy2(R/"benchmarks/ngcc-opt-aarch64/comparison.csv",L/"previous-comparison.csv")
    helpers=[Path(__file__),Path(trial.__file__),H/"next_pair.py",H/"next_small_hash_trial.py",
             H.parent/"breadth-r06/parent_signature_api.py",H/"next_guarded_region.py",
             H/"next_focus_compass_sig_screen.py"]
    save(L/"frozen-inputs.json",dict(reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
         sources={str(p.relative_to(L)):sha(p) for side in ("current","candidate")
                  for p in (L/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
         helpers={str(p):sha(p) for p in helpers},
         baseline_libraries={p:sha(T.module(p,"reference")) for p in T.parameters},
         primitive_reports={n:sha(SCREEN/n/"screen.json") for n in ("256","512")}))
    print("COMPASS NORM FULL SIGNATURE FROZEN",flush=True)

def cohort():
    frozen=json.loads((L/"frozen-inputs.json").read_text())
    assert all(sha(SCREEN/n/"screen.json")==v for n,v in frozen["primitive_reports"].items())
    trial.cohort()

if __name__=="__main__":
    {"setup":setup,"cohort":cohort}[sys.argv[1]]()
