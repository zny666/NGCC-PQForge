"""Whole PolarLAC-Light transform: frozen complete KEM cohort."""
from next_pair import H, R, C, PY, budget, run, save, sha
from next_coverage_release import MainTrial
from next_hash_trial_verify import prepare, kat
from next_coverage_report import stats
from next_polarlac_whole_screen import assembly
import csv
import ctypes as CT
import fcntl
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
sys.path.insert(0, str(H.parent/"breadth-r06"))
from parent_signature_api import checksum

PARAMETER="POLARLAC-Light"
REF=R/"vendor/ngcc/kem-30/Implementations/Reference_Implementation/x86"/PARAMETER
OLD=C/"polarlaclight-breadth-r06"
TRIAL=MainTrial("kem-30",(PARAMETER,),C/"polarlaclight-whole-r91",C/"feilian512-breadth-r23",__file__)


def setup():
    t=TRIAL
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        t.lane.mkdir()
        root=t.lane/"candidate/project";root.mkdir(parents=True)
        for folder in ("tools","metadata"):
            shutil.copytree(R/folder,root/folder,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
        (root/"vendor").mkdir()
        (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
        overlay=root/"vendor/ngcc-opt-aarch64/kem-30"
        (overlay/"asm").mkdir(parents=True);(overlay/"glue").mkdir()
        (overlay/"asm/whole.S").write_text(assembly())
        for header in REF.glob("*.h"): shutil.copy2(header,overlay/"glue"/header.name)
        text=(REF/"ntt.c").read_text()
        start=text.index("void mq_poly_ntt(")
        end=text.index("\nvoid base_mul(",start)
        body="""#if RL_KEM_N != 256 || RL_KEM_Q != 257 || QINV != -255
#error "Whole transform requires POLARLAC-Light N=256 Q=257 QINV=-255"
#endif
extern void pqf_polarlac_ntt(int16_t *);
extern void pqf_polarlac_intt(int16_t *);
void mq_poly_ntt(int16_t *a) { pqf_polarlac_ntt(a); }
void mq_poly_intt(int16_t *a) { pqf_polarlac_intt(a); }
"""
        (overlay/"glue/ntt.c").write_text(text[:start]+body+text[end:])
        save(overlay/"implementation.json",dict(schema=1,id="kem-30",parameters=[PARAMETER],
            required_features=[],assembly=["asm/whole.S"],
            overrides={PARAMETER:{"replace":{"ntt.c":"glue/ntt.c"},"include_dirs":["glue"]}},
            description="POLARLAC-Light whole signed-int16 AArch64 NTT/INTT, fused short layers and preexpanded roots; exact representatives and submitted KEM API retained."))
        assert not (R/"vendor/ngcc-opt-aarch64/kem-30").exists()
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
        shutil.copy2(table,t.lane/"previous-comparison.csv")
        rows=[r for r in csv.DictReader(table.open()) if r["candidate_id"]=="kem-30"]
        assert not rows
        save(t.lane/"previous-table-rows.json",rows)
        runner=json.loads((t.runner_lane/"runner-freeze.json").read_text())
        assert sha(t.runner_lane/"timing-runner")==runner["sha256"] and sha(runner["core"])==runner["core_sha256"]
        shutil.copy2(t.runner_lane/"timing-runner",t.lane/"timing-runner")
        save(t.lane/"runner-freeze.json",runner)
        original=(OLD/"api_check.py").read_text()
        replacement="""from pathlib import Path
import sys
L = Path(sys.argv[3])
def lib(side):
    return Path(sys.argv[1 if side == "installed" else 2])
def save(path, data):
    path.write_text(json.dumps(data, indent=2) + "\\\\n")
"""
        # The adapter's source and original hash are retained, original helper untouched.
        adapted=original.replace("from lane import L, lib, save",replacement.replace('"\\\\n"','"\\n"'))
        assert adapted!=original
        (t.lane/"kem_api_check.py").write_text(adapted)
        save(t.lane/"api-helper-adaptation.json",dict(original=str(OLD/"api_check.py"),
            original_sha256=sha(OLD/"api_check.py"),adapted_sha256=sha(t.lane/"kem_api_check.py"),
            change="Only explicit library and output arguments; all API checks retained."))
        helpers=[Path(__file__),H/"next_polarlac_whole_screen.py",H/"next_polarlac_whole_micro.c",
                 H/"next_pair.py",H/"next_small_hash_trial.py",H/"next_hash_trial_verify.py"]
        save(t.lane/"frozen-inputs.json",dict(identity=t.identity,parameters=t.parameters,
            current_control="No prior accepted assembly coverage; frozen current equals exact reference.",
            reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
            sources={str(p.relative_to(t.lane)):sha(p) for p in root.rglob("*") if p.is_file() and not p.is_symlink()},
            baseline_libraries={PARAMETER:sha(t.module(PARAMETER,"reference"))},
            helpers={str(p):sha(p) for p in helpers}|{str(t.lane/"kem_api_check.py"):sha(t.lane/"kem_api_check.py")},
            publication_pending=True))
        for p in helpers: shutil.copy2(p,t.lane/p.name)
    print("POLARLAC WHOLE STAGED",flush=True)


def verify(t,p,side):
    work=t.lane/p
    out=work/("api-records-"+side);out.mkdir()
    argv=[PY,"-B",t.lane/"kem_api_check.py",t.module(p,"reference"),t.module(p,side),out]
    tag="api-"+side
    save(work/(tag+".command.json"),dict(argv=list(map(str,argv)),native_limit=4))
    with (work/(tag+".log")).open("x") as log:
        result=budget.native_run(list(map(str,argv)),stdout=log,stderr=subprocess.STDOUT)
    save(work/(tag+".exit.json"),dict(exit=result.returncode))
    assert result.returncode==0,str(work/(tag+".log"))
    api=json.loads((out/"api-parity.json").read_text());assert api["status"]=="PASS"
    api["library_sha256"]=sha(t.module(p,side))
    save(work/(tag+".json"),api)
    run(work,"oracle-"+side,[t.lane/"transform-runner",t.module(p,"reference"),"check",t.module(p,side)])
    oracle=json.loads((work/("oracle-"+side+".log")).read_text())
    assert oracle["status"]=="PASS" and oracle["checks"]==12292
    save(work/("oracle-"+side+".json"),oracle)
    records=json.loads((out/"api-full-records.json").read_text())
    fingerprints=[checksum((bytes.fromhex(r["pk"]),bytes(range(56)),b"",bytes.fromhex(r["ct"]))) for r in records]
    with budget.slot():
        d=CT.CDLL(str(t.module(p,side)))
        abi=CT.CDLL(str(t.lane/"abi.dylib")).pqf_check_abi
        abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
        d.ngcc_seed.argtypes=[CT.c_void_p,CT.c_size_t];d.ngcc_seed.restype=CT.c_int
        B=CT.c_ubyte;U=CT.c_ulonglong
        pk=(B*530)();sk=(B*1570)();ct=(B*608)();ss=(B*16)();received=(B*16)()
        pl,sl,cl,ssl,rl=[U() for _ in range(5)]
        def call(name,*args):
            args=[CT.c_void_p(a) if isinstance(a,int) else CT.cast(a,CT.c_void_p) for a in args]
            assert abi(CT.cast(getattr(d,name),CT.c_void_p),*args,*([None]*(8-len(args))))==0
        seed=(B*48)(*range(48));assert d.ngcc_seed(seed,48)==0
        call("kem_keygen",pk,CT.byref(pl),sk,CT.byref(sl))
        assert (pl.value,sl.value)==(530,1570)
        assert bytes(pk).hex()==records[0]["pk"] and bytes(sk).hex()==records[0]["sk"]
        call("kem_enc",pk,530,ss,CT.byref(ssl),ct,CT.byref(cl))
        assert (ssl.value,cl.value)==(16,608)
        assert bytes(ct).hex()==records[0]["ct"] and bytes(ss).hex()==records[0]["ss"]
        call("kem_dec",sk,1570,ct,608,received,CT.byref(rl))
        assert rl.value==16 and bytes(received)==bytes(ss)
        for name in ("mq_poly_ntt","mq_poly_intt","pqf_polarlac_ntt","pqf_polarlac_intt"):
            a=(CT.c_int16*256)(*range(256))
            call(name,a)
    save(work/("runner-abi-"+side+".json"),dict(status="PASS",fingerprints=fingerprints,
        api_abi=True,kernel_abi=True,full_seed_replay=True))
    print("POLARLAC API ORACLE ABI PASS",side,flush=True)
    return fingerprints


def timing(t,p,fingerprints):
    work=t.lane/p
    for batch,order in enumerate((("reference","current","candidate"),("candidate","reference","current"),("current","candidate","reference"))):
        for side in order:
            tag=f"formal-{side}-{batch}"
            run(work,tag,[t.lane/"timing-runner","speed-cpu",t.module(p,side),"30",work/(tag+".json"),"56"])
    result,hashes,fp,decision=recompute(work)
    assert fp==fingerprints
    save(work/"timing-review.json",dict(status="PASS",statistics=result,raw_sha256=hashes,
        decision=decision,publication_pending=True))
    print("POLARLAC FULL KEM",decision,json.dumps({clock:{metric:100*(1-v["candidate"]["end_to_end"][metric]/v["reference"]["end_to_end"][metric]) for metric in ("mean_us","median_us")} for clock,v in result.items()}),flush=True)
    return decision=="PROMOTE"


def recompute(work):
    arrays={clock:{side:[] for side in ("reference","current","candidate")} for clock in ("wall","cpu")}
    hashes={};fp=None;ops=("keygen","encaps","decaps")
    for side in ("reference","current","candidate"):
        for batch in range(3):
            tag=f"formal-{side}-{batch}";path=Path(work)/(tag+".json")
            d=json.loads(path.read_text())
            assert (d["id"],d["instance"])==("kem-30",PARAMETER)
            assert d["complete"] and d["validation"]=="pass" and d["samples"]==30
            assert (d["worker_threads"],d["message_bytes"],d["unit"])==(1,56,"ns")
            assert d["actual_backend"]==("AArch64_Assembly" if side=="candidate" else "Reference_Implementation")
            assert d["seed_schedule"]=="original-48-byte-sample-index-v1"
            if fp is None: fp=d["public_case_fnv1a64"]
            assert len(fp)==30 and fp==d["public_case_fnv1a64"]
            for clock,key in (("wall","measurements"),("cpu","cpu_measurements")):
                assert len(d[key])==30
                assert all(set(row)==set(ops) and all(math.isfinite(v) and v>0 for v in row.values()) for row in d[key])
                arrays[clock][side].extend(d[key])
            hashes[tag]=sha(path)
    result={clock:{side:{op:stats([sum(row.values()) if op=="end_to_end" else row[op] for row in rows])
                        for op in (*ops,"end_to_end")} for side,rows in sides.items()} for clock,sides in arrays.items()}
    promote=all(100*(1-result[clock]["candidate"]["end_to_end"][metric]/result[clock][side]["end_to_end"][metric]) >= (1 if clock=="wall" else 1e-12)
                for clock in result for side in ("reference","current") for metric in ("mean_us","median_us"))
    for clock in result: result[clock]["installed"]=result[clock]["reference"]
    return result,hashes,fp,"PROMOTE" if promote else "HOLD"


def cohort():
    t=TRIAL;p=PARAMETER;t.frozen();prepare(t);(t.lane/p).mkdir()
    overlay=t.lane/"candidate/project/vendor/ngcc-opt-aarch64/kem-30"
    run(t.lane,"transform-compile",["clang","-O2","-std=gnu11","-fwrapv",H/"next_polarlac_whole_micro.c",overlay/"asm/whole.S","-o",t.lane/"transform-runner"])
    t.build(p,"candidate")
    fp=verify(t,p,"candidate")
    for side in ("reference","current","candidate"):kat(t,p,side)
    accept=timing(t,p,fp)
    if accept:
        t.build(p,"parent");assert verify(t,p,"parent")==fp;kat(t,p,"parent")
    t.frozen()
    save(t.lane/"cohort-completed.json",dict(status="PASS",decisions={p:"PROMOTE" if accept else "HOLD"},publication_pending=True))


if __name__=="__main__":
    if sys.argv[1]=="setup":setup()
    else: assert sys.argv[1]=="cohort";cohort()
