"""Incremental compact-loop full API trial against actual frozen r96."""
from next_pair import H,R,C,save,sha
from next_small_hash_trial import HashTrial
from next_hash_trial_verify import prepare,verify,kat
from next_wchain_v2_loop_screen import assembly as raw_assembly
from next_wchain_v2_trial import kernel_check,PARAMETER
from next_wchain_v2_model import digest
import json
import shutil
import sys
from pathlib import Path

TRIAL=HashTrial("hash-34",(PARAMETER,),C/"wchain-v2-loop-r97",C/"feilian512-breadth-r23",__file__)


def assembly():
    text=raw_assembly().replace("pqf_wchain_v2_neon","pqf_wchain_v2_loaded")
    for half in range(2):
        for i in range(9):
            old=f"ldr d25, [x2, #{half*144+i*8}]\nldr x4, [x2, #{half*144+i*8+72}]\nins v25.d[1], x4\nrev64 v25.16b, v25.16b"
            new=f"ldr d25, [{'x2' if half==0 else 'x3'}, #{i*8}]\nldr x4, [{'x2' if half==0 else 'x3'}, #{i*8+72}]\nins v25.d[1], x4"
            assert text.count(old)==1
            text=text.replace(old,new)
    return text


def setup():
    rel="vendor/ngcc-opt-aarch64/hash-34/asm/compression-v2.S"
    TRIAL.stage({rel:((R/rel).read_text(),assembly())})
    path=TRIAL.lane/"frozen-inputs.json";record=json.loads(path.read_text())
    helpers=[H/"next_wchain_v2_loop_screen.py",H/"next_wchain_v2_neon_screen.py",
             H/"next_wchain_v2_model.py",H/"next_wchain_v2_trial.py",
             H/"next_hash_trial_verify.py",H.parent/"breadth-r05/parent_wchain_oracle.py"]
    record["helpers"].update({str(p):sha(p) for p in helpers})
    save(path,record)
    for p in helpers:shutil.copy2(p,TRIAL.lane/p.name)


def cohort():
    t=TRIAL;p=PARAMETER;t.frozen();prepare(t);(t.lane/p).mkdir()
    t.build(p,"current");t.build(p,"candidate");kernel_check(t,"candidate")
    fingerprints=verify(t,p,digest,1024,2304)
    for side in ("reference","current","candidate"):kat(t,p,side)
    promote=t.timing(p,fingerprints)
    if promote:
        t.build(p,"parent");kernel_check(t,"parent")
        assert verify(t,p,digest,1024,2304,side="parent")==fingerprints
        kat(t,p,"parent")
    t.frozen()
    save(t.lane/"cohort-completed.json",dict(status="PASS",decisions={p:"PROMOTE" if promote else "HOLD"},publication_pending=True))
    print("WCHAIN V2 LOOP COHORT FINISHED",promote,flush=True)


if __name__=="__main__":
    if sys.argv[1]=="setup":setup()
    else:assert sys.argv[1]=="cohort";cohort()
