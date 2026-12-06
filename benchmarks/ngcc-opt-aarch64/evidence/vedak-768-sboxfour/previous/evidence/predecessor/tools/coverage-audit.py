"""Independent sample/dependency audit, actual main closure, and append-only CSV."""
import csv
import fcntl
import importlib.util
import io
import json
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
from next_pair import H,R,C,PY,budget,save,sha
from next_zc_coverage import Coverage,selected,verify
from next_hash_trial_verify import kat
from next_hash_direct_acceptance_resume import dependencies,kat_records
from next_coverage_report import recompute,validate,WORKFLOW

BASE=Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202")
CLEAN=BASE.parent/"bundled-delivery-clean-20261202"


class MainTrial(Coverage):
    def module(self,p,side):
        if side=="main":
            return self.lane/"main"/p/"build/modules"/self.identity/"lib"/("lib"+p+".so")
        return super().module(p,side)


def text_copy(source,dest):
    source,dest=Path(source),Path(dest)
    assert source.suffix not in (".so",".dylib",".a",".o",".pyc")
    dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(source,dest)


def receipt(trial,p,side):
    return json.loads((trial.lane/side/p/"build"/(trial.identity+".build.json")).read_text())


def closure(trial,p,side,target):
    base=trial.lane/side/p
    rec=receipt(trial,p,side)
    assert rec["build_exit"]==0 and rec["modules"][0]["sha256"]==sha(trial.module(p,side))
    for rel,value in rec["inputs_sha256"].items():
        assert sha(Path(rec["source_snapshot"])/rel)==value
    return dependencies(target,"dependencies-"+side,
        (base/"build"/(trial.identity+".build.log")).read_text().splitlines(),base/"work"/trial.identity)


def audit(trial,p):
    trial.frozen()
    work=trial.lane/p
    target=work/"coverage-acceptance"
    target.mkdir()
    statistics_,hashes,fingerprints,decision=recompute(work,trial.identity,p)
    review=json.loads((work/"timing-review.json").read_text())
    assert decision==review["decision"]
    assert hashes==review["raw_sha256"]
    for side in ("reference","current","candidate"):
        for batch in range(3):
            tag=f"formal-{side}-{batch}"
            assert json.loads((work/(tag+".exit.json")).read_text())["exit"]==0
            assert json.loads((work/(tag+".command.json")).read_text())["argv"]==list(map(str,[
                trial.lane/"timing-runner","speed-cpu",trial.module(p,side),"30",work/(tag+".json"),"56","256"]))
    assert json.loads((work/"api-candidate.json").read_text())["libraries"]["current"]==sha(trial.module(p,"current"))
    closures={s:closure(trial,p,s,target) for s in ("candidate","parent") if decision=="PROMOTE" or s=="candidate"}
    original=json.loads((BASE/"ngcc-build/build.json").read_text())
    entry=next(c for c in original["candidates"] if c["id"]==trial.identity)
    assert entry["build_exit"]==0
    manifest=json.loads((BASE/"modules/modules.json").read_text())
    relative=str(trial.module(p,"reference").relative_to(BASE/"modules"))
    matching=[r for r in manifest["modules"] if r["path"]==relative and r["id"]==trial.identity]
    assert len(matching)==1 and matching[0]["sha256"]==sha(trial.module(p,"reference"))
    assert sha(CLEAN/"vendor/ngcc"/relative)==matching[0]["sha256"]
    lines=[line for line in Path(entry["log"]).read_text().splitlines() if "-Isrc/"+p+" " in line]
    closures["reference"]=dependencies(target,"dependencies-reference",lines,CLEAN/"vendor/ngcc"/trial.identity)
    candidate=receipt(trial,p,"candidate")
    for a,b in (("cflags","compile_flags"),("cxxflags","cxxflags")):
        x=shlex.split(original[a].replace(str(CLEAN),"<PROJECT>"))
        y=shlex.split(candidate[b].replace(str(trial.lane/"candidate/project"),"<PROJECT>"))
        if a=="cflags":
            y.remove("-march=armv8.4-a+crypto+sha3")
        assert sorted(x)==sorted(y)
    kat_hashes=None
    for side in ("reference","current","candidate","parent") if decision=="PROMOTE" else ("reference","current","candidate"):
        files=list((work/("kat-"+side)).glob("KAT_*.txt"))
        assert len(files)==2 and kat_records(files)==4100
        values={f.name:sha(f) for f in files}
        if kat_hashes is None:
            kat_hashes=values
        assert values==kat_hashes
    save(target/"acceptance.json",dict(status="PASS",decision=decision,
        statistics=statistics_,raw_sha256=hashes,fingerprints=fingerprints,
        closure_sha256=closures,current_equals_reference=False,reference_flags_equal=True,
        kat_sha256=kat_hashes,generated_kat_records=4100,
        baseline_module_record=matching[0],baseline_manifest_sha256=sha(BASE/"modules/modules.json"),
        baseline_build_sha256=sha(BASE/"ngcc-build/build.json"),publication_pending=True))
    print("COVERAGE INDEPENDENT AUDIT PASS",p,decision,flush=True)


def main_build(trial,p):
    sys.path.insert(0,str(R/"tools"))
    spec=importlib.util.spec_from_file_location("coverage_main_arm",R/"tools/arm_optimization.py")
    arm=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(arm)
    arm.subprocess.check_output=lambda argv,**kw:budget.run(argv,check=True,stdout=subprocess.PIPE,**kw).stdout
    base=trial.lane/"main"/p
    arm.build(trial.identity,[p],base/"work",base/"build",jobs=1)
    assert verify(trial,p,"main")==json.loads((trial.lane/p/"coverage-acceptance/acceptance.json").read_text())["fingerprints"]
    kat(trial,p,"main")
    target=trial.lane/p/"coverage-acceptance"
    main_closure=closure(trial,p,"main",target)
    accepted=receipt(trial,p,"candidate")
    actual=receipt(trial,p,"main")
    assert accepted["inputs_sha256"]==actual["inputs_sha256"]
    def normalized(closure_,root,snapshot):
        result={}
        for path,value in closure_.items():
            path=Path(path)
            for base,label in ((R/"vendor/ngcc","<REFERENCE>"),
                               (Path(snapshot),"<SNAPSHOT>"),(root,"<PROJECT>")):
                if path.is_relative_to(base):
                    key=label+"/"+str(path.relative_to(base))
                    break
            else:
                key=str(path)
            assert key not in result or result[key]==value
            result[key]=value
        return result
    record=json.loads((target/"acceptance.json").read_text())
    assert normalized(record["closure_sha256"]["candidate"],trial.lane/"candidate/project",accepted["source_snapshot"])==normalized(
        main_closure,R,actual["source_snapshot"])
    for key in ("compile_flags","cxxflags","assembly_flags"):
        assert accepted[key].replace(str(trial.lane/"candidate/project"),"<PROJECT>")==actual[key].replace(str(R),"<PROJECT>")
    record["closure_sha256"]["main"]=main_closure
    record["actual_main_verified"]=True
    save(target/"acceptance.json",record)
    print("COVERAGE ACTUAL MAIN PASS",p,flush=True)


def package(trial,p):
    work=trial.lane/p
    accepted=json.loads((work/"coverage-acceptance/acceptance.json").read_text())
    dest=R/"benchmarks/ngcc-opt-aarch64/evidence"/(p.lower()+"-new-coverage")
    assert not dest.exists()
    dest.mkdir()
    text_copy(work/"coverage-acceptance/acceptance.json",dest/"acceptance.json")
    text_copy(trial.lane/"previous-table-rows.json",dest/"previous/table-rows.json")
    text_copy(trial.lane/"frozen-inputs.json",dest/"frozen-inputs.json")
    text_copy(trial.lane/"runner-freeze.json",dest/"runner-freeze.json")
    for path in (trial.lane/"prior-overlay").rglob("*"):
        if path.is_file():
            text_copy(path,dest/"previous/overlay"/path.relative_to(trial.lane/"prior-overlay"))
    for side in ("candidate","parent","main"):
        base=trial.lane/side/p
        rec=receipt(trial,p,side)
        text_copy(base/"build"/(trial.identity+".build.json"),dest/side/"build.json")
        text_copy(base/"build"/(trial.identity+".build.log"),dest/side/"build.log")
        for rel in rec["inputs_sha256"]:
            text_copy(Path(rec["source_snapshot"])/rel,dest/side/"source"/rel)
        for name,filename in (("api","api"),("oracle","oracle"),("runner-abi","runner-abi")):
            text_copy(work/(name+"-"+side+".json"),dest/side/(filename+".json"))
    for side,closure_ in accepted["closure_sha256"].items():
        for path in closure_:
            text_copy(Path(path),dest/"compiled-closure"/side/path.lstrip("/"))
    for tag in accepted["raw_sha256"]:
        text_copy(work/(tag+".json"),dest/"raw"/(tag+".json"))
        for suffix in (".command.json",".exit.json",".log"):
            text_copy(work/(tag+suffix),dest/"runner-replay"/(tag+suffix))
    for side in ("reference","current","candidate","parent","main"):
        for path in (work/("kat-"+side)).glob("KAT_*.txt"):
            text_copy(path,dest/"generated-kat"/side/path.name)
    for file in ("modules/modules.json","ngcc-build/build.json"):
        text_copy(BASE/file,dest/"reference"/Path(file).name)
    for path in (H/"next_coverage_release.py",H/"next_coverage_report.py",H/"next_zc_coverage.py",
                 H/"next_pair.py",H/"next_small_hash_trial.py",H/"next_hash_trial_verify.py",
                 H.parent/"breadth-r05/parent_hash_api.py",H.parent/"breadth-r05/parent_zc_oracle.py"):
        text_copy(path,dest/"tools"/path.name)
    publication=dict(workflow=WORKFLOW,state="RELEASED",decision="PROMOTE",
        candidate_id=trial.identity,parameter=p,statistics=accepted["statistics"],
        comparison_scope="参考实现→当前优化实现（同批测量；此前无汇编覆盖）",
        current_control="Frozen current is the exact reference module.",
        actual_main_verified=True,samples_per_side=90,native_limit=4)
    save(dest/"publication.json",publication)
    save(dest/"parent-review.json",dict(status="PASS",decision="PROMOTE",
        statistics=accepted["statistics"],raw_sha256=accepted["raw_sha256"]))
    w=accepted["statistics"]["wall"]
    reduction={metric:100*(1-w["candidate"]["end_to_end"][metric]/w["reference"]["end_to_end"][metric])
               for metric in ("mean_us","median_us")}
    (dest/"README.md").write_text(f"""# {p} 优化与验证证据

采用 AArch64 汇编置换，保留提交版本的接口、常量、填充与输出逻辑。
56 字节完整 Hash API 测量中，平均耗时降低 {reduction['mean_us']:.2f}%，中位数降低 {reduction['median_us']:.2f}%。
参考、当前对照与候选各 90 个样本，分三批轮换测量顺序；当前对照是冻结的参考模块。
完整 API 边界、独立整数模型、ABI、生成 KAT、父级重建及实际仓库构建验证通过。
原始测量、编译依赖和验证记录保存在本目录；性能收益限于本机与该测量负载。
""")
    save(dest/"manifest.json",{str(path.relative_to(dest)):sha(path) for path in dest.rglob("*")
                              if path.is_file() and path.name!="manifest.json"})
    validate(dest)
    return dest,accepted


def release(group):
    original=selected(group)
    trial=MainTrial(original.identity,original.parameters,original.lane,original.runner_lane,__file__)
    cohort=json.loads((trial.lane/"cohort-completed.json").read_text())
    assert cohort["status"]=="PASS" and all(v=="PROMOTE" for v in cohort["decisions"].values())
    for p in trial.parameters:
        audit(trial,p)
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        overlay=R/"vendor/ngcc-opt-aarch64"/trial.identity
        prior=trial.lane/"prior-overlay"
        if prior.exists():
            assert {str(p.relative_to(overlay)):sha(p) for p in overlay.rglob("*") if p.is_file()}=={
                str(p.relative_to(prior)):sha(p) for p in prior.rglob("*") if p.is_file()}
        else:
            assert not overlay.exists()
        shutil.copytree(trial.lane/"candidate/project/vendor/ngcc-opt-aarch64"/trial.identity,
                        overlay,dirs_exist_ok=True)
        save(trial.lane/"source-staged.json",dict(status="PASS",parameters=trial.parameters))
    for p in trial.parameters:
        main_build(trial,p)
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
        original_bytes=table.read_bytes()
        rows=list(csv.DictReader(io.StringIO(original_bytes.decode())))
        assert not any(r["candidate_id"]==trial.identity and r["parameter"] in trial.parameters for r in rows)
        meta=json.loads((R/"metadata/ngcc/candidates.json").read_text())["candidates"]
        name=next(m["name"] for m in meta if m["id"]==trial.identity)
        additions=[]
        for p in trial.parameters:
            dest,accepted=package(trial,p)
            for op in ("hash","end_to_end"):
                values=accepted["statistics"]["wall"]["candidate"][op]
                additions.append(dict(category="hash",candidate_id=trial.identity,algorithm=name,
                    parameter=p,backend="AArch64_Assembly",api="reference",operation=op,
                    **{k:(str(v) if k=="samples" else f"{v:.6f}") for k,v in values.items()}))
        stream=io.StringIO()
        writer=csv.DictWriter(stream,fieldnames=rows[0].keys(),lineterminator="\n")
        writer.writerows(additions)
        assert original_bytes.endswith(b"\n")
        table.write_bytes(original_bytes+stream.getvalue().encode())
        save(trial.lane/"released.json",dict(status="PASS",parameters=trial.parameters,
            previous_table_sha256=__import__("hashlib").sha256(original_bytes).hexdigest(),
            table_sha256=sha(table),added_rows=len(additions)))
    print("COVERAGE RELEASED",group,trial.parameters,flush=True)


if __name__=="__main__":
    release(sys.argv[1])
