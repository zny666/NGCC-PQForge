"""Selective final configuration for the two wider-kernel passing profiles."""
import json
import shutil
import sys
from pathlib import Path
import next_focus_compass_acc8_trial as base
from next_pair import C,save,sha
from next_small_hash_trial import HashTrial
OLD=base.T
PARAMETERS=tuple(p for p in OLD.parameters if json.loads((OLD.lane/p/"timing-review.json").read_text())["decision"]=="PROMOTE")
assert PARAMETERS==("COMPASS-SIG-384","COMPASS-SIG-512")
T=HashTrial(OLD.identity,PARAMETERS,C/"focus-compass-accumulate8-final-r144",OLD.runner_lane,__file__)
base.resume.trial.T=T
base.resume.trial.original.T=T
def setup():
    OLD.frozen()
    assert json.loads((OLD.lane/"completed.json").read_text())["status"]=="PASS"
    T.lane.mkdir()
    for side in ("current","candidate"):
        shutil.copytree(OLD.lane/side/"project",T.lane/side/"project",symlinks=True)
    overlay=T.lane/"candidate/project/vendor/ngcc-opt-aarch64/sign-06"
    config=json.loads((T.lane/"current/project/vendor/ngcc-opt-aarch64/sign-06/implementation.json").read_text())
    for p in PARAMETERS:
        entry=json.loads(json.dumps(config["default"]))
        entry["replace"]["polyvec.c"]="polyvec_asm.c"
        entry["add"]=["asm/accumulate.S"]
        config.setdefault("overrides",{})[p]=entry
    save(overlay/"implementation.json",config)
    for name in ("timing-runner","runner-freeze.json","previous-comparison.csv"):
        shutil.copy2(OLD.lane/name,T.lane/name)
    rec=json.loads((OLD.lane/"frozen-inputs.json").read_text())
    rec["parameters"]=PARAMETERS
    rec["sources"]={str(p.relative_to(T.lane)):sha(p) for side in ("current","candidate") for p in (T.lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()}
    rec["baseline_libraries"]={p:sha(T.module(p,"reference")) for p in PARAMETERS}
    rec["helpers"][str(Path(__file__))]=sha(__file__)
    save(T.lane/"frozen-inputs.json",rec)
    save(T.lane/"selector-freeze.json",dict(helper_sha256=sha(__file__),parameters=PARAMETERS,
        held_parameters=["COMPASS-SIG-128","COMPASS-SIG-256"],parent_sha256=sha(OLD.lane/"frozen-inputs.json")))
    print("COMPASS EIGHT-LANE FINAL TWO FROZEN",flush=True)
if __name__=="__main__":
    {"setup":setup,"cohort":base.resume.trial.original.cohort}[sys.argv[1]]()
