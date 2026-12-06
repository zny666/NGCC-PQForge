"""Actual-tree release validation for confirmed PolarLAC pointwise code."""
import ctypes as CT
import fcntl
import importlib.util
import json
import random
import shutil
import subprocess
import sys
from pathlib import Path
import next_focus_polarlac_pointwise_trial as trial
import next_focus_polarlac_pointwise_confirm as confirmation
import next_coverage_release as old
from next_pair import R, H, C, budget, save, sha
from next_hash_direct_acceptance_resume import dependencies

T = trial.T
base_module = T.module
T.module = lambda p,s: T.lane / "main" / p / "build/modules/kem-30/lib" / ("lib"+p+".so") if s=="main" else base_module(p,s)
G = C / "focus-polarlac-pointwise-release-r167"

def receipt(p, side):
    return json.loads((T.lane / side / p / "build/kem-30.build.json").read_text())

def normalized(closure,p,side):
    rec=receipt(p,side)
    root=R if side=="main" else T.lane/("candidate" if side=="parent" else side)/"project"
    bases=((R/"vendor/ngcc","REFERENCE"),(Path(rec["source_snapshot"]),"SNAPSHOT"),
           (T.lane/side/p/"work","WORK"),(root,"PROJECT"))
    out={}
    for name,value in closure.items():
        path=Path(name)
        for base,label in bases:
            if path.is_relative_to(base):
                key=label+"/"+str(path.relative_to(base));break
        else:key=str(path)
        assert key not in out or out[key]==value
        out[key]=value
    return out

def pointwise(p,side):
    libs={s:CT.CDLL(str(T.module(p,s))) for s in ("reference",side)}
    abi=CT.CDLL(str(T.lane/"abi.dylib")).pqf_check_abi
    abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
    rng=random.Random(167)
    count=0
    with budget.slot():
        for name in ("mq_poly_pointwise_mul","con_poly_mul_ntt"):
            funcs={s:getattr(lib,name) for s,lib in libs.items()}
            for fn in funcs.values():fn.argtypes=[CT.c_void_p]*3;fn.restype=None
            for c in range(256):
                values=[(-32768 if c==0 else 32767 if c==1 else rng.randrange(-32768,32768)) for _ in range(4096)]
                for alias in (0,1024,2048,1023,1025,2047,2049):
                    buffers=[(CT.c_int16*4096)(*values) for _ in funcs]
                    for fn,buf in zip(funcs.values(),buffers):
                        fn(CT.byref(buf,alias*2),CT.byref(buf,2048),CT.byref(buf,4096))
                    assert bytes(buffers[0])==bytes(buffers[1]),(p,side,name,c,alias)
                    count+=1
            buffers=[(CT.c_int16*1024)(*range(1024)) for _ in range(3)]
            want=(CT.c_int16*1024)()
            funcs["reference"](want,buffers[1],buffers[2])
            assert abi(CT.cast(funcs[side],CT.c_void_p),*map(CT.cast,buffers,[CT.c_void_p]*3),*([None]*5))==0
            assert bytes(buffers[0])==bytes(want)
    save(G/p/("pointwise-"+side+".json"),dict(status="PASS",checks=count,full_int16=True,
         exact_alias=True,partial_overlap=True,abi=True,module_sha256=sha(T.module(p,side))))
    print("POLAR ACTUAL MODULE POINTWISE ABI PASS",p,side,count,flush=True)

def main():
    assert all(v=="PROMOTE" for v in json.loads((confirmation.L/"completed.json").read_text())["decisions"].values())
    T.frozen();G.mkdir()
    for p in T.parameters:
        (G/p).mkdir()
        for side in ("current","candidate","parent"):pointwise(p,side)
    candidate=T.lane/"candidate/project/vendor/ngcc-opt-aarch64/kem-30"
    control=T.lane/"current/project/vendor/ngcc-opt-aarch64/kem-30"
    dest=R/"vendor/ngcc-opt-aarch64/kem-30"
    owned=["implementation.json"]+[f"glue/{p}/ntt.c" for p in T.parameters]
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        for file in control.rglob("*"):
            if file.is_file():assert sha(dest/file.relative_to(control))==sha(file)
        for rel in owned:shutil.copy2(candidate/rel,dest/rel)
        try:
            for p in T.parameters:
                base=T.lane/"main"/p
                spec=importlib.util.spec_from_file_location("polar_pointwise_main",R/"tools/arm_optimization.py")
                arm=importlib.util.module_from_spec(spec);spec.loader.exec_module(arm)
                arm.subprocess.check_output=lambda argv,**kw:budget.run(argv,check=True,stdout=subprocess.PIPE,**kw).stdout
                arm.build("kem-30",[p],base/"work",base/"build",jobs=1)
                fp=trial.prior.verify(T,p,"main")
                assert fp==json.loads((T.lane/p/"runner-abi-parent.json").read_text())["fingerprints"]
                trial.prior.decoder(p,"main")
                trial.prior.kat(T,p,"main")
                pointwise(p,"main")
                closures={s:old.closure(T,p,s,G/p) for s in ("current","candidate","parent","main")}
                original=json.loads((old.BASE/"ngcc-build/build.json").read_text())
                entry=next(c for c in original["candidates"] if c["id"]=="kem-30")
                assert entry["build_exit"]==0
                assert sha(old.CLEAN/"vendor/ngcc/kem-30/lib"/("lib"+p+".so"))==sha(T.module(p,"reference"))
                lines=[line for line in Path(entry["log"]).read_text().splitlines() if "-Isrc/"+p+" " in line]
                closures["reference"]=dependencies(G/p,"dependencies-reference",lines,old.CLEAN/"vendor/ngcc/kem-30")
                for side in ("parent","main"):
                    assert receipt(p,side)["inputs_sha256"]==receipt(p,"candidate")["inputs_sha256"]
                    assert normalized(closures[side],p,side)==normalized(closures["candidate"],p,"candidate")
                flags={}
                for side in ("current","candidate","parent","main"):
                    root=R if side=="main" else T.lane/("candidate" if side=="parent" else side)/"project"
                    flags[side]={k:receipt(p,side)[k].replace(str(root),"<PROJECT>") for k in ("compile_flags","cxxflags","assembly_flags")}
                assert all(v==flags["candidate"] for v in flags.values())
                st,hashes,fp2,decision=confirmation.recompute(confirmation.L/p,"kem-30",p)
                assert decision=="PROMOTE" and fp==fp2
                save(G/p/"acceptance.json",dict(status="PASS",decision=decision,actual_main_verified=True,
                     statistics=st,raw_sha256=hashes,fingerprints=fp,closures=closures,normalized_flags=flags,
                     modules={s:sha(T.module(p,s)) for s in ("reference","current","candidate","parent","main")},
                     kat_sha256=json.loads((T.lane/p/"kat-reference-hashes.json").read_text()),
                     kat_limitation="All five complete 100-record generated KATs agree; inherited reference mismatch with author vectors gives exit 2.",
                     generated_kat_records=100))
                print("POLAR POINTWISE ACTUAL MAIN PASS",p,flush=True)
        except Exception:
            for rel in owned:
                if (control/rel).exists():shutil.copy2(control/rel,dest/rel)
                elif (dest/rel).exists():(dest/rel).unlink()
            save(G/"rollback.json",dict(status="RESTORED_PREDECESSOR"))
            raise
    save(G/"completed.json",dict(status="PASS",parameters=T.parameters))

if __name__=="__main__":main()
