"""Full four-profile trial of interleaved eight-lane Montgomery accumulation."""
import json
import shutil
import sys
from pathlib import Path
import next_focus_compass_acc_resume as resume
from next_pair import C,H,save,sha
from next_small_hash_trial import HashTrial
OLD=resume.T
T=HashTrial(OLD.identity,OLD.parameters,C/"focus-compass-accumulate8-r142",OLD.runner_lane,__file__)
resume.trial.T=T
resume.trial.original.T=T
def setup():
    OLD.frozen()
    assert json.loads((C/"focus-compass-accumulate8-screen-r141/screen.json").read_text())["status"]=="PASS"
    T.lane.mkdir()
    for side in ("current","candidate"):
        shutil.copytree(OLD.lane/side/"project",T.lane/side/"project",symlinks=True)
    shutil.copy2(H/"compass_accumulate8.S",T.lane/"candidate/project/vendor/ngcc-opt-aarch64/sign-06/asm/accumulate.S")
    for name in ("timing-runner","runner-freeze.json","previous-comparison.csv"):
        shutil.copy2(OLD.lane/name,T.lane/name)
    rec=json.loads((OLD.lane/"frozen-inputs.json").read_text())
    rec["sources"]={str(p.relative_to(T.lane)):sha(p) for side in ("current","candidate") for p in (T.lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()}
    rec["helpers"].update({str(p):sha(p) for p in (Path(__file__),H/"compass_accumulate8.S",H/"next_focus_compass_acc8_screen.py")})
    save(T.lane/"frozen-inputs.json",rec)
    print("COMPASS EIGHT-LANE FULL TRIAL FROZEN",flush=True)
if __name__=="__main__":
    {"setup":setup,"cohort":resume.trial.original.cohort}[sys.argv[1]]()
