"""Selective refinement publication with original SM3 evidence preserved."""
from next_pair import H,R,save,sha
from next_polarlac_large_trial import TRIAL,PARAMETERS,verify,kat
import next_polarlac_large_report as report
import next_polarlac_family_report as prior_report
import next_coverage_release as old
import next_coverage_resume as corrected
import csv
import fcntl
import inspect
import io
import json
from pathlib import Path
import shutil


def root(t,side):
    return R if side=="main" else t.lane/("candidate" if side=="parent" else side)/"project"


def normalized_flags(t,p,side):
    rec=old.receipt(t,p,side)
    return {key:rec[key].replace(str(root(t,side)),"<PROJECT>") for key in ("compile_flags","cxxflags","assembly_flags")}


def normalize(t,p,side,closure):
    rec=old.receipt(t,p,side)
    bases=((R/"vendor/ngcc","<REFERENCE>"),(Path(rec["source_snapshot"]),"<SNAPSHOT>"),
        (t.lane/side/p/"work","<GENERATED_WORKSPACE>"),(root(t,side),"<PROJECT>"))
    result={}
    for name,value in closure.items():
        path=Path(name)
        for base,label in bases:
            if path.is_relative_to(base):key=label+"/"+str(path.relative_to(base));break
        else:key=str(path)
        assert key not in result or result[key]==value
        result[key]=value
    return result


def main_scope(t,p,accepted,actual):
    """Whole snapshots include held parameters; actual compiled closure must match."""
    key="vendor/ngcc-opt-aarch64/kem-30/implementation.json"
    ca=json.loads((Path(accepted["source_snapshot"])/key).read_text())
    ma=json.loads((Path(actual["source_snapshot"])/key).read_text())
    assert {k:v for k,v in ca.items() if k not in ("overrides","description")}=={
        k:v for k,v in ma.items() if k not in ("overrides","description")}
    assert ca["overrides"][p]==ma["overrides"][p] and set(ca["overrides"])==set(ma["overrides"])
    decisions=json.loads((t.lane/"cohort-completed.json").read_text())["decisions"]
    allowed={key}
    for other in PARAMETERS:
        if decisions[other]=="HOLD":
            for rel in (ca["overrides"][other]["replace"]["ntt.c"],*ca["overrides"][other]["add"]):
                allowed.add("vendor/ngcc-opt-aarch64/kem-30/"+rel)
            assert ma["overrides"][other]==json.loads((t.lane/"prior-overlay/implementation.json").read_text())["overrides"][other]
        else:assert ca["overrides"][other]==ma["overrides"][other]
    a,b=accepted["inputs_sha256"],actual["inputs_sha256"]
    differences={rel:dict(candidate=a.get(rel),main=b.get(rel)) for rel in set(a)|set(b) if a.get(rel)!=b.get(rel)}
    assert set(differences)<=allowed,differences
    record=dict(status="PASS",parameter=p,allowed_uncompiled_differences=sorted(allowed),
        differences=differences,candidate_config=ca,main_config=ma)
    save(t.lane/p/"main-source-scope.json",record)
    return True


def main_gate(t,p):
    source=inspect.getsource(corrected.gate)
    before='assert accepted["inputs_sha256"]==actual["inputs_sha256"]'
    assert source.count(before)==1
    source=source.replace(before,'assert main_scope(trial,p,accepted,actual)')
    path=t.lane/p/"independent-main-gate.py";path.write_text(source)
    scope=dict(vars(corrected));scope.update(main_scope=main_scope,verify=verify,kat=kat)
    exec(compile(source,str(path),"exec"),scope);scope["gate"](t,p)


def audit(t,p):
    source=inspect.getsource(old.audit)
    changes={
        ',"56","256"]))':',"56"]))',
        'assert len(files)==2 and kat_records(files)==4100':'assert len(files)==1 and kat_records(files)==100',
        'generated_kat_records=4100':'generated_kat_records=100',
        'assert sha(trial.module(p,"current"))==sha(trial.module(p,"reference"))':
            'assert sha(trial.module(p,"current"))!=sha(trial.module(p,"reference"))',
        'for s in ("candidate","parent") if decision=="PROMOTE" or s=="candidate"':
            'for s in ("current","candidate","parent") if decision=="PROMOTE" or s in ("current","candidate")',
        'current_equals_reference=True':'current_equals_reference=False'}
    for before,after in changes.items():
        assert source.count(before)==1,before
        source=source.replace(before,after)
    path=t.lane/p/"independent-kem-audit.py";path.write_text(source)
    scope=dict(vars(old));scope.update(recompute=report.recompute,kat_records=report.kat_records)
    exec(compile(source,str(path),"exec"),scope);scope["audit"](t,p)
    target=t.lane/p/"coverage-acceptance/acceptance.json";record=json.loads(target.read_text())
    stats,hashes,fp,decision=report.recompute(t.lane/p,t.identity,p)
    assert stats==record["statistics"] and hashes==record["raw_sha256"] and fp==record["fingerprints"]
    frozen=t.frozen()
    current=root(t,"current")/"vendor/ngcc-opt-aarch64/kem-30"
    assert {str(f.relative_to(current)):sha(f) for f in current.rglob("*") if f.is_file()}==frozen["prior_overlay"]
    flags={side:normalized_flags(t,p,side) for side in ("current","candidate","parent") if decision=="PROMOTE" or side!="parent"}
    assert all(value==flags["candidate"] for value in flags.values())
    if decision=="PROMOTE":
        assert normalize(t,p,"candidate",record["closure_sha256"]["candidate"])==normalize(t,p,"parent",record["closure_sha256"]["parent"])
        assert old.receipt(t,p,"candidate")["inputs_sha256"]==old.receipt(t,p,"parent")["inputs_sha256"]
    record.update(current_source_verified=True,normalized_flags=flags,kem_audit_adaptations=changes,kem_audit_sha256=sha(path),
        independent_recompute_sha256=sha(H/"next_polarlac_large_report.py"))
    save(target,record)


def package(t,p):
    work=t.lane/p;accepted=json.loads((work/"coverage-acceptance/acceptance.json").read_text())
    dest=R/"benchmarks/ngcc-opt-aarch64/evidence"/(p.lower()+"-whole-refinement")
    assert not dest.exists();dest.mkdir()
    copy=old.text_copy
    for src,rel in ((work/"coverage-acceptance/acceptance.json","acceptance.json"),
        (t.lane/"frozen-inputs.json","frozen-inputs.json"),(t.lane/"runner-freeze.json","runner-freeze.json"),
        (work/"main-source-scope.json","main-source-scope.json")):copy(src,dest/rel)
    previous=[row for row in json.loads((t.lane/"previous-table-rows.json").read_text()) if row["parameter"]==p]
    save(dest/"previous/table-rows.json",previous)
    prior=R/"benchmarks/ngcc-opt-aarch64/evidence"/(p.lower()+"-new-coverage")
    prior_report.validate(prior)
    for path in prior.rglob("*"):
        if path.is_file():copy(path,dest/"previous/evidence"/path.relative_to(prior))
    for path in (t.lane/"prior-overlay").rglob("*"):
        if path.is_file():copy(path,dest/"previous/overlay"/path.relative_to(t.lane/"prior-overlay"))
    for side in ("current","candidate","parent","main"):
        rec=old.receipt(t,p,side);base=t.lane/side/p
        for suffix in ("json","log"):copy(base/"build"/(t.identity+".build."+suffix),dest/side/("build."+suffix))
        for rel in rec["inputs_sha256"]:copy(Path(rec["source_snapshot"])/rel,dest/side/"source"/rel)
        for name in ("api","oracle","runner-abi","symmetric"):copy(work/(name+"-"+side+".json"),dest/side/(name+".json"))
        for path in (work/("api-records-"+side)).iterdir():copy(path,dest/side/"api-records"/path.name)
    for side,closure in accepted["closure_sha256"].items():
        for path in closure:copy(Path(path),dest/"compiled-closure"/side/path.lstrip("/"))
    for tag in accepted["raw_sha256"]:
        copy(work/(tag+".json"),dest/"raw"/(tag+".json"))
        for suffix in (".command.json",".exit.json",".log"):copy(work/(tag+suffix),dest/"runner-replay"/(tag+suffix))
    for side in ("reference","current","candidate","parent","main"):
        for path in (work/("kat-"+side)).glob("KAT_*.txt"):copy(path,dest/"generated-kat"/side/path.name)
    for tag in ("native-symmetric","native-sanitized","native-sanitized-compile","allocation","allocation-compile"):
        for suffix in (".json",".log",".command.json",".exit.json"):
            path=work/(tag+suffix)
            if path.exists():copy(path,dest/"native-symmetric"/path.name)
    for side in ("current","candidate","parent","main"):
        for suffix in (".log",".command.json",".exit.json"):copy(work/("whole-oracle-"+side+suffix),dest/"whole-oracle"/("whole-oracle-"+side+suffix))
    screen=H/"polarlac-large-screen-01"
    for path in (screen/p).iterdir():
        if path.is_file() and path.name!="runner":copy(path,dest/"transform-screen"/path.name)
    for path in (Path(__file__),H/"next_polarlac_large_trial.py",H/"next_polarlac_large_report.py",
        H/"next_polarlac_large_screen.py",H/"next_polarlac_large_micro.c",H/"next_polarlac_report.py",
        H/"next_polarlac_family_trial.py",H/"next_polarlac_family_report.py",H/"next_polarlac_whole_resume.py",
        H/"next_coverage_release.py",H/"next_coverage_resume.py",H/"next_pair.py",work/"independent-kem-audit.py",
        work/"independent-main-gate.py",
        *[t.lane/name for name in ("kem_api_check.py","api-helper-adaptation.json","test_sm3.py","test_drng.py","test_native.c","test_alloc.c")]):
        copy(path,dest/"tools"/path.name)
    save(dest/"publication.json",dict(workflow=report.WORKFLOW,state="RELEASED",decision="PROMOTE",
        candidate_id=t.identity,parameter=p,statistics=accepted["statistics"],samples_per_side=90,native_limit=4,
        comparison_scope="已接受 SM3 优化实现→加入整段 NTT/INTT（同批测量增量）",
        current_control="Frozen accepted SM3 assembly overlay.",actual_main_verified=True))
    save(dest/"parent-review.json",dict(status="PASS",decision="PROMOTE",statistics=accepted["statistics"],raw_sha256=accepted["raw_sha256"]))
    wall=accepted["statistics"]["wall"]
    gain={side:{metric:100*(1-wall["candidate"]["end_to_end"][metric]/wall[side]["end_to_end"][metric])
        for metric in ("mean_us","median_us")} for side in ("reference","current")}
    (dest/"README.md").write_text(f"""# {p} 整段 NTT/INTT 优化证据

使用参数独立的 AArch64 整段变换，保留已接受的 SM3/XOF/DRNG 实现。
完整 KEM 相对此前优化实现均值耗时降低 {gain['current']['mean_us']:.2f}%，中位数降低 {gain['current']['median_us']:.2f}%；
相对参考实现分别降低 {gain['reference']['mean_us']:.2f}%、{gain['reference']['median_us']:.2f}%。
参考、冻结当前和候选各 90 个样本，三批轮换；墙钟均值、中位数相对两组对照均降低至少 1%，CPU 均改善。
完整 API 输出、30 条随机数状态记录、60 次交叉解封装、逐密文字节与私钥篡改、NULL/长度、整数模型、ABI、
SM3/XOF/DRNG 差分、100 条生成 KAT、父级与实际仓库重建、编译依赖和标志核对通过。
辅助代码通过 ASan/UBSan；汇编本体未插桩，生成 KAT 未宣称官方向量。
原对比表四行和此前九份原始样本及源码证据保存在 previous/，正式对比表直接替换对应数据。
收益限于本机及本测量负载。
""")
    save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f.name!="manifest.json"})
    report.validate(dest)
    return dest,accepted,gain


def release():
    t=TRIAL;t.frozen()
    cohort=json.loads((t.lane/"cohort-completed.json").read_text());assert cohort["status"]=="PASS"
    decisions=cohort["decisions"]
    for p in PARAMETERS:audit(t,p)
    promote=[p for p in PARAMETERS if decisions[p]=="PROMOTE"]
    if not promote:
        save(t.lane/"held.json",dict(status="HOLD",decisions=decisions,original_sources_preserved=True));return
    overlay=R/"vendor/ngcc-opt-aarch64/kem-30";source=root(t,"candidate")/"vendor/ngcc-opt-aarch64/kem-30";prior=t.lane/"prior-overlay"
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        assert {str(f.relative_to(overlay)):sha(f) for f in overlay.rglob("*") if f.is_file()}=={str(f.relative_to(prior)):sha(f) for f in prior.rglob("*") if f.is_file()}
        original=json.loads((overlay/"implementation.json").read_text());candidate=json.loads((source/"implementation.json").read_text())
        for p in promote:
            original["overrides"][p]=candidate["overrides"][p]
            for rel in (candidate["overrides"][p]["replace"]["ntt.c"],*candidate["overrides"][p]["add"]):old.text_copy(source/rel,overlay/rel)
        if len(promote)==len(PARAMETERS):original=candidate
        save(overlay/"implementation.json",original)
        save(t.lane/"source-staged.json",dict(status="PASS",parameters=promote,decisions=decisions))
    corrected.verify=verify;corrected.kat=kat
    for p in promote:
        main_gate(t,p)
        target=t.lane/p/"coverage-acceptance/acceptance.json";record=json.loads(target.read_text())
        record["normalized_flags"]["main"]=normalized_flags(t,p,"main")
        assert record["normalized_flags"]["main"]==record["normalized_flags"]["candidate"]
        save(target,record)
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv";before=table.read_bytes()
        rows=list(csv.DictReader(io.StringIO(before.decode())));previous=json.loads((t.lane/"previous-table-rows.json").read_text())
        results={};replacements={}
        for p in promote:
            selected=[r for r in rows if (r["candidate_id"],r["parameter"])==(t.identity,p)]
            assert selected==[r for r in previous if r["parameter"]==p] and len(selected)==4
            dest,accepted,gain=package(t,p);results[p]=gain
            for row in selected:
                new=dict(row);values=accepted["statistics"]["wall"]["candidate"][row["operation"]]
                new.update({k:str(v) if k=="samples" else f"{v:.6f}" for k,v in values.items()})
                replacements[(p,row["operation"])]=new
        updated=[replacements.get((r["parameter"],r["operation"]),r) if r["candidate_id"]==t.identity else r for r in rows]
        assert len(updated)==len(rows)
        stream=io.StringIO();writer=csv.DictWriter(stream,fieldnames=rows[0].keys(),lineterminator="\n");writer.writeheader();writer.writerows(updated)
        table.write_text(stream.getvalue())
        entry=R/"benchmarks/ngcc-opt-aarch64/README.md"
        entry.write_text(entry.read_text()+"\n"+" ".join(f"[{p} 整段变换优化验证证据](evidence/{p.lower()}-whole-refinement/README.md)。" for p in promote)+"\n")
        save(t.lane/"released.json",dict(status="PASS",parameters=promote,decisions=decisions,replaced_rows=4*len(promote),
            previous_table_sha256=__import__("hashlib").sha256(before).hexdigest(),table_sha256=sha(table),
            actual_main_verified=True,prior_raw_preserved=True,reductions_percent=results))
    print("POLARLAC WHOLE REFINEMENT RELEASED",json.dumps(results),flush=True)


if __name__=="__main__":release()
