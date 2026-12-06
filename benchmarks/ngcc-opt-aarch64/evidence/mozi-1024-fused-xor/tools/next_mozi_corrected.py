"""MOZI trial with the platform's verified FEAT_SHA3 metadata key."""
from next_pair import H,R,C,save,sha
from next_small_hash_trial import HashTrial
import next_mozi_trial as original
import json
import shutil
import sys

original.TRIAL=HashTrial("hash-20",original.PARAMETERS,C/"mozi-fused-r100-feature",
    C/"feilian512-breadth-r23",__file__)
TRIAL=original.TRIAL

def setup():
    rel="vendor/ngcc-opt-aarch64/hash-20/asm/mozi.S"
    cfg="vendor/ngcc-opt-aarch64/hash-20/implementation.json"
    old=(R/cfg).read_text();data=json.loads(old)
    data["required_features"].append("FEAT_SHA3")
    TRIAL.stage({rel:((R/rel).read_text(),original.assembly()),
        cfg:(old,json.dumps(data,indent=2)+"\n")})
    record=json.loads((TRIAL.lane/"frozen-inputs.json").read_text())
    helpers=[H/"next_mozi_model.py",H/"next_mozi_fused.py",
        H/"next_mozi_trial.py",H/"next_hash_trial_verify.py",original.PATH]
    record["helpers"].update({str(p):sha(p) for p in helpers})
    save(TRIAL.lane/"frozen-inputs.json",record)
    for p in helpers:shutil.copy2(p,TRIAL.lane/p.name)
    shutil.copytree(H/"mozi-fused-screen-02",TRIAL.lane/"screen")
    save(TRIAL.lane/"feature-correction.json",dict(
        reason="Darwin host inventory uses FEAT_SHA3, not SHA3.",
        previous_attempt=str(C/"mozi-fused-r100"),
        candidate_assembly_unchanged=True,previous_frozen_inputs_preserved=True))

if __name__=="__main__":
    {"setup":setup,"cohort":original.cohort}[sys.argv[1]]()
