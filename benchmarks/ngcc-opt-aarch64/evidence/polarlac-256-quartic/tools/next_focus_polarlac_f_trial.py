"""Complete KEM validation of the independently screened polar min-sum."""
import ctypes as CT
import csv
import fcntl
import json
import random
import shutil
import sys
from pathlib import Path
from next_pair import H,R,C,budget,run,save,sha
from next_small_hash_trial import HashTrial
from next_polarlac_family_trial import TRIAL as PRIOR,verify,native_checks,REF
from next_polarlac_large_trial import recompute
from next_polarlac_whole_resume import kat
from next_hash_trial_verify import prepare
from next_guarded_region import EndRegion
import next_focus_polarlac_f_screen as screen

T=HashTrial("kem-30",screen.PARAMETERS,C/"focus-polarlac-minsum-kem-r155",
            PRIOR.runner_lane,__file__)


def setup():
    assert json.loads((screen.L/"completed.json").read_text())["status"]=="PASS"
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        T.lane.mkdir()
        for side in ("current","candidate"):
            root=T.lane/side/"project"
            root.mkdir(parents=True)
            for name in ("tools","metadata"):
                shutil.copytree(R/name,root/name,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
            (root/"vendor").mkdir()
            (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
            shutil.copytree(R/"vendor/ngcc-opt-aarch64/kem-30",root/"vendor/ngcc-opt-aarch64/kem-30")
        overlay=T.lane/"candidate/project/vendor/ngcc-opt-aarch64/kem-30"
        config=json.loads((overlay/"implementation.json").read_text())
        for p in T.parameters:
            source=(screen.L/p/"polar.c").read_text()
            extra="int64_t pqf_polar_f_check(int64_t a, int64_t b) { return pqf_polar_f(a,b); }\n"
            assert source.count(extra)==1
            (overlay/"glue"/p/"polar.c").write_text(source.replace(extra,""))
            config["overrides"][p]["replace"]["polar.c"]=f"glue/{p}/polar.c"
        save(overlay/"implementation.json",config)
        for name in ("timing-runner","runner-freeze.json","kem_api_check.py",
                     "api-helper-adaptation.json","test_sm3.py","test_drng.py",
                     "test_native.c","test_alloc.c"):
            shutil.copy2(PRIOR.lane/name,T.lane/name)
        shutil.copy2(R/"benchmarks/ngcc-opt-aarch64/comparison.csv",T.lane/"previous-comparison.csv")
        helpers=[Path(__file__),Path(screen.__file__),H/"next_pair.py",H/"next_small_hash_trial.py",
            H/"next_polarlac_family_trial.py",H/"next_polarlac_large_trial.py",
            H/"next_polarlac_report.py",H/"next_polarlac_whole_resume.py",
            H/"next_hash_trial_verify.py",H/"next_guarded_region.py",
            *[T.lane/n for n in ("kem_api_check.py","test_sm3.py","test_drng.py","test_native.c","test_alloc.c")]]
        save(T.lane/"frozen-inputs.json",dict(reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
            sources={str(f.relative_to(T.lane)):sha(f) for side in ("current","candidate")
                     for f in (T.lane/side/"project").rglob("*") if f.is_file() and not f.is_symlink()},
            helpers={str(p):sha(p) for p in helpers},
            baseline_libraries={p:sha(T.module(p,"reference")) for p in T.parameters},
            publication_pending=True))
    print("POLAR MINSUM FULL KEM FROZEN",flush=True)


def decoder(p,side):
    libs={s:CT.CDLL(str(T.module(p,s))) for s in ("reference",side)}
    funcs={s:lib.decode_polar for s,lib in libs.items()}
    for fn in funcs.values():
        fn.argtypes=[CT.c_void_p,CT.c_void_p]
        fn.restype=None
    rng=random.Random(155)
    with budget.slot():
        for case in range(768):
            values=([0]*1024 if case==0 else
                    [(case%3-1)*9007199254740992]*1024 if case<4 else
                    [rng.choice((-1,0,1))*rng.randrange(9007199254740993) for _ in range(1024)])
            data=bytes((CT.c_int64*1024)(*values))
            src=EndRegion(data)
            outputs=[]
            try:
                for fn in funcs.values():
                    dst=EndRegion(b"\xa5"*64)
                    try:
                        fn(dst.pointer,src.pointer)
                        outputs.append(dst.bytes())
                        assert src.bytes()==data
                    finally:dst.close()
                assert outputs[0]==outputs[1],case
            finally:src.close()
        abi=CT.CDLL(str(T.lane/"abi.dylib")).pqf_check_abi
        abi.argtypes=[CT.c_void_p]*9
        abi.restype=CT.c_int
        src,out=EndRegion(bytes(8192)),EndRegion(bytes(64))
        try:
            assert abi(CT.cast(funcs[side],CT.c_void_p),out.pointer,src.pointer,*([None]*6))==0
        finally:src.close();out.close()
    save(T.lane/p/("decoder-"+side+".json"),dict(status="PASS",checks=768,
        zero_and_ties=True,page_guards=True,native_abi=True,module_sha256=sha(T.module(p,side))))
    print("POLAR FULL DECODER PAGE ABI PASS",p,side,flush=True)


def cohort():
    T.frozen()
    prepare(T)
    decisions={}
    for p in T.parameters:
        work=T.lane/p
        work.mkdir()
        for side in ("current","candidate"):T.build(p,side)
        fp=verify(T,p,"current")
        assert verify(T,p,"candidate")==fp
        for side in ("current","candidate"):decoder(p,side)
        native_checks(T,p)
        for side in ("reference","current","candidate"):kat(T,p,side)
        for batch,order in enumerate((("reference","current","candidate"),
                                     ("candidate","reference","current"),
                                     ("current","candidate","reference"))):
            for side in order:
                tag=f"formal-{side}-{batch}"
                run(work,tag,[T.lane/"timing-runner","speed-cpu",T.module(p,side),
                             "30",work/(tag+".json"),"56","1"])
        st,hashes,fingerprints,decision=recompute(work,"kem-30",p)
        assert fingerprints==fp
        save(work/"timing-review.json",dict(status="PASS",statistics=st,
            raw_sha256=hashes,decision=decision,publication_pending=True))
        decisions[p]=decision
        print("POLAR MINSUM FULL TIMING",p,decision,
              {s:{m:100*(1-st["wall"]["candidate"]["end_to_end"][m]/
                             st["wall"][s]["end_to_end"][m])
                  for m in ("mean_us","median_us")} for s in ("reference","current")},flush=True)
        if decision=="PROMOTE":
            T.build(p,"parent")
            assert verify(T,p,"parent")==fp
            decoder(p,"parent")
            kat(T,p,"parent")
    T.frozen()
    save(T.lane/"cohort-completed.json",dict(status="PASS",decisions=decisions,
        publication_pending=True))


if __name__=="__main__":
    {"setup":setup,"cohort":cohort}[sys.argv[1]]()
