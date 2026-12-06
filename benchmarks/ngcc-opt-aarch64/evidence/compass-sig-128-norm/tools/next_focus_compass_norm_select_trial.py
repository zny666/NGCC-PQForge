"""Narrow infinity-norm specialization to SIG128 and retain all other sources."""
import json
import shutil
import sys
from pathlib import Path
import next_focus_compass_sig_trial as trial
from next_small_hash_trial import HashTrial
from next_pair import R,C,H,sha,save

L=C/"focus-compass-norm-select-r211"
PRIOR=C/"focus-compass-norm-signature-r206"
SCREEN=C/"focus-compass-norm-r204"
T=HashTrial("sign-06",("COMPASS-SIG-128",),L,C/"feilian512-breadth-r23",__file__)
trial.T=T

def setup():
    assert json.loads((PRIOR/"completed.json").read_text())["status"]=="PASS"
    assert json.loads((PRIOR/T.parameters[0]/"timing-review.json").read_text())["decision"]=="PROMOTE"
    L.mkdir()
    for side in ("current","candidate"):
        root=L/side/"project";root.mkdir(parents=True)
        for name in ("tools","metadata"):
            shutil.copytree(R/name,root/name,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
        (root/"vendor").mkdir()
        (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
        shutil.copytree(R/"vendor/ngcc-opt-aarch64/sign-06",root/"vendor/ngcc-opt-aarch64/sign-06")
    target=L/"candidate/project/vendor/ngcc-opt-aarch64/sign-06"
    old=PRIOR/"candidate/project/vendor/ngcc-opt-aarch64/sign-06"
    shutil.copy2(old/"poly_stream_asm.c",target/"poly_norm_asm.c")
    shutil.copy2(old/"poly_norm_check.inc",target/"poly_norm_check.inc")
    config=json.loads((target/"implementation.json").read_text())
    specialization=json.loads(json.dumps(config["default"]))
    specialization["replace"]["poly.c"]="poly_norm_asm.c"
    assert "COMPASS-SIG-128" not in config["overrides"]
    config["overrides"]["COMPASS-SIG-128"]=specialization
    save(target/"implementation.json",config)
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
         predecessor_trial=sha(PRIOR/T.parameters[0]/"timing-review.json")))
    print("SIG128 SELECTIVE NORM FROZEN",flush=True)

if __name__=="__main__":
    {"setup":setup,"cohort":trial.cohort}[sys.argv[1]]()
