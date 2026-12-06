"""Frozen 960-only Duet refinement, all public parameters checked."""
from next_pair import H,R,C,budget,save,sha,run
from next_small_hash_trial import HashTrial
from next_hash_trial_verify import prepare,verify,kat
from next_duet_alternating import function
from next_duet_model import digest,oracle
from next_guarded_region import EndRegion
import ctypes as CT
import json
import random
import shutil
import sys

PARAMETERS=("Duet-512","Duet-768","Duet-1024")
TRIAL=HashTrial("hash-08",PARAMETERS,C/"duet-alternating-r99",C/"feilian512-breadth-r23",__file__)

def assembly():
    text=(R/"vendor/ngcc-opt-aarch64/hash-08/asm/duet.S").read_text()
    first=text.index(".p2align 4\n.globl FN(pqf_duet960)")
    second=text.index(".p2align 4\n.globl FN(pqf_duet1920)")
    return text[:first]+function(text[first:second],960)+text[second:]

def setup():
    rel="vendor/ngcc-opt-aarch64/hash-08/asm/duet.S"
    TRIAL.stage({rel:((R/rel).read_text(),assembly())})
    record=json.loads((TRIAL.lane/"frozen-inputs.json").read_text())
    helpers=(H/"next_duet_model.py",H/"next_duet_alternating.py",H/"next_hash_trial_verify.py",
             R/"vendor/ngcc-opt-aarch64/hash-08/tests/oracle.py")
    record["helpers"].update({str(p):sha(p) for p in helpers})
    save(TRIAL.lane/"frozen-inputs.json",record)
    for p in helpers:shutil.copy2(p,TRIAL.lane/p.name)

def extra(t,p,side):
    width=int(p.split("-")[-1]);rng=random.Random(0xD0E7099);checks=0
    with budget.slot():
        lib=CT.CDLL(str(t.module(p,side)))
        fn=lib.CryptHash;fn.argtypes=[CT.c_int,CT.c_void_p,CT.c_uint64,CT.c_void_p];fn.restype=CT.c_int
        for bits in (0,1,7,8,383,384,385,448):
            message=rng.randbytes((bits+7)//8)
            for outbits in (1,7,8,511,512,513,575,576,577,767,768,769,1023,1024,1025,2048,8192):
                expected=digest(message,bits,width,outbits)
                src,dst=EndRegion(message),EndRegion(b"\xa5"*len(expected))
                try:
                    assert fn(outbits,src.pointer,bits,dst.pointer)==0
                    assert dst.bytes()==expected and src.bytes()==message,(p,side,bits,outbits)
                    checks+=1
                finally:src.close();dst.close()
        abi=CT.CDLL(str(t.lane/"kernel-abi.dylib")).pqf_duet_check_abi
        abi.argtypes=[CT.c_void_p]*3+[CT.c_uint];abi.restype=CT.c_int
        kernel_checks=0
        for size in (120,240):
            kernel=getattr(lib,f"pqf_duet{size*8}")
            for rounds in (0,1,2,3,7,12,18,19,37):
                for delta in (-8,-1,0,1,7,size-1,size,size+1,512):
                    image=rng.randbytes(2048);start=512;cp=start+delta
                    expected=oracle.memory_oracle(image,start,cp,size,rounds)
                    actual=(CT.c_ubyte*len(image)).from_buffer_copy(image);addr=CT.addressof(actual)
                    assert abi(CT.cast(kernel,CT.c_void_p),addr+start,addr+cp if rounds else 0,rounds)==0
                    assert bytes(actual)==expected,(p,side,size,rounds,delta)
                    kernel_checks+=1
    save(t.lane/p/("extra-"+side+".json"),dict(status="PASS",api_checks=checks,kernel_checks=kernel_checks,library_sha256=sha(t.module(p,side))))
    print("DUET EXTRA PASS",p,side,checks,kernel_checks,flush=True)

def full(t,p,side="candidate"):
    width=int(p.split("-")[-1]);rate={512:384,768:1088,1024:768}[width]
    return verify(t,p,lambda msg,bits:digest(msg,bits,width),width,rate,side=side)

def cohort():
    t=TRIAL;t.frozen();prepare(t)
    run(t.lane,"kernel-abi-compile",["clang","-O2","-dynamiclib",R/"vendor/ngcc-opt-aarch64/hash-08/tests/abi.S","-o",t.lane/"kernel-abi.dylib"])
    decisions={}
    for p in PARAMETERS:
        (t.lane/p).mkdir();t.build(p,"current");t.build(p,"candidate")
        fingerprints=full(t,p);extra(t,p,"candidate")
        for side in ("reference","current","candidate"):kat(t,p,side)
        promote=t.timing(p,fingerprints) if p=="Duet-512" else False
        decisions[p]="PROMOTE" if promote else "UNCHANGED" if p!="Duet-512" else "HOLD"
        if p!="Duet-512" or promote:
            t.build(p,"parent");assert full(t,p,"parent")==fingerprints
            extra(t,p,"parent");kat(t,p,"parent")
        save(t.lane/p/"parameter-completed.json",dict(status="PASS",decision=decisions[p],publication_pending=True))
    t.frozen();save(t.lane/"cohort-completed.json",dict(status="PASS",decisions=decisions,publication_pending=True))
    print("DUET COHORT FINISHED",json.dumps(decisions),flush=True)

if __name__=="__main__":
    {"setup":setup,"cohort":cohort}[sys.argv[1]]()
