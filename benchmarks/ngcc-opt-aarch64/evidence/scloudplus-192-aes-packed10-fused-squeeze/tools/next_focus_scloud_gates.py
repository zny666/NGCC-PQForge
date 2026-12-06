"""Independent Scloud release validation, clean second build and closures."""
import ctypes as CT
import hashlib
import importlib.util
import json
import random
import shutil
import subprocess
import sys
from pathlib import Path
import next_focus_scloud_final as final
from next_pair import H,R,C,budget,run,save,sha
from next_hash_direct_acceptance_resume import dependencies
from next_guarded_region import EndRegion
sys.path.insert(0,str(H.parent/"breadth-r06"))
from parent_signature_api import Buffer,checksum
from parent_kem_api import API,U64
G=C/"focus-scloud-gates-r138"
BASE=Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202")
CLEAN=BASE.parent/"bundled-delivery-clean-20261202"

def invoke(folder,tag,argv,cwd=None):
    if (folder/(tag+".exit.json")).exists():
        assert json.loads((folder/(tag+".command.json")).read_text())["argv"]==list(map(str,argv))
        assert json.loads((folder/(tag+".exit.json")).read_text())["exit"]==0
    else:run(folder,tag,argv,cwd)

def build(p,side,root):
    base=G/side/p;report=base/"build/kem-35.build.json"
    if report.exists():
        rec=json.loads(report.read_text());assert rec["build_exit"]==0
        assert rec["modules"][0]["sha256"]==sha(module(p,side));return
    sys.path.insert(0,str(root/"tools"))
    spec=importlib.util.spec_from_file_location("scloud_gate_"+side,root/"tools/arm_optimization.py")
    arm=importlib.util.module_from_spec(spec);spec.loader.exec_module(arm)
    arm.subprocess.check_output=lambda argv,**kw:budget.run(argv,check=True,stdout=subprocess.PIPE,**kw).stdout
    arm.build("kem-35",[p],base/"work",base/"build",jobs=1)
    print("SCLOUD CLEAN BUILD PASS",p,side,flush=True)
def module(p,side):
    if side in ("parent","main"):return G/side/p/"build/modules/kem-35/lib"/("lib"+p+".so")
    return final.base.module(p,side)

def replay(p,side):
    work=G/p;receipt=work/("replay-"+side+".json")
    if receipt.exists():
        rec=json.loads(receipt.read_text());assert rec["module_sha256"]==sha(module(p,side));return rec
    apis={s:API(module(p,s)) for s in ("reference",side)}
    assert len({json.dumps(a.sizes,sort_keys=True) for a in apis.values()})==1
    sizes=apis["reference"].sizes;records=[];fp=[]
    def state(api):
        ctx=(CT.c_ubyte*165).in_dll(api.lib,"drng_algorithm")
        clone=(CT.c_ubyte*165).from_buffer_copy(ctx)
        out=Buffer(64)
        fn=api.lib.get_random_number;fn.argtypes=[CT.c_void_p,CT.c_void_p,U64];fn.restype=CT.c_int
        assert fn(clone,out.pointer,512)==0
        return bytes(ctx),out.bytes(),bytes(clone)
    with budget.slot():
        for case in range(30):
            seed=bytes((j+(case>>((j%8)*8)))&255 for j in range(48))
            observed=[]
            for api in apis.values():
                api.seed(seed)
                pk,sk,ct,ss,received=[Buffer(sizes[k],offset=case%16) for k in ("pk","sk","ct","ss","ss")]
                pl,sl,cl,ssl,rl=[U64(999) for _ in range(5)]
                assert api.lib.kem_keygen(pk.pointer,CT.byref(pl),sk.pointer,CT.byref(sl))==0
                assert (pl.value,sl.value)==(sizes["pk"],sizes["sk"]);kg=state(api)
                before=(pk.bytes(),sk.bytes())
                assert api.lib.kem_enc(pk.pointer,pl.value,ss.pointer,CT.byref(ssl),ct.pointer,CT.byref(cl))==0
                assert (ssl.value,cl.value)==(sizes["ss"],sizes["ct"]);enc=state(api)
                ciphertext=ct.bytes()
                assert api.lib.kem_dec(sk.pointer,sl.value,ct.pointer,cl.value,received.pointer,CT.byref(rl))==0
                assert rl.value==sizes["ss"] and received.bytes()==ss.bytes()
                assert (pk.bytes(),sk.bytes())==before and ct.bytes()==ciphertext
                observed.append((pk.bytes(),sk.bytes(),ciphertext,ss.bytes(),kg,enc,state(api)))
            assert observed[0]==observed[1],(p,side,case)
            fp.append(checksum((observed[0][0],bytes(range(56)),b"",observed[0][2])))
            records.append(dict(case=case,pk=observed[0][0].hex(),sk=observed[0][1].hex(),ct=observed[0][2].hex(),ss=observed[0][3].hex(),
                rng165_and_probe=[[v.hex() for v in step] for step in observed[0][4:]]))
    rec=dict(status="PASS",fingerprints=fp,records=records,module_sha256=sha(module(p,side)),reference_sha256=sha(module(p,"reference")),guard_bytes=32,offsets="0..15",rng165=True)
    save(receipt,rec);print("SCLOUD THIRTY FULL SECRETS RNG REPLAY PASS",p,side,flush=True);return rec

def bridge(p,side):
    work=G/p;receipt=work/("hash-bridge-"+side+".json")
    if receipt.exists():
        rec=json.loads(receipt.read_text());assert rec["module_sha256"]==sha(module(p,side));return
    lib=CT.CDLL(str(module(p,side)));checks=0
    fn=lib.pqf_scloud_shake128x2;fn.argtypes=[CT.c_void_p,CT.c_void_p,CT.c_size_t,CT.c_void_p,CT.c_void_p,CT.c_size_t];fn.restype=None
    abi=CT.CDLL(str(G/"abi.dylib")).pqf_check_abi;abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
    with budget.slot():
        for m in (0,1,20,167,168,169,336):
            data=[bytes((i*29+s*73)&255 for i in range(m)) for s in range(2)]
            for n in (0,1,167,168,169,335,336,337,760,1040,1480,2080,3000):
                expected=[hashlib.shake_128(d).digest(n) for d in data]
                inputs=[EndRegion(d) for d in data];outputs=[EndRegion(b"\xa5"*n) for _ in range(2)]
                try:
                    fn(outputs[0].pointer,outputs[1].pointer,n,inputs[0].pointer,inputs[1].pointer,m)
                    assert [o.bytes() for o in outputs]==expected
                    assert [i.bytes() for i in inputs]==data;checks+=1
                finally:
                    for region in inputs+outputs:region.close()
                for offset in range(16):
                    for distance in sorted({0,max(n-1,0),n,n+16}):
                        for reverse in (False,True):
                            starts=[32+offset,32+offset+distance]
                            if reverse:starts.reverse()
                            size=max(starts)+n+32
                            buf=(CT.c_ubyte*size)(*([165]*size));want=bytearray(bytes(buf))
                            step=max(n,1) if m>=168 else 168
                            for start in range(0,n,step):
                                take=min(step,n-start)
                                for s in range(2):want[starts[s]+start:starts[s]+start+take]=expected[s][start:start+take]
                            src=[Buffer(m,d) for d in data]
                            fn(CT.byref(buf,starts[0]),CT.byref(buf,starts[1]),n,src[0].pointer,src[1].pointer,m)
                            assert bytes(buf)==want
                            assert [s.bytes() for s in src]==data;checks+=1
        src0,src1=Buffer(20,bytes(20)),Buffer(20,bytes(20))
        out0,out1=Buffer(337),Buffer(337)
        assert abi(CT.cast(fn,CT.c_void_p),out0.pointer,out1.pointer,CT.c_void_p(337),src0.pointer,src1.pointer,CT.c_void_p(20),None,None)==0
        assert out0.bytes()==out1.bytes()==hashlib.shake_128(bytes(20)).digest(337)
        for bits in (128,256):
            f=getattr(lib,"shake"+str(bits));f.argtypes=[CT.c_void_p,CT.c_size_t,CT.c_void_p,CT.c_size_t];f.restype=None
            oracle=hashlib.shake_128 if bits==128 else hashlib.shake_256
            for m in (0,1,135,136,137,167,168,169,336,4096):
                data=bytes((i*13)&255 for i in range(m))
                for n in (0,1,135,136,137,167,168,169,337,4096):
                    src,out=EndRegion(data),EndRegion(bytes(n))
                    try:f(out.pointer,n,src.pointer,m);assert out.bytes()==oracle(data).digest(n) and src.bytes()==data;checks+=1
                    finally:src.close();out.close()
    save(receipt,dict(status="PASS",checks=checks,module_sha256=sha(module(p,side)),independent_hashlib=True,exact_page_bounds=True,all_offsets=True,overlap_copy_order=True,abi=True))
    print("SCLOUD HASHLIB PAGE OVERLAP ABI PASS",p,side,checks,flush=True)

def kat(p,side):
    work=G/p;receipt=work/("kat-"+side+".json")
    if receipt.exists():
        rec=json.loads(receipt.read_text());assert rec["module_sha256"]==sha(module(p,side));return rec
    out=work/("kat-"+side);out.mkdir()
    sys.path.insert(0,str(R/"tools"))
    from benchmark_arm_optimization import kat_command
    rec=kat_command(out/"recipe","kem-35",p,module(p,side),G/"ngcc_kat",out)
    assert rec["status"]=="pass";rec["module_sha256"]=sha(module(p,side));save(receipt,rec)
    print("SCLOUD GATE COMPLETE KAT PASS",p,side,flush=True);return rec

def closure(p,side):
    if side=="reference":
        rec=json.loads((BASE/"ngcc-build/build.json").read_text())
        entry=next(r for r in rec["candidates"] if r["id"]=="kem-35");assert entry["build_exit"]==0
        assert sha(CLEAN/"vendor/ngcc/kem-35/lib"/("lib"+p+".so"))==sha(module(p,side))
        lines=[s for s in Path(entry["log"]).read_text().splitlines() if "-Isrc/"+p+" " in s]
        return dependencies(G/p,"dependencies-reference",lines,CLEAN/"vendor/ngcc/kem-35")
    base=(G if side in ("parent","main") else final.L)/side/p
    rec=json.loads((base/"build/kem-35.build.json").read_text());assert rec["build_exit"]==0
    assert rec["modules"][0]["sha256"]==sha(module(p,side))
    for rel,value in rec["inputs_sha256"].items():assert sha(Path(rec["source_snapshot"])/rel)==value
    return dependencies(G/p,"dependencies-"+side,(base/"build/kem-35.build.log").read_text().splitlines(),base/"work/kem-35")

def prepare():
    final.base.frozen();G.mkdir(exist_ok=True)
    if not (G/"parent/project").exists():shutil.copytree(final.L/"candidate/project",G/"parent/project",symlinks=True)
    for name in ("ngcc_kat",):shutil.copy2(final.L/name,G/name)
    invoke(G,"abi-compile",["clang","-O2","-dynamiclib",C/"abi8.S","-o",G/"abi.dylib"])

def parent():
    prepare()
    for p in final.PARAMETERS:
        (G/p).mkdir(exist_ok=True);build(p,"parent",G/"parent/project")
        replay(p,"parent");bridge(p,"parent")
        assert kat(p,"parent")["generated_sha256"]==kat(p,"reference")["generated_sha256"]
        closure(p,"parent");closure(p,"reference")
        print("SCLOUD CLEAN SECOND BUILD GATES PASS",p,flush=True)
    save(G/"parent-completed.json",dict(status="PASS",parameters=final.PARAMETERS,publication_pending=True))

def finish():
    assert json.loads((final.L/"completed.json").read_text())["status"]=="PASS"
    assert json.loads((G/"parent-completed.json").read_text())["status"]=="PASS"
    for p in final.PARAMETERS:
        review=json.loads((final.L/p/"timing-review.json").read_text())
        for side in ("current","candidate"):
            replay(p,side);bridge(p,side);kat(p,side);closure(p,side)
        fp=json.loads((G/p/"replay-parent.json").read_text())["fingerprints"]
        for side in ("reference","current","candidate"):
            for batch in range(3):
                path=final.L/p/f"formal-{side}-{batch}.json"
                assert sha(path)==review["raw_sha256"][path.stem]
                assert json.loads(path.read_text())["public_case_fnv1a64"]==fp
        a=json.loads((final.L/"candidate"/p/"build/kem-35.build.json").read_text())
        b=json.loads((G/"parent"/p/"build/kem-35.build.json").read_text())
        assert a["inputs_sha256"]==b["inputs_sha256"]
        for key in ("compile_flags","cxxflags","assembly_flags"):
            assert a[key].replace(str(final.L/"candidate/project"),"<PROJECT>")==b[key].replace(str(G/"parent/project"),"<PROJECT>")
        save(G/p/"private-acceptance.json",dict(status="PASS",decision=review["decision"],fingerprints=fp,raw_sha256=review["raw_sha256"],modules={s:sha(module(p,s)) for s in ("reference","current","candidate","parent")},actual_main_verified=False))
    save(G/"completed.json",dict(status="PASS",publication_pending=True))
if __name__=="__main__":{"parent":parent,"finish":finish}[sys.argv[1]]()
