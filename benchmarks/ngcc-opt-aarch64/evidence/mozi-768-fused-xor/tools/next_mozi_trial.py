"""All ten MOZI parameters frozen against shared assembly change."""
from next_pair import H,R,C,budget,save,sha
from next_small_hash_trial import HashTrial
from next_hash_trial_verify import prepare,kat,checksum
from next_mozi_model import digest,PATH
from next_mozi_fused import assembly
from next_guarded_region import EndRegion
import ctypes as CT
import json
import random
import shutil
import sys

PARAMETERS=tuple(json.loads((R/"vendor/ngcc-opt-aarch64/hash-20/implementation.json").read_text())["parameters"])
TRIAL=HashTrial("hash-20",PARAMETERS,C/"mozi-fused-r100",C/"feilian512-breadth-r23",__file__)

def setup():
    rel="vendor/ngcc-opt-aarch64/hash-20/asm/mozi.S"
    cfg="vendor/ngcc-opt-aarch64/hash-20/implementation.json"
    old=(R/cfg).read_text();data=json.loads(old)
    data["required_features"].append("SHA3")
    TRIAL.stage({rel:((R/rel).read_text(),assembly()),cfg:(old,json.dumps(data,indent=2)+"\n")})
    record=json.loads((TRIAL.lane/"frozen-inputs.json").read_text())
    helpers=[H/"next_mozi_model.py",H/"next_mozi_fused.py",H/"next_hash_trial_verify.py",PATH]
    record["helpers"].update({str(p):sha(p) for p in helpers})
    save(TRIAL.lane/"frozen-inputs.json",record)
    for p in helpers:shutil.copy2(p,TRIAL.lane/p.name)
    shutil.copytree(H/"mozi-fused-screen-02",TRIAL.lane/"screen")

def full(t,p,side="candidate"):
    strength=int(p.split("-")[1]);width=int(p.split("-")[-1])
    xof="XOF" in p;rate={384:160,512:128,768:152,1024:120}[strength]*8
    work=t.lane/p;rng=random.Random(0x4d4f5a49100)
    sizes=sorted(set(range(17))|{rate*n+d for n in (1,2,3,4) for d in (-9,-8,-7,-1,0,1,7,8,9)}|{448,8191,8192,65536})
    fns={};libs={}
    for label in ("reference","current",side):
        lib=CT.CDLL(str(t.module(p,label)));fn=lib.CryptHash
        fn.argtypes=[CT.c_int,CT.c_void_p,CT.c_uint64,CT.c_void_p];fn.restype=CT.c_int
        libs[label]=lib;fns[label]=fn
    records=[];overlaps=abis=0
    with budget.slot():
        abi=CT.CDLL(str(t.lane/"abi.dylib")).pqf_check_abi
        abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
        for bits in sizes:
            msg=rng.randbytes((bits+7)//8)
            widths=sorted(set((0,1,7,8,255,256,257,511,512,513,1024,2048,rate-1,rate,rate+1,rate*2+1,width))) if xof and bits in (0,1,448,rate-1,rate,rate+1) else (width,)
            for outbits in widths:
                expected=digest(msg,bits,strength,outbits,xof)
                for label,fn in fns.items():
                    src,out=EndRegion(msg),EndRegion(b"\xa5"*len(expected))
                    try:
                        assert fn(outbits,src.pointer,bits,out.pointer)==0
                        assert out.bytes()==expected and src.bytes()==msg,(p,label,bits,outbits)
                        if label!="reference":
                            assert abi(CT.cast(fn,CT.c_void_p),CT.c_void_p(outbits),src.pointer,
                                CT.c_void_p(bits),out.pointer,None,None,None,None)==0
                            assert out.bytes()==expected and src.bytes()==msg
                            abis+=1
                    finally:src.close();out.close()
                records.append(dict(bits=bits,outbits=outbits,output=expected.hex()))
                for delta in (-17,-1,0,1,17):
                    start=64;dst=start+delta
                    for label,fn in fns.items():
                        buf=(CT.c_ubyte*(max(start+len(msg),dst+len(expected))+32))()
                        CT.memset(buf,0xa5,len(buf));base=CT.addressof(buf);CT.memmove(base+start,msg,len(msg))
                        want=bytearray(bytes(buf));want[dst:dst+len(expected)]=expected
                        assert fn(outbits,base+start,bits,base+dst)==0
                        assert bytes(buf)==want,(p,label,bits,outbits,delta);overlaps+=1
        statuses=[]
        if not xof:
            for outbits in (0,1,7,width-1,width+1,width+7,width+8,2048):
                outputs=[]
                for fn in fns.values():
                    src,out=EndRegion(b"\x80"),EndRegion(b"\xa5"*512)
                    try:outputs.append((fn(outbits,src.pointer,1,out.pointer),out.bytes()))
                    finally:src.close();out.close()
                assert outputs[0]==outputs[1]==outputs[2]
                statuses.append(dict(outbits=outbits,return_code=outputs[0][0]))
        message=bytes(range(56));altered=bytes([128])+message[1:]
        original=digest(message,448,strength,width,xof)
        changed=digest(altered,448,strength,width,xof)
        assert changed!=original
        fingerprints=[]
        for case in range(30):
            seedbytes=bytes((j+(case>>((j%8)*8)))&255 for j in range(48))
            for label,lib in libs.items():
                seed=(CT.c_ubyte*48).from_buffer_copy(seedbytes)
                lib.ngcc_seed.argtypes=[CT.c_void_p,CT.c_size_t];lib.ngcc_seed.restype=CT.c_int
                assert lib.ngcc_seed(seed,48)==0
                ctx=(CT.c_ubyte*165).in_dll(lib,"drng_algorithm");before=bytes(ctx)
                for data,expected in ((message,original),(message,original),(altered,changed)):
                    src,out=EndRegion(data),EndRegion(b"\xa5"*len(expected))
                    try:
                        assert fns[label](width,src.pointer,448,out.pointer)==0
                        assert out.bytes()==expected and src.bytes()==data
                        assert bytes(ctx)==before and bytes(seed)==seedbytes
                    finally:src.close();out.close()
            fingerprints.append(checksum((altered,original)))
    save(work/("api-"+side+".json"),dict(status="PASS",integer_records=records,
        overlap_checks=overlaps,abi_checks=abis,status_records=statuses,drng_records=30,
        runner_fingerprints=fingerprints,libraries={s:sha(t.module(p,s)) for s in libs},
        model_sha256=sha(H/"next_mozi_model.py")))
    print("MOZI FULL API PASS",p,side,len(records),overlaps,flush=True)
    return fingerprints

def cohort():
    t=TRIAL;t.frozen();prepare(t);decisions={};fingerprints={}
    for p in PARAMETERS:
        (t.lane/p).mkdir();t.build(p,"current");t.build(p,"candidate")
        fingerprints[p]=full(t,p)
        for side in ("reference","current","candidate"):kat(t,p,side)
        decisions[p]="PROMOTE" if t.timing(p,fingerprints[p]) else "HOLD"
        save(t.lane/p/"parameter-completed.json",dict(status="PASS",decision=decisions[p],publication_pending=True))
    shared=all(v=="PROMOTE" for v in decisions.values())
    if shared:
        for p in PARAMETERS:
            t.build(p,"parent");assert full(t,p,"parent")==fingerprints[p];kat(t,p,"parent")
    t.frozen()
    save(t.lane/"cohort-completed.json",dict(status="PASS",decisions=decisions,
        shared_decision="PROMOTE" if shared else "HOLD",publication_pending=True))
    print("MOZI COHORT FINISHED",json.dumps(decisions),"SHARED",shared,flush=True)

if __name__=="__main__":{"setup":setup,"cohort":cohort}[sys.argv[1]]()
