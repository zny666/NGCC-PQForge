"""Complete signature trial for register-carried final/initial two NTT layers."""
import ctypes as CT
import importlib.util
import json
import random
import re
import shutil
import statistics
import sys
from pathlib import Path
from next_pair import H,R,C,budget,run,save,sha
from next_small_hash_trial import HashTrial
from next_guarded_region import EndRegion
sys.path.insert(0,str(H.parent/"breadth-r06"))
from parent_signature_api import API,checksum
from next_focus_compass_sig_screen import narrow
T=HashTrial("sign-06",tuple(f"COMPASS-SIG-{n}" for n in (128,256,384,512)),
            C/"focus-compass-sig-small-r132",C/"feilian512-breadth-r23",__file__)

def setup():
    T.lane.mkdir()
    for side in ("current","candidate"):
        root=T.lane/side/"project";root.mkdir(parents=True)
        for folder in ("tools","metadata"):shutil.copytree(R/folder,root/folder,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
        (root/"vendor").mkdir();(root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
        shutil.copytree(R/"vendor/ngcc-opt-aarch64/sign-06",root/"vendor/ngcc-opt-aarch64/sign-06")
    overlay=T.lane/"candidate/project/vendor/ngcc-opt-aarch64/sign-06"
    shutil.copy2(H/"compass_small_fused.S",overlay/"asm/small_fused.S")
    text=(overlay/"ntt_asm.c").read_text()
    text=text.replace("void ntt(int32_t a[N])","void pqf_compass_small_forward(int32_t *, const int32_t *, const int32_t *, unsigned long, uint32_t, uint32_t);\nvoid pqf_compass_small_inverse(int32_t *, const int32_t *, const int32_t *, unsigned long, uint32_t, uint32_t);\n\nvoid ntt(int32_t a[N])")
    text=text.replace("len; len >>= 1","len >= 4; len >>= 1")
    text=text.replace("        k += N / (2 * len);\n    }\n}","        k += N / (2 * len);\n    }\n    pqf_compass_small_forward(a, zetas + N/4, zetas + N/2, N, Q, QINV);\n}")
    text=text.replace("    unsigned k = N - 1;\n    for (unsigned len = 1;","    pqf_compass_small_inverse(a, zetas + N/2 - 1, zetas + N - 1, N, Q, QINV);\n    unsigned k = N/4 - 1;\n    for (unsigned len = 4;")
    assert text.count("pqf_compass_small_forward(")==2 and text.count("pqf_compass_small_inverse(")==2
    (overlay/"ntt_asm.c").write_text(text)
    config=json.loads((overlay/"implementation.json").read_text());config["assembly"].append("asm/small_fused.S");save(overlay/"implementation.json",config)
    for name in ("timing-runner","runner-freeze.json"):shutil.copy2(T.runner_lane/name,T.lane/name)
    shutil.copy2(R/"benchmarks/ngcc-opt-aarch64/comparison.csv",T.lane/"previous-comparison.csv")
    helpers=[Path(__file__),H/"next_pair.py",H/"next_small_hash_trial.py",H/"compass_small_fused.S",
             H.parent/"breadth-r06/parent_signature_api.py",H.parent/"breadth-r03/parent_kem_api.py",
             H/"next_focus_compass_sig_screen.py",H/"next_guarded_region.py"]
    save(T.lane/"frozen-inputs.json",dict(reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
         sources={str(p.relative_to(T.lane)):sha(p) for side in ("current","candidate") for p in (T.lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
         helpers={str(p):sha(p) for p in helpers},baseline_libraries={p:sha(T.module(p,"reference")) for p in T.parameters}))
    print("COMPASS SIG FUSED FULL TRIAL FROZEN",flush=True)

def transform(values,z,q,qi,inverse):
    a=list(values);n=len(a);k=n if inverse else 0
    def mont(x,y):
        product=x*y;return narrow((product-narrow(product*qi)*q)//4294967296)
    lengths=[1<<i for i in range(n.bit_length()-1)] if inverse else [n>>i for i in range(1,n.bit_length())]
    for length in lengths:
        for start in range(0,n,2*length):
            k=k-1 if inverse else k+1;twiddle=-z[k] if inverse else z[k]
            for j in range(start,start+length):
                x,y=a[j],a[j+length]
                if inverse:a[j],a[j+length]=narrow(x+y),mont(narrow(x-y),twiddle)
                else:
                    t=mont(y,twiddle);a[j],a[j+length]=narrow(x+t),narrow(x-t)
    if inverse:a=[mont(x,20989 if q==8380417 else 537178) for x in a]
    return a

def verify(p):
    level=int(p.split("-")[-1]);n=256 if level<=256 else 512
    q,qi=(2081281,2263105025) if n==256 else (8380417,58728449)
    apis={s:API(str(T.module(p,s))) for s in ("reference","current","candidate")}
    assert len({json.dumps(api.sizes) for api in apis.values()})==1
    work=T.lane/p;records=[];fingerprints=[]
    with budget.slot():
        for case in range(46):
            seed=bytes((j+(case>>((j%8)*8)))&255 for j in range(48))
            length=56 if case<30 else (0,1,7,15,16,31,32,55,56,63,64,127,128,255,256,1024)[case-30]
            msg=bytes(range(56)) if case<30 else bytes((i*13+case)&255 for i in range(length))
            keys=[];sigs=[];verified=[]
            for api in apis.values():
                api.seed(seed);key=api.keygen(case%16);keys.append(key)
                sig=api.sign(key[1],msg,(case+3)%16);sigs.append(sig)
                verified.append(api.verify(key[0],sig[2],msg,case%16))
            assert keys[0]==keys[1]==keys[2] and sigs[0]==sigs[1]==sigs[2]
            assert verified[0]==verified[1]==verified[2] and sigs[0][0]==verified[0][0]==0
            for index,api in enumerate(apis.values()):
                assert api.verify(keys[(index+1)%3][0],sigs[(index+1)%3][2],msg,7)==verified[index]
            changed=bytes([msg[0]^128])+msg[1:] if msg else b"\x80"
            rejected=[api.verify(keys[0][0],sigs[0][2],changed,1) for api in apis.values()]
            assert rejected[0]==rejected[1]==rejected[2] and rejected[0][0]!=0
            if case<30:fingerprints.append(checksum((keys[0][0],changed,sigs[0][2],b"")))
            else:
                for position in (0,len(sigs[0][2])//2,len(sigs[0][2])-1):
                    altered=bytearray(sigs[0][2]);altered[position]^=128
                    observed=[api.verify(keys[0][0],bytes(altered),msg,15) for api in apis.values()]
                    assert observed[0]==observed[1]==observed[2]
                for pkclaim,sigclaim in ((0,apis["reference"].sizes["sig"]),(apis["reference"].sizes["pk"]-1,apis["reference"].sizes["sig"]),(apis["reference"].sizes["pk"],0),(apis["reference"].sizes["pk"],apis["reference"].sizes["sig"]-1)):
                    observed=[api.verify(keys[0][0],sigs[0][2],msg,3,pkclaim,sigclaim) for api in apis.values()]
                    assert observed[0]==observed[1]==observed[2]
            records.append(dict(case=case,pk=keys[0][0].hex(),sk=keys[0][1].hex(),signature=sigs[0][2].hex(),
                                keygen_rng=keys[0][2].hex(),sign_rng=sigs[0][3].hex(),verify_rng=verified[0][1].hex()))
        tables=re.findall(r"static const int32_t zetas\[N\] = \{(.*?)\};",(R/"vendor/ngcc-opt-aarch64/sign-06/ntt_reference.inc").read_text(),re.S)
        z=list(map(int,re.findall(r"-?\d+",tables[0 if n==256 else 1])));assert len(z)==n
        rng=random.Random(level);checks=0
        vectors=[[v]*n for v in (0,1,-1,q,-q,2147483647,-2147483648)]
        vectors+=[[1 if i==j else 0 for i in range(n)] for j in range(n)]
        vectors+=[[rng.randrange(-q,q) for _ in range(n)] for _ in range(32)]
        for inverse in (False,True):
            functions=[getattr(api.lib,f"pqcrystals_COMPASS_SIG{level}_ref_"+("invntt_tomont" if inverse else "ntt")) for api in apis.values()]
            for fn in functions:fn.argtypes=[CT.c_void_p];fn.restype=None
            for vector in vectors:
                expected=bytes((CT.c_int32*n)(*transform(vector,z,q,qi,inverse)))
                for fn in functions:
                    a=EndRegion(bytes((CT.c_int32*n)(*vector)))
                    try:fn(a.pointer);assert a.bytes()==expected;checks+=1
                    finally:a.close()
    save(work/"independent-api.json",dict(status="PASS",records=records,transform_integer_checks=checks,
         fingerprints=fingerprints,libraries={s:sha(T.module(p,s)) for s in apis}))
    print("COMPASS SIG FULL API AND INTEGER PASS",p,checks,flush=True)
    return fingerprints

def cohort():
    T.frozen()
    api=R/"vendor/ngcc/api"
    run(T.lane,"compile-kat",["clang","-O2","-std=gnu11","-I"+str(api),api/"ngcc_kat.c",api/"drng.c","-o",T.lane/"ngcc_kat"])
    sys.path.insert(0,str(R/"tools"))
    from benchmark_arm_optimization import kat_command
    for p in T.parameters:
        work=T.lane/p;work.mkdir()
        for side in ("current","candidate"):T.build(p,side)
        fp=verify(p);kats=[]
        for side in ("reference","current","candidate"):
            out=work/("kat-"+side);out.mkdir()
            rec=kat_command(out/"recipe","sign-06",p,T.module(p,side),T.lane/"ngcc_kat",out)
            assert rec["status"]=="pass",rec;save(work/("kat-"+side+".json"),rec);kats.append(rec["generated_sha256"])
        assert kats[0]==kats[1]==kats[2]
        arrays={clock:{s:[] for s in ("reference","current","candidate")} for clock in ("wall","cpu")};hashes={}
        for batch,order in enumerate((("reference","current","candidate"),("candidate","reference","current"),("current","candidate","reference"))):
            for side in order:
                tag=f"formal-{side}-{batch}";path=work/(tag+".json")
                run(work,tag,[T.lane/"timing-runner","speed-cpu",T.module(p,side),"30",path,"56","1"])
                raw=json.loads(path.read_text())
                assert raw["id"]=="sign-06" and raw["instance"]==p and raw["public_case_fnv1a64"]==fp
                assert raw["complete"] and raw["validation"]=="pass" and raw["samples"]==30 and raw["worker_threads"]==1
                for clock,key in (("wall","measurements"),("cpu","cpu_measurements")):
                    for row in raw[key]:assert set(row)=={"keygen","sign","verify"};arrays[clock][side].append(sum(row.values()))
                hashes[tag]=sha(path)
        result={};accept=True
        for clock,sides in arrays.items():
            st={s:dict(mean_ns=statistics.mean(v),median_ns=statistics.median(v)) for s,v in sides.items()}
            reduction={s:{m:100*(1-st["candidate"][m]/st[s][m]) for m in ("mean_ns","median_ns")} for s in ("reference","current")}
            accept &= all(v>=1 if clock=="wall" else v>0 for row in reduction.values() for v in row.values())
            result[clock]=dict(statistics=st,reductions_percent=reduction)
        save(work/"timing-review.json",dict(status="PASS",decision="PROMOTE" if accept else "HOLD",statistics=result,raw_sha256=hashes,publication_pending=True))
        print("COMPASS SIG FULL TIMING",p,"PROMOTE" if accept else "HOLD",result["wall"]["reductions_percent"],flush=True)
    T.frozen();save(T.lane/"completed.json",dict(status="PASS",publication_pending=True))
if __name__=="__main__":{"setup":setup,"cohort":cohort}[sys.argv[1]]()
