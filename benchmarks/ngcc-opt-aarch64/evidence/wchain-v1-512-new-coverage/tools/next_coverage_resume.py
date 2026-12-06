"""Resume completed release gates; normalize generated API workspace paths."""
import csv
import fcntl
import io
import json
from pathlib import Path
import shutil
import sys
from next_pair import H,R,budget,save,sha
import next_coverage_release as original
from next_zc_coverage import selected,verify
from next_hash_trial_verify import kat
from next_coverage_report import validate


def normalized(closure,trial,p,side):
    root=R if side=="main" else trial.lane/"candidate/project"
    rec=original.receipt(trial,p,side)
    bases=((R/"vendor/ngcc","<REFERENCE>"),
           (Path(rec["source_snapshot"]),"<SNAPSHOT>"),
           (trial.lane/side/p/"work","<GENERATED_WORKSPACE>"),
           (root,"<PROJECT>"))
    result={}
    for name,value in closure.items():
        path=Path(name)
        for base,label in bases:
            if path.is_relative_to(base):
                key=label+"/"+str(path.relative_to(base))
                break
        else:
            key=str(path)
        assert key not in result or result[key]==value
        result[key]=value
    return result


def gate(trial,p,probe=False):
    target=trial.lane/p/"coverage-acceptance"
    record=json.loads((target/"acceptance.json").read_text())
    base=trial.lane/"main"/p
    if not (base/"build"/(trial.identity+".build.json")).is_file():
        sys.path.insert(0,str(R/"tools"))
        import importlib.util
        import subprocess
        spec=importlib.util.spec_from_file_location("resumed_main_arm",R/"tools/arm_optimization.py")
        arm=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(arm)
        arm.subprocess.check_output=lambda argv,**kw:budget.run(argv,check=True,stdout=subprocess.PIPE,**kw).stdout
        arm.build(trial.identity,[p],base/"work",base/"build",jobs=1)
        assert verify(trial,p,"main")==record["fingerprints"]
        kat(trial,p,"main")
    else:
        for tag in ("api-main","oracle-main","runner-abi-main"):
            result=json.loads((trial.lane/p/(tag+".json")).read_text())
            assert result["status"]=="PASS"
        assert json.loads((trial.lane/p/"runner-abi-main.json").read_text())["fingerprints"]==record["fingerprints"]
        assert {f.name:sha(f) for f in (trial.lane/p/"kat-main").glob("KAT_*.txt")}==record["kat_sha256"]
    main_closure=original.closure(trial,p,"main",target)
    a=normalized(record["closure_sha256"]["candidate"],trial,p,"candidate")
    b=normalized(main_closure,trial,p,"main")
    if probe:
        print(json.dumps({"candidate_only":sorted(set(a)-set(b)),
                          "main_only":sorted(set(b)-set(a)),
                          "content_differences":[k for k in set(a)&set(b) if a[k]!=b[k]]},indent=2))
        return
    assert a==b
    accepted=original.receipt(trial,p,"candidate")
    actual=original.receipt(trial,p,"main")
    assert accepted["inputs_sha256"]==actual["inputs_sha256"]
    for key in ("compile_flags","cxxflags","assembly_flags"):
        assert accepted[key].replace(str(trial.lane/"candidate/project"),"<PROJECT>")==actual[key].replace(str(R),"<PROJECT>")
    record["closure_sha256"]["main"]=main_closure
    record["actual_main_verified"]=True
    record["generated_api_paths_normalized"]=True
    record["resume_helper_sha256"]=sha(__file__)
    record["original_release_helper_sha256"]=sha(H/"next_coverage_release.py")
    save(target/"acceptance.json",record)
    print("RESUMED COVERAGE ACTUAL MAIN PASS",p,flush=True)


def release(group):
    frozen=selected(group)
    trial=original.MainTrial(frozen.identity,frozen.parameters,frozen.lane,frozen.runner_lane,__file__)
    work=trial.lane/"publication-recovery-01"
    work.mkdir()
    shutil.copy2(H/"next_coverage_release.py",work/"original-release-helper.py")
    save(work/"original-failure.json",{
        "assertion":"Generated work/api dependency paths were compared literally across independent build directories.",
        "original_helper_sha256":sha(H/"next_coverage_release.py"),
        "source_staged":json.loads((trial.lane/"source-staged.json").read_text()),
        "table_publication_started":False})
    trial.frozen()
    root=R/"vendor/ngcc-opt-aarch64"/trial.identity
    staged=trial.lane/"candidate/project/vendor/ngcc-opt-aarch64"/trial.identity
    assert {str(p.relative_to(root)):sha(p) for p in root.rglob("*") if p.is_file()}=={
        str(p.relative_to(staged)):sha(p) for p in staged.rglob("*") if p.is_file()}
    for p in trial.parameters:
        gate(trial,p)
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
        old=table.read_bytes()
        rows=list(csv.DictReader(io.StringIO(old.decode())))
        assert not any(r["candidate_id"]==trial.identity and r["parameter"] in trial.parameters for r in rows)
        meta=json.loads((R/"metadata/ngcc/candidates.json").read_text())["candidates"]
        name=next(m["name"] for m in meta if m["id"]==trial.identity)
        additions=[]
        for p in trial.parameters:
            dest,accepted=original.package(trial,p)
            original.text_copy(Path(__file__),dest/"tools/next_coverage_resume.py")
            for path in work.iterdir():
                original.text_copy(path,dest/"publication-recovery"/path.name)
            save(dest/"manifest.json",{str(path.relative_to(dest)):sha(path) for path in dest.rglob("*")
                                      if path.is_file() and path.name!="manifest.json"})
            validate(dest)
            for op in ("hash","end_to_end"):
                stats=accepted["statistics"]["wall"]["candidate"][op]
                additions.append(dict(category="hash",candidate_id=trial.identity,algorithm=name,
                    parameter=p,backend="AArch64_Assembly",api="reference",operation=op,
                    **{k:(str(v) if k=="samples" else f"{v:.6f}") for k,v in stats.items()}))
        stream=io.StringIO()
        writer=csv.DictWriter(stream,fieldnames=rows[0].keys(),lineterminator="\n")
        writer.writerows(additions)
        assert old.endswith(b"\n")
        table.write_bytes(old+stream.getvalue().encode())
        save(trial.lane/"released.json",dict(status="PASS",parameters=trial.parameters,
            table_sha256=sha(table),added_rows=len(additions),original_failure_preserved=True))
    save(work/"summary.json",{"status":"PASS","parameters":trial.parameters,"original_failure_preserved":True})
    print("RESUMED COVERAGE RELEASED",group,flush=True)


if __name__=="__main__":
    if sys.argv[1]=="probe":
        t=selected(sys.argv[2])
        trial=original.MainTrial(t.identity,t.parameters,t.lane,t.runner_lane,__file__)
        gate(trial,trial.parameters[0],True)
    else:
        release(sys.argv[1])
