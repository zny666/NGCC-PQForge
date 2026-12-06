"""Frozen Phoenix SM3 signature refinement, full API parity and rotating timing."""
from next_pair import H,R,C,PY,budget,run,save,sha
from next_small_hash_trial import HashTrial
from next_phoenix_sm3_screen import P,REF,SCREEN,refined,checks
from next_polarlac_report import summarize
import ctypes as CT
import csv
import fcntl
import importlib.util
import inspect
import json
from pathlib import Path
import shutil
import subprocess
import sys
sys.path.insert(0,str(H.parent/"breadth-r06"))
from parent_signature_api import API,checksum
import next_phoenix_verify as prior

class SignatureTrial(HashTrial):
    def module(self,p,side):
        if side=="main":
            return self.lane/"main"/p/"build/modules"/self.identity/"lib"/("lib"+p+".so")
        return super().module(p,side)

TRIAL=SignatureTrial("sign-19",(P,),C/"phoenix-sm3-128f-compression-r95",C/"phoenix128f-breadth-r26",__file__)

def adapter():
    text=inspect.getsource(prior.verify)
    text=text[:text.index("    raw={}")]
    substitutions={
        "def verify(name, side, bound):":"def exact_api(t,p,side):",
        "    _, _, lane = paths(name)":"    lane=t.lane/p",
        "    apis = [API(str(p)) for p in (libraries(name)[0], target(name,side))]":
            '    apis=[API(str(t.module(p,label))) for label in ("reference",side)]'}
    for a,b in substitutions.items():
        assert text.count(a)==1,a;text=text.replace(a,b)
    text+="""    result=dict(status="PASS",paired_exact_checks=paired,cross_verifications=cross,
        actual_rejections=failures,formal_full_records_per_side=30,independent_seed_cases=16,
        sizes=apis[0].sizes,formal_full_records=formal_records,runner_fingerprints=checksums,
        libraries=[dict(path=str(a.path),sha256=sha(a.path)) for a in apis],
        scope="Exact full keys and signature buffers, return/length contracts, RNG165 and probes, guards, offsets, message/signature/length rejection and cross verification.",
        limitations="Bounded cases; generated KAT is not an official-vector claim.")
    save(lane/("api-"+side+".json"),result)
    print("PHOENIX SM3 FULL API PASS",side,paired,cross,failures,flush=True)
    return checksums
"""
    compile(text,"exact-signature-api.py","exec")
    return text

def setup():
    t=TRIAL
    assert json.loads((SCREEN/"source-receipt.json").read_text())["status"]=="PASS"
    assert refined()==(SCREEN/"candidate.c").read_text()
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX);t.lane.mkdir()
        for side in ("current","candidate"):
            root=t.lane/side/"project";root.mkdir(parents=True)
            for folder in ("tools","metadata"):
                shutil.copytree(R/folder,root/folder,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
            (root/"vendor").mkdir();(root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
            overlay=root/"vendor/ngcc-opt-aarch64/sign-19";overlay.parent.mkdir()
            shutil.copytree(R/"vendor/ngcc-opt-aarch64/sign-19",overlay)
            shutil.copytree(R/"vendor/ngcc-opt-aarch64/_shared",overlay.parent/"_shared")
        base=t.lane/"candidate/project/vendor/ngcc-opt-aarch64/sign-19"
        (base/"glue"/P/"sm3_drng.c").write_text(refined())
        config=json.loads((base/"implementation.json").read_text())
        config["overrides"][P]["replace"]["src/"+P+"/sm3_drng.c"]="glue/"+P+"/sm3_drng.c"
        save(base/"implementation.json",config)
        shutil.copytree(R/"vendor/ngcc-opt-aarch64/sign-19",t.lane/"prior-overlay")
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv";shutil.copy2(table,t.lane/"previous-comparison.csv")
        rows=[r for r in csv.DictReader(table.open()) if (r["candidate_id"],r["parameter"])==(t.identity,P)]
        assert len(rows)==4;save(t.lane/"previous-table-rows.json",rows)
        runner=json.loads((t.runner_lane/"runner-freeze.json").read_text())
        assert sha(t.runner_lane/"timing-runner")==runner["sha256"] and sha(runner["core"])==runner["core_sha256"]
        shutil.copy2(t.runner_lane/"timing-runner",t.lane/"timing-runner");save(t.lane/"runner-freeze.json",runner)
        (t.lane/"exact-signature-api.py").write_text(adapter())
        helpers=[Path(__file__),H/"next_phoenix_sm3_screen.py",H/"next_phoenix_sm3_native.c",
            H/"next_pair.py",H/"next_small_hash_trial.py",H/"next_guarded_region.py",H/"next_cedrus_model.py",
            H/"next_polarlac_report.py",H/"next_phoenix_verify.py",t.lane/"exact-signature-api.py",
            H.parent/"breadth-r06/parent_signature_api.py",H.parent/"breadth-r03/parent_kem_api.py"]
        save(t.lane/"frozen-inputs.json",dict(identity=t.identity,parameters=[P],
            reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
            sources={str(p.relative_to(t.lane)):sha(p) for side in ("current","candidate")
                for p in (t.lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
            helpers={str(p):sha(p) for p in helpers},
            baseline_libraries={P:sha(t.module(P,"reference"))},
            prior_overlay={str(p.relative_to(t.lane/"prior-overlay")):sha(p)
                for p in (t.lane/"prior-overlay").rglob("*") if p.is_file()},
            current_control="Independently rebuilt frozen accepted AArch64 assembly overlay.",
            changed_sources=["glue/"+P+"/sm3_drng.c","implementation.json"],publication_pending=True))
    print("PHOENIX SM3 FROZEN STAGED",P,flush=True)

def verify(t,p,side):
    with budget.slot():
        component=checks(t.module(p,"reference"),t.module(p,side),t.lane/"abi.dylib")
        save(t.lane/p/("oracle-"+side+".json"),component)
        scope=dict(API=API,checksum=checksum,save=save,sha=sha)
        exec(compile((t.lane/"exact-signature-api.py").read_text(),"exact-signature-api.py","exec"),scope)
        fp=scope["exact_api"](t,p,side)
        # ABI at actual keygen/sign/verify APIs, with deterministic first-case output.
        api=API(str(t.module(p,side)));U=CT.c_ulonglong;B=CT.c_ubyte
        pk,sk,sn=[(B*api.sizes[k])() for k in ("pk","sk","sig")]
        message=(B*56)(*range(56));pl,sl,nl=U(),U(),U()
        abi=CT.CDLL(str(t.lane/"abi.dylib")).pqf_check_abi
        abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
        def call(name,*args):
            values=[CT.c_void_p(a) if isinstance(a,int) else CT.cast(a,CT.c_void_p) for a in args]
            assert abi(CT.cast(getattr(api.lib,name),CT.c_void_p),*values,*([None]*(8-len(values))))==0
        api.seed(bytes(range(48)));call("sig_keygen",pk,CT.byref(pl),sk,CT.byref(sl))
        assert (pl.value,sl.value)==(api.sizes["pk"],api.sizes["sk"])
        call("sig_sign",sk,sl.value,message,56,sn,CT.byref(nl))
        assert 0<nl.value<=api.sizes["sig"]
        assert api.verify(bytes(pk),bytes(sn)[:nl.value],bytes(message),0)[0]==0
        call("sig_verify",pk,pl.value,sn,nl.value,message,56)
        record=json.loads((t.lane/p/("api-"+side+".json")).read_text())["formal_full_records"][0]
        assert bytes(pk).hex()==record["pk"] and bytes(sk).hex()==record["sk"]
        assert bytes(sn).hex()==record["full_signature_buffer"] and nl.value==record["signature_length"]
        save(t.lane/p/("runner-abi-"+side+".json"),dict(status="PASS",api_abi=True,kernel_abi=True,fingerprints=fp))
    return fp

def kat(t,p,side):
    work=t.lane/p;out=work/("kat-"+side);out.mkdir()
    run(work,"kat-"+side,[t.lane/"ngcc_kat","--out-dir",out,"--count","100","--timeout","0",t.module(p,side)],allowed=(0,2))
    files=list(out.glob("KAT_*.txt"));assert len(files)==1
    assert files[0].read_text().count("Count = ")==100
    hashes={f.name:sha(f) for f in files}
    receipt=work/"kat-reference-hashes.json"
    if side=="reference":save(receipt,hashes)
    else:assert hashes==json.loads(receipt.read_text())
    print("PHOENIX SM3 KAT PASS",side,100,flush=True)

def recompute(directory,identity,p):
    assert (identity,p)==("sign-19",P)
    ops=("keygen","sign","verify");sides=("reference","current","candidate")
    data={clock:{s:{op:[] for op in (*ops,"end_to_end")} for s in sides} for clock in ("wall","cpu")}
    hashes={};fp=None
    for batch in range(3):
        for side in sides:
            tag=f"formal-{side}-{batch}";path=Path(directory)/(tag+".json");raw=json.loads(path.read_text())
            assert (raw["id"],raw["instance"])==(identity,p) and raw["validation"]=="pass" and raw["complete"] is True
            assert (raw["samples"],raw["worker_threads"],raw["message_bytes"],raw["unit"])==(30,1,56,"ns")
            assert raw["actual_backend"]==("Reference_Implementation" if side=="reference" else "AArch64_Assembly")
            assert raw["seed_schedule"]=="original-48-byte-sample-index-v1" and raw["hash_repetitions"]==1
            if fp is None:fp=raw["public_case_fnv1a64"]
            assert len(fp)==30 and fp==raw["public_case_fnv1a64"]
            for clock,key in (("wall","measurements"),("cpu","cpu_measurements")):
                assert len(raw[key])==30
                for row in raw[key]:
                    assert set(row)==set(ops)
                    for op in ops:data[clock][side][op].append(row[op])
                    data[clock][side]["end_to_end"].append(sum(row.values()))
            hashes[tag]=sha(path)
    result={c:{s:{op:summarize(v) for op,v in rows.items()} for s,rows in sides_.items()} for c,sides_ in data.items()}
    accepted=True
    for clock,values in result.items():
        for side in ("reference","current"):
            for metric in ("mean_us","median_us"):
                gain=100*(1-values["candidate"]["end_to_end"][metric]/values[side]["end_to_end"][metric])
                accepted &= gain>=1 if clock=="wall" else gain>0
        values["installed"]=values["current"]
    return result,hashes,fp,"PROMOTE" if accepted else "HOLD"

def cohort():
    t=TRIAL;t.frozen();work=t.lane/P;work.mkdir()
    api=R/"vendor/ngcc/api"
    run(t.lane,"kat-compile",["clang","-O2","-std=gnu11","-I"+str(api),api/"ngcc_kat.c",api/"drng.c","-o",t.lane/"ngcc_kat"])
    run(t.lane,"abi-compile",["clang","-dynamiclib",C/"abi8.S","-o",t.lane/"abi.dylib"])
    for side in ("current","candidate"):t.build(P,side)
    # Short full API smoke precedes expensive replay and generated KAT.
    for side in ("reference","current","candidate"):
        run(work,"smoke-"+side,[t.lane/"timing-runner","speed-cpu",t.module(P,side),"2",work/("smoke-"+side+".json"),"56"])
    smoke=[json.loads((work/("smoke-"+s+".json")).read_text()) for s in ("reference","current","candidate")]
    assert all(d["validation"]=="pass" and d["public_case_fnv1a64"]==smoke[0]["public_case_fnv1a64"] for d in smoke)
    fp=verify(t,P,"current");assert verify(t,P,"candidate")==fp
    for side in ("reference","current","candidate"):kat(t,P,side)
    for batch,order in enumerate((("reference","current","candidate"),("candidate","reference","current"),("current","candidate","reference"))):
        for side in order:
            tag=f"formal-{side}-{batch}"
            run(work,tag,[t.lane/"timing-runner","speed-cpu",t.module(P,side),"30",work/(tag+".json"),"56"])
    result,hashes,checksums,decision=recompute(work,t.identity,P);assert checksums==fp
    save(work/"timing-review.json",dict(status="PASS",statistics=result,raw_sha256=hashes,decision=decision,publication_pending=True))
    gains={clock:{s:{m:100*(1-v["candidate"]["end_to_end"][m]/v[s]["end_to_end"][m])
        for m in ("mean_us","median_us")} for s in ("reference","current")} for clock,v in result.items()}
    print("PHOENIX SM3 FULL SIGNATURE",decision,json.dumps(gains),flush=True)
    if decision=="PROMOTE":
        t.build(P,"parent");assert verify(t,P,"parent")==fp;kat(t,P,"parent")
    t.frozen();save(t.lane/"cohort-completed.json",dict(status="PASS",decisions={P:decision},gains=gains,publication_pending=True))
    print("PHOENIX SM3 COHORT FINISHED",decision,flush=True)

if __name__=="__main__":
    if sys.argv[1]=="setup":setup()
    else:assert sys.argv[1]=="cohort";cohort()
