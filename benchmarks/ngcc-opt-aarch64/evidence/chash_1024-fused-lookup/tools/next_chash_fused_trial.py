"""Full C Hash API and XOF gates for the shared fused lookup implementation."""
from next_pair import H,R,C,budget,save,sha
from next_small_hash_trial import HashTrial
from next_hash_trial_verify import prepare,verify,kat
from next_chash_fused_screen import assembly,glue,constants
from next_chash_model import digest,xof,permute
from next_guarded_region import EndRegion
import ctypes as CT
import json
import shutil
import sys

PARAMETERS=("CHash_512","CHash_1024")
TRIAL=HashTrial("hash-03",PARAMETERS,C/"chash-fused-r98",C/"feilian512-breadth-r23",__file__)


def setup():
    changes={}
    for rel,new in (("asm/permute.S",assembly()),("hash_asm.c",glue())):
        path="vendor/ngcc-opt-aarch64/hash-03/"+rel;changes[path]=((R/path).read_text(),new)
    TRIAL.stage(changes)
    path=TRIAL.lane/"frozen-inputs.json";record=json.loads(path.read_text())
    helpers=[H/"next_chash_model.py",H/"next_chash_fused_screen.py",H/"next_hash_trial_verify.py"]
    record["helpers"].update({str(p):sha(p) for p in helpers});save(path,record)
    for p in helpers:shutil.copy2(p,TRIAL.lane/p.name)


def extra(t,p,side):
    width=int(p.split("_")[-1]);checks=0
    with budget.slot():
        lib=CT.CDLL(str(t.module(p,side)));fn=lib.C_HASH_LDXOF
        fn.argtypes=[CT.c_int,CT.c_void_p,CT.c_uint64,CT.c_uint32,CT.c_void_p];fn.restype=CT.c_size_t
        for bits in (0,1,7,8,447,1471):
            msg=bytes((i*37+bits)%256 for i in range(max(1,(bits+7)//8)))
            for size in (0,1,183,184,185,368,513):
                expected=xof(msg,bits,width,size)
                source=EndRegion(msg);target=EndRegion(b"\xa5"*size)
                try:
                    assert fn(width,source.pointer,bits,size,target.pointer)==size
                    assert target.bytes()==expected and source.bytes()==msg,(p,side,bits,size)
                    checks+=1
                finally:source.close();target.close()
        kernel=lib.pqf_chash_permute;kernel.argtypes=[CT.c_void_p]*2;kernel.restype=None
        rc=CT.create_string_buffer(constants())
        for index in range(10):
            msg=bytes((i*37+index*113)%256 for i in range(192));state=CT.create_string_buffer(msg)
            kernel(state,rc);assert state.raw[:192]==permute(msg);checks+=1
    save(t.lane/p/("xof-kernel-"+side+".json"),dict(status="PASS",checks=checks,xof_checks=42,library_sha256=sha(t.module(p,side))))


def cohort():
    t=TRIAL;t.frozen();prepare(t);decisions={}
    for p in PARAMETERS:
        width=int(p.split("_")[-1]);(t.lane/p).mkdir()
        t.build(p,"current");t.build(p,"candidate");extra(t,p,"candidate")
        full=lambda message,bits:digest(message,bits,width)
        fingerprints=verify(t,p,full,width,736)
        for side in ("reference","current","candidate"):kat(t,p,side)
        promote=t.timing(p,fingerprints);decisions[p]="PROMOTE" if promote else "HOLD"
        if promote:
            t.build(p,"parent");extra(t,p,"parent")
            assert verify(t,p,full,width,736,side="parent")==fingerprints
            kat(t,p,"parent")
        save(t.lane/p/"parameter-completed.json",dict(status="PASS",decision=decisions[p],publication_pending=True))
    t.frozen()
    save(t.lane/"cohort-completed.json",dict(status="PASS",decisions=decisions,publication_pending=True))
    print("CHASH FUSED COHORT FINISHED",json.dumps(decisions),flush=True)


if __name__=="__main__":
    if sys.argv[1]=="setup":setup()
    else:assert sys.argv[1]=="cohort";cohort()
