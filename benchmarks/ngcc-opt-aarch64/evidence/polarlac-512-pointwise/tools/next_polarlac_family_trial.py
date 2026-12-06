"""Frozen per-parameter PolarLAC expansion; exact API and DRNG parity."""
from next_pair import H,R,C,PY,budget,run,save,sha
from next_coverage_release import MainTrial
from next_hash_trial_verify import prepare
from next_polarlac_whole_resume import kat
import next_polarlac_report as independent
import next_polarlac_sm3_trial as shared
import ctypes as CT
import csv
import fcntl
import io
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
sys.path.insert(0,str(H.parent/"breadth-r06"))
from parent_signature_api import checksum

PARAMETERS=("POLARLAC-128","POLARLAC-256","POLARLAC-512","POLARLAC-512-Star")
TRIAL=MainTrial("kem-30",PARAMETERS,C/"polarlac-family-sm3-r93",C/"feilian512-breadth-r23",__file__)
REF=R/"vendor/ngcc/kem-30/Implementations/Reference_Implementation/x86"
BASE=R/"vendor/ngcc-opt-aarch64/kem-30"
SHARED=shared.SHARED


def api_adapter():
    original=(shared.TRIAL.lane/"kem_api_check.py").read_text()
    old='''        assert [getattr(self.d, name)() for name in
                ("kem_get_pk_len_bytes", "kem_get_sk_len_bytes", "kem_get_ct_len_bytes", "kem_get_ss_len_bytes")] == [530, 1570, 608, 16]'''
    new='''        self.sizes = [getattr(self.d, name)() for name in
                ("kem_get_pk_len_bytes", "kem_get_sk_len_bytes", "kem_get_ct_len_bytes", "kem_get_ss_len_bytes")]
        assert all(0 < n <= 65536 for n in self.sizes)'''
    assert old in original
    text=original.replace(old,new)
    text=text.replace('apis = [API(s) for s in ("installed", "candidate")]',
        'apis = [API(s) for s in ("installed", "candidate")]\nassert apis[0].sizes == apis[1].sizes\nPK, SK, CT, SS = apis[0].sizes')
    text=re.sub(r'\b(530|1570|608)\b',lambda m:{"530":"PK","1570":"SK","608":"CT"}[m[0]],text)
    changes={
        '(PK, SK, CT, 16)':'(PK, SK, CT, SS)',
        '(16, CT)':'(SS, CT)',
        'Guard(16,':'Guard(SS,',
        'Guard(16)':'Guard(SS)',
        'rl.value == 16':'rl.value == SS',
        'ol.value == 16':'ol.value == SS',
        '(0, 529, 531, MASK)':'(0, PK - 1, PK + 1, MASK)',
        '(0, 1, 2, 511, 1023, 1024, 1553, 1554, 1569)':
            'sorted({0, 1, 2, SK//3, SK//2-1, SK//2, SK-SS-1, SK-SS, SK-1})'}
    for old,new in changes.items():
        assert old in text,old
        text=text.replace(old,new)
    assert not re.search(r'\b(529|531|530|1570|608|1553|1554|1569)\b',text)
    compile(text,"kem_api_check.py","exec")
    return text,dict(original=str(shared.TRIAL.lane/"kem_api_check.py"),
        original_sha256=sha(shared.TRIAL.lane/"kem_api_check.py"),
        change="Read and compare sizes from API; retain 30 full records, every ciphertext byte mutation, secret-key regions, NULL/length/state/guard checks.",
        replacements=changes)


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
        overlay=root/"vendor/ngcc-opt-aarch64/kem-30";overlay.parent.mkdir()
        shutil.copytree(BASE,overlay);shutil.copytree(BASE,t.lane/"prior-overlay")
        config=json.loads((overlay/"implementation.json").read_text())
        assert config["parameters"]==["POLARLAC-Light"]
        invariants={}
        for p in PARAMETERS:
            ref=REF/p;glue=overlay/"glue"/p;glue.mkdir()
            for h in ref.glob("*.h"):shutil.copy2(h,glue/h.name)
            for name in ("auxfunc.c","drng.c","auxfunc.h","drng.h"):
                assert sha(ref/name)==sha(REF/"POLARLAC-Light"/name)
            for name in ("auxfunc.c","drng.c"):
                text=(BASE/"glue"/name).read_text().replace("../sm3/","../../sm3/")
                (glue/name).write_text(text)
            replace={"auxfunc.c":f"glue/{p}/auxfunc.c","drng.c":f"glue/{p}/drng.c"}
            if p=="POLARLAC-128":
                light=(REF/"POLARLAC-Light/ntt.c").read_text()
                source=(ref/"ntt.c").read_text()
                a=source.index("void mq_poly_ntt(");b=source.index("\nvoid base_mul(",a)
                la=light.index("void mq_poly_ntt(");lb=light.index("\nvoid base_mul(",la)
                assert source[a:b]==light[la:lb]
                for name in ("f","fn"):
                    pattern=rf"static const int16_t {name}\[128\] = \{{.*?\}};"
                    assert re.search(pattern,source,re.S)[0]==re.search(pattern,light,re.S)[0]
                optimized=(BASE/"glue/ntt.c").read_text()
                start=optimized.index("#if RL_KEM_N");end=optimized.index("\nvoid base_mul(",start)
                (glue/"ntt.c").write_text(source[:a]+optimized[start:end]+source[b:])
                replace["ntt.c"]=f"glue/{p}/ntt.c"
            config["parameters"].append(p)
            config["overrides"][p]={"replace":replace,"include_dirs":[f"glue/{p}"]}
            invariants[p]={name:sha(ref/name) for name in ("auxfunc.c","drng.c","auxfunc.h","drng.h","params.h","ntt.c")}
        config["description"]="PolarLAC family per-parameter SM3 assembly, XOF prefix reuse and batched DRNG; exact submitted state and API retained; Light and 128 additionally use exact signed-int16 whole NTT."
        save(overlay/"implementation.json",config)
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv";shutil.copy2(table,t.lane/"previous-comparison.csv")
        rows=[r for r in csv.DictReader(table.open()) if r["candidate_id"]=="kem-30" and r["parameter"] in PARAMETERS]
        assert not rows;save(t.lane/"previous-table-rows.json",rows)
        runner=json.loads((t.runner_lane/"runner-freeze.json").read_text())
        assert sha(t.runner_lane/"timing-runner")==runner["sha256"] and sha(runner["core"])==runner["core_sha256"]
        shutil.copy2(t.runner_lane/"timing-runner",t.lane/"timing-runner");save(t.lane/"runner-freeze.json",runner)
        text,adaptation=api_adapter();(t.lane/"kem_api_check.py").write_text(text)
        adaptation["adapted_sha256"]=sha(t.lane/"kem_api_check.py");save(t.lane/"api-helper-adaptation.json",adaptation)
        for name in ("test_sm3.py","test_drng.py","test_native.c","test_alloc.c"):shutil.copy2(SHARED/name,t.lane/name)
        helpers=[Path(__file__),H/"next_pair.py",H/"next_small_hash_trial.py",H/"next_coverage_release.py",
            H/"next_zc_coverage.py",H/"next_hash_trial_verify.py",H/"next_polarlac_report.py",
            H/"next_polarlac_sm3_trial.py",H/"next_polarlac_whole_resume.py",
            H/"next_polarlac_whole_micro.c",t.lane/"kem_api_check.py",
            *[t.lane/name for name in ("test_sm3.py","test_drng.py","test_native.c","test_alloc.c")]]
        save(t.lane/"frozen-inputs.json",dict(identity=t.identity,parameters=PARAMETERS,
            current_control="No prior assembly coverage for these four parameters; frozen current equals exact reference.",
            reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
            sources={str(p.relative_to(t.lane)):sha(p) for p in root.rglob("*") if p.is_file() and not p.is_symlink()},
            prior_overlay={str(p.relative_to(t.lane/"prior-overlay")):sha(p) for p in (t.lane/"prior-overlay").rglob("*") if p.is_file()},
            baseline_libraries={p:sha(t.module(p,"reference")) for p in PARAMETERS},
            helpers={str(p):sha(p) for p in helpers},reference_invariants=invariants,publication_pending=True))
    print("POLARLAC FAMILY STAGED",PARAMETERS,flush=True)


def verify(t,p,side):
    work=t.lane/p;out=work/("api-records-"+side);out.mkdir()
    tag="api-"+side
    argv=list(map(str,[PY,"-B",t.lane/"kem_api_check.py",t.module(p,"reference"),t.module(p,side),out]))
    save(work/(tag+".command.json"),dict(argv=argv,native_limit=4))
    with (work/(tag+".log")).open("x") as log:
        result=budget.native_run(argv,stdout=log,stderr=subprocess.STDOUT)
    save(work/(tag+".exit.json"),dict(exit=result.returncode))
    assert result.returncode==0,str(work/(tag+".log"))
    api=json.loads((out/"api-parity.json").read_text());assert api["status"]=="PASS"
    api["library_sha256"]=sha(t.module(p,side));save(work/("api-"+side+".json"),api)
    records=json.loads((out/"api-full-records.json").read_text())
    fp=[checksum((bytes.fromhex(r["pk"]),bytes(range(56)),b"",bytes.fromhex(r["ct"]))) for r in records]
    with budget.slot():
        d=CT.CDLL(str(t.module(p,side)))
        sizes=[]
        for key in ("pk","sk","ct","ss"):
            fn=getattr(d,f"kem_get_{key}_len_bytes");fn.restype=CT.c_ulonglong;sizes.append(fn())
        PK,SK,CL,SS=sizes;B=CT.c_ubyte;U=CT.c_ulonglong
        pk,sk,ct,ss,received=[(B*n)() for n in (PK,SK,CL,SS,SS)]
        pl,sl,cl,ssl,rl=[U() for _ in range(5)]
        abi=CT.CDLL(str(t.lane/"abi.dylib")).pqf_check_abi
        abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
        def call(name,*args):
            args=[CT.c_void_p(a) if isinstance(a,int) else CT.cast(a,CT.c_void_p) for a in args]
            assert abi(CT.cast(getattr(d,name),CT.c_void_p),*args,*([None]*(8-len(args))))==0
        seed=(B*48)(*range(48));d.ngcc_seed.argtypes=[CT.c_void_p,CT.c_size_t];d.ngcc_seed.restype=CT.c_int
        assert d.ngcc_seed(seed,48)==0
        call("kem_keygen",pk,CT.byref(pl),sk,CT.byref(sl));assert (pl.value,sl.value)==(PK,SK)
        assert bytes(pk).hex()==records[0]["pk"] and bytes(sk).hex()==records[0]["sk"]
        call("kem_enc",pk,PK,ss,CT.byref(ssl),ct,CT.byref(cl));assert (ssl.value,cl.value)==(SS,CL)
        assert bytes(ct).hex()==records[0]["ct"] and bytes(ss).hex()==records[0]["ss"]
        call("kem_dec",sk,SK,ct,CL,received,CT.byref(rl));assert rl.value==SS and bytes(received)==bytes(ss)
        if p=="POLARLAC-128":
            for name in ("mq_poly_ntt","mq_poly_intt","pqf_polarlac_ntt","pqf_polarlac_intt"):
                a=(CT.c_int16*256)(*range(256));call(name,a)
    shared.symmetric_check(t,p,side)
    if p=="POLARLAC-128":
        run(work,"oracle-"+side,[t.lane/"transform-runner",t.module(p,"reference"),"check",t.module(p,side)])
        oracle=json.loads((work/("oracle-"+side+".log")).read_text())
        assert oracle["status"]=="PASS" and oracle["checks"]==12292
    else:
        symmetric=json.loads((work/("symmetric-"+side+".json")).read_text())
        oracle=dict(status="PASS",checks=symmetric["differential_cases"],scope="SM3/XOF differential; NTT source unchanged.",ntt_source_unchanged=True)
    save(work/("oracle-"+side+".json"),oracle)
    save(work/("runner-abi-"+side+".json"),dict(status="PASS",fingerprints=fp,api_abi=True,
        kernel_abi=True,full_seed_replay=True,sizes=sizes))
    print("POLARLAC FAMILY API ABI PASS",p,side,api["implicit_rejection_and_mutated_sk_cases"],flush=True)
    return fp


def native_checks(t,p):
    overlay=t.lane/"candidate/project/vendor/ngcc-opt-aarch64/kem-30"
    glue=overlay/"glue"/p;work=t.lane/p
    run(work,"native-sanitized-compile",["clang","-O2","-std=gnu11","-fwrapv","-fno-strict-aliasing",
        "-march=armv8.4-a+crypto+sha3","-DPQF_SM3_TRACE","-fsanitize=address,undefined","-fno-sanitize-recover=all",
        "-I"+str(glue),t.lane/"test_native.c",glue/"auxfunc.c",glue/"drng.c",overlay/"asm/sm3.S","-o",work/"sanitized-native"])
    run(work,"native-sanitized",[work/"sanitized-native",t.module(p,"reference")])
    run(work,"allocation-compile",["clang","-O2","-std=gnu11","-fwrapv","-march=armv8.4-a+crypto+sha3",
        "-I"+str(overlay/"sm3"),"-I"+str(glue),t.lane/"test_alloc.c",overlay/"asm/sm3.S","-o",work/"allocation"])
    run(work,"allocation",[work/"allocation"])
    save(work/"native-symmetric.json",dict(status="PASS",sanitized_glue=True,actual_scalar_vector_trace=True,
        xof_first_second_allocation_failures=True,assembly_instrumentation=False))


def timing(t,p,fp):
    work=t.lane/p
    for batch,order in enumerate((("reference","current","candidate"),("candidate","reference","current"),("current","candidate","reference"))):
        for side in order:
            tag=f"formal-{side}-{batch}"
            run(work,tag,[t.lane/"timing-runner","speed-cpu",t.module(p,side),"30",work/(tag+".json"),"56"])
    result,hashes,fingerprints,decision=independent.recompute(work,t.identity,p)
    assert fingerprints==fp
    save(work/"timing-review.json",dict(status="PASS",statistics=result,raw_sha256=hashes,decision=decision,publication_pending=True))
    gains={clock:{metric:100*(1-v["candidate"]["end_to_end"][metric]/v["reference"]["end_to_end"][metric])
        for metric in ("mean_us","median_us")} for clock,v in result.items()}
    print("POLARLAC FAMILY FULL KEM",p,decision,json.dumps(gains),flush=True)
    return decision


def cohort():
    t=TRIAL;t.frozen();prepare(t)
    overlay=t.lane/"candidate/project/vendor/ngcc-opt-aarch64/kem-30"
    run(t.lane,"transform-compile",["clang","-O2","-std=gnu11","-fwrapv",H/"next_polarlac_whole_micro.c",overlay/"asm/whole.S","-o",t.lane/"transform-runner"])
    decisions={}
    for p in PARAMETERS:
        (t.lane/p).mkdir();t.build(p,"candidate")
        fp=verify(t,p,"candidate");native_checks(t,p)
        for side in ("reference","current","candidate"):kat(t,p,side)
        decisions[p]=timing(t,p,fp)
        if decisions[p]=="PROMOTE":
            t.build(p,"parent");assert verify(t,p,"parent")==fp;kat(t,p,"parent")
        save(t.lane/p/"parameter-completed.json",dict(status="PASS",decision=decisions[p],publication_pending=True))
    t.frozen();save(t.lane/"cohort-completed.json",dict(status="PASS",decisions=decisions,publication_pending=True))
    print("POLARLAC FAMILY COHORT FINISHED",decisions,flush=True)


if __name__=="__main__":
    if sys.argv[1]=="setup":setup()
    else:assert sys.argv[1]=="cohort";cohort()
