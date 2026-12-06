"""Frozen current SM3 controls versus parameter-specific whole NTT refinement."""
from next_pair import H,R,C,PY,budget,run,save,sha
from next_small_hash_trial import HashTrial
from next_coverage_release import MainTrial
from next_polarlac_family_trial import TRIAL as PRIOR, verify as api_verify, native_checks
from next_polarlac_whole_resume import kat
from next_hash_trial_verify import prepare
import next_polarlac_large_screen as screen
import next_polarlac_report as original_report
import csv
import ctypes as CT
import fcntl
import inspect
import json
from pathlib import Path
import shutil
import sys

PARAMETERS=tuple(screen.PARAMS)


class Refinement(MainTrial):
    def module(self,p,side):
        # Refinement compares to an actual assembly current-control build.
        return HashTrial.module(self,p,side) if side=="current" else super().module(p,side)


TRIAL=Refinement("kem-30",PARAMETERS,C/"polarlac-large-whole-r94",PRIOR.runner_lane,__file__)


def kernel(p):
    return "pqf_"+p.lower().replace("-","_")


def setup():
    t=TRIAL
    assert json.loads((PRIOR.lane/"released.json").read_text())["status"]=="PASS"
    assert json.loads((H/"polarlac-large-screen-01/summary.json").read_text())["status"]=="PASS"
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        t.lane.mkdir()
        base=R/"vendor/ngcc-opt-aarch64/kem-30"
        for side in ("current","candidate"):
            root=t.lane/side/"project";root.mkdir(parents=True)
            for folder in ("tools","metadata"):
                shutil.copytree(R/folder,root/folder,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
            (root/"vendor").mkdir();(root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
            overlay=root/"vendor/ngcc-opt-aarch64/kem-30";overlay.parent.mkdir()
            shutil.copytree(base,overlay)
        shutil.copytree(base,t.lane/"prior-overlay")
        overlay=t.lane/"candidate/project/vendor/ngcc-opt-aarch64/kem-30"
        config=json.loads((overlay/"implementation.json").read_text())
        for p in PARAMETERS:
            n,q,qi,minimum=screen.PARAMS[p]
            source=screen.REF/p/"ntt.c";text=source.read_text()
            start=text.index("void mq_poly_ntt(")
            marker="\nstatic void base_mul(" if p in ("POLARLAC-512","POLARLAC-512-Star") else "\nvoid base_mul("
            end=text.index(marker,start)
            name=kernel(p)
            body=f"""#if RL_KEM_N != {n} || RL_KEM_Q != {q} || QINV != {qi}
#error "Whole transform parameter mismatch"
#endif
extern void {name}_ntt(int16_t *);
extern void {name}_intt(int16_t *);
void mq_poly_ntt(int16_t *a) {{ {name}_ntt(a); }}
void mq_poly_intt(int16_t *a) {{ {name}_intt(a); }}
"""
            glue=overlay/"glue"/p/"ntt.c";glue.write_text(text[:start]+body+text[end:])
            asm=overlay/"asm"/(p.lower()+"-whole.S")
            staged=H/"polarlac-large-screen-01"/p/"whole.S"
            assert staged.read_text()==screen.assembly(p)
            asm.write_text(staged.read_text().replace("pqf_polarlac_ntt",name+"_ntt").replace("pqf_polarlac_intt",name+"_intt"))
            config["overrides"][p]["replace"]["ntt.c"]=str(glue.relative_to(overlay))
            config["overrides"][p]["add"]=[str(asm.relative_to(overlay))]
        config["description"]+=" Parameter-specific whole signed-int16 NTT/INTT for 256, 512 and 512-Star."
        save(overlay/"implementation.json",config)
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv";shutil.copy2(table,t.lane/"previous-comparison.csv")
        rows=[r for r in csv.DictReader(table.open()) if r["candidate_id"]=="kem-30" and r["parameter"] in PARAMETERS]
        assert len(rows)==12;save(t.lane/"previous-table-rows.json",rows)
        for name in ("timing-runner","runner-freeze.json","kem_api_check.py","api-helper-adaptation.json","test_sm3.py","test_drng.py","test_native.c","test_alloc.c"):
            shutil.copy2(PRIOR.lane/name,t.lane/name)
        helpers=[Path(__file__),H/"next_pair.py",H/"next_small_hash_trial.py",H/"next_coverage_release.py",
            H/"next_polarlac_family_trial.py",H/"next_polarlac_large_screen.py",H/"next_polarlac_large_micro.c",
            H/"next_polarlac_report.py",H/"next_polarlac_whole_resume.py",H/"next_hash_trial_verify.py",
            *[t.lane/name for name in ("kem_api_check.py","test_sm3.py","test_drng.py","test_native.c","test_alloc.c")]]
        save(t.lane/"frozen-inputs.json",dict(identity=t.identity,parameters=PARAMETERS,
            reference_receipt=sha(R/"vendor/ngcc/upstream.json"),
            sources={str(p.relative_to(t.lane)):sha(p) for side in ("current","candidate")
                for p in (t.lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
            helpers={str(p):sha(p) for p in helpers},
            baseline_libraries={p:sha(t.module(p,"reference")) for p in PARAMETERS},
            prior_overlay={str(p.relative_to(base)):sha(p) for p in base.rglob("*") if p.is_file()},
            current_control="Frozen accepted SM3 assembly overlay, rebuilt independently per parameter.",
            previous_release_sha256=sha(PRIOR.lane/"released.json"),publication_pending=True))
    print("LARGE POLARLAC REFINEMENT STAGED",PARAMETERS,flush=True)


def verify(t,p,side):
    fp=api_verify(t,p,side);work=t.lane/p
    # Replace generic unchanged-NTT receipt with the actual independent integer oracle.
    run(work,"whole-oracle-"+side,[work/"transform-runner",t.module(p,"reference"),"check",t.module(p,side)])
    oracle=json.loads((work/("whole-oracle-"+side+".log")).read_text())
    n=screen.PARAMS[p][0]
    assert oracle["status"]=="PASS" and oracle["checks"]==16*(512+n)+4
    assert oracle["basis_per_direction"]==n
    save(work/("oracle-"+side+".json"),oracle)
    with budget.slot():
        d=CT.CDLL(str(t.module(p,side)))
        abi=CT.CDLL(str(t.lane/"abi.dylib")).pqf_check_abi
        abi.argtypes=[CT.c_void_p]*9;abi.restype=CT.c_int
        for name in ("mq_poly_ntt","mq_poly_intt",kernel(p)+"_ntt",kernel(p)+"_intt") if side!="current" else ("mq_poly_ntt","mq_poly_intt"):
            a=(CT.c_int16*n)(*range(n))
            assert abi(CT.cast(getattr(d,name),CT.c_void_p),a,*([None]*7))==0
    receipt=work/("runner-abi-"+side+".json");record=json.loads(receipt.read_text())
    record.update(whole_transform_abi=True,whole_transform_integer_checks=oracle["checks"])
    save(receipt,record)
    return fp


def recompute(directory,identity,parameter):
    source=inspect.getsource(original_report.recompute)
    a='if side=="candidate" else "Reference_Implementation"'
    b='if side!="reference" else "Reference_Implementation"'
    assert source.count(a)==1;source=source.replace(a,b)
    a='result[clock]["installed"]=result[clock]["reference"]'
    b='result[clock]["installed"]=result[clock]["current"]'
    assert source.count(a)==1;source=source.replace(a,b)
    scope=dict(vars(original_report));exec(compile(source,"refinement-independent-statistics.py","exec"),scope)
    return scope["recompute"](directory,identity,parameter)


def cohort():
    t=TRIAL;t.frozen();prepare(t);decisions={}
    for p in PARAMETERS:
        work=t.lane/p;work.mkdir();n,q,qi,minimum=screen.PARAMS[p];g,scale,_,_=screen.roots(p)
        run(work,"transform-compile",["clang","-O2","-std=gnu11","-fwrapv",f"-DN={n}",f"-DQ={q}",
            f"-DQINV={qi}",f"-DMINLEN={minimum}",f"-DGENERATOR={g}",f"-DROOTFACTOR={65536%q}",f"-DSCALE={scale}",
            H/"next_polarlac_large_micro.c",H/"polarlac-large-screen-01"/p/"whole.S","-o",work/"transform-runner"])
        for side in ("current","candidate"):t.build(p,side)
        fp=verify(t,p,"current");assert verify(t,p,"candidate")==fp
        native_checks(t,p)
        for side in ("reference","current","candidate"):kat(t,p,side)
        for batch,order in enumerate((("reference","current","candidate"),("candidate","reference","current"),("current","candidate","reference"))):
            for side in order:
                tag=f"formal-{side}-{batch}"
                run(work,tag,[t.lane/"timing-runner","speed-cpu",t.module(p,side),"30",work/(tag+".json"),"56"])
        result,hashes,fingerprints,decision=recompute(work,t.identity,p);assert fingerprints==fp
        save(work/"timing-review.json",dict(status="PASS",statistics=result,raw_sha256=hashes,decision=decision,publication_pending=True))
        decisions[p]=decision
        print("LARGE POLARLAC FULL KEM",p,decision,json.dumps({side:{metric:100*(1-result["wall"]["candidate"]["end_to_end"][metric]/result["wall"][side]["end_to_end"][metric])
            for metric in ("mean_us","median_us")} for side in ("reference","current")}),flush=True)
        if decision=="PROMOTE":
            t.build(p,"parent");assert verify(t,p,"parent")==fp;kat(t,p,"parent")
        save(work/"parameter-completed.json",dict(status="PASS",decision=decision,publication_pending=True))
    t.frozen();save(t.lane/"cohort-completed.json",dict(status="PASS",decisions=decisions,publication_pending=True))
    print("LARGE POLARLAC COHORT FINISHED",decisions,flush=True)


if __name__=="__main__":
    if sys.argv[1]=="setup":setup()
    else:assert sys.argv[1]=="cohort";cohort()
