"""Isolated full-API QILIN index specialization, preserving the adopted assembly."""
from next_pair import H, R, C, save, sha
from next_small_hash_trial import HashTrial
from next_qilin_padding_fixed import source
from next_qilin_trial import full, PARAMETERS
from next_hash_trial_verify import prepare, kat
import json
import shutil
import sys

TRIAL = HashTrial("hash-23", PARAMETERS, C/"qilin-padding-r112",
                  C/"feilian512-breadth-r23", __file__)


def setup():
    rel = "vendor/ngcc-opt-aarch64/hash-23/hash_asm.c"
    TRIAL.stage({rel: ((R/rel).read_text(), source())})
    helpers = [H/"next_qilin_padding_fixed.py", H/"next_qilin_padding.py", H/"next_qilin_trial.py",
               H/"next_qilin_model.py", H/"next_hash_trial_verify.py"]
    record = json.loads((TRIAL.lane/"frozen-inputs.json").read_text())
    record["helpers"].update({str(p):sha(p) for p in helpers})
    save(TRIAL.lane/"frozen-inputs.json", record)
    for p in helpers:
        shutil.copy2(p, TRIAL.lane/p.name)
    asm = "vendor/ngcc-opt-aarch64/hash-23/asm/permutation.S"
    assert sha(TRIAL.lane/"current/project"/asm) == sha(TRIAL.lane/"candidate/project"/asm)


def cohort():
    t = TRIAL
    t.frozen()
    prepare(t)
    decisions, fingerprints = {}, {}
    for p in PARAMETERS:
        (t.lane/p).mkdir()
        t.build(p, "current")
        t.build(p, "candidate")
        fingerprints[p] = full(t, p)
        for side in ("reference", "current", "candidate"):
            kat(t, p, side)
        decisions[p] = "PROMOTE" if t.timing(p, fingerprints[p]) else "HOLD"
        save(t.lane/p/"parameter-completed.json", dict(status="PASS", decision=decisions[p],
                                                     publication_pending=True))
    shared = all(v == "PROMOTE" for v in decisions.values())
    if shared:
        for p in PARAMETERS:
            t.build(p, "parent")
            assert full(t, p, "parent") == fingerprints[p]
            kat(t, p, "parent")
    t.frozen()
    save(t.lane/"cohort-completed.json", dict(status="PASS", decisions=decisions,
        shared_decision="PROMOTE" if shared else "HOLD", publication_pending=True))
    print("QILIN PARTIAL BLOCK COHORT FINISHED", json.dumps(decisions), flush=True)


if __name__ == "__main__":
    {"setup": setup, "cohort": cohort}[sys.argv[1]]()
