"""Independent C Hash shared-source acceptance, actual-main and row replacement."""
from next_pair import H,R,PY,budget,save,sha
from next_chash_fused_trial import TRIAL,PARAMETERS,extra
from next_chash_model import digest
from next_hash_trial_verify import verify
from next_small_hash_trial import HashTrial
import next_coverage_release as old
import next_coverage_resume as corrected
import next_chash_report as report
import csv
import fcntl
import importlib.util
import io
import json
import math
import shutil
from pathlib import Path


class MainTrial(HashTrial):
    def module(self,p,side):
        if side=="main":return self.lane/"main"/p/"build/modules"/self.identity/"lib"/("lib"+p+".so")
        return super().module(p,side)


def audit(t,p,module):
    module.audit(t,p)
    path=t.lane/p/"coverage-acceptance/acceptance.json";accepted=json.loads(path.read_text())
    review=json.loads((t.lane/p/"timing-review.json").read_text())
    for clock in ("wall","cpu"):
        for side in ("reference","current"):
            for metric in ("mean","median"):
                stats=accepted["statistics"][clock]
                reduction=100*(1-stats["candidate"]["end_to_end"][metric+"_us"]/stats[side]["end_to_end"][metric+"_us"])
                assert math.isclose(reduction,review["statistics"][clock]["reductions_percent"][side][metric+"_ns"],abs_tol=1e-10)
    accepted["closure_sha256"]["current"]=old.closure(t,p,"current",path.parent)
    for key in ("compile_flags","cxxflags","assembly_flags"):
        current=old.receipt(t,p,"current")[key].replace(str(t.lane/"current/project"),"<PROJECT>")
        candidate=old.receipt(t,p,"candidate")[key].replace(str(t.lane/"candidate/project"),"<PROJECT>")
        assert current==candidate
    accepted["reference_flags_equal"]=True
    accepted["current_control"]="Actual frozen pre-refinement AArch64 module."
    save(path,accepted)


def main_verify(t,p,side):
    width=int(p.split("_")[-1])
    result=verify(t,p,lambda msg,bits:digest(msg,bits,width),width,736,side=side)
    extra(t,p,side)
    return result


def package(t,p):
    work=t.lane/p;accepted=json.loads((work/"coverage-acceptance/acceptance.json").read_text())
    dest=R/"benchmarks/ngcc-opt-aarch64/evidence"/(p.lower()+"-fused-lookup");dest.mkdir()
    copy=old.text_copy
    copy(work/"coverage-acceptance/acceptance.json",dest/"acceptance.json")
    copy(t.lane/"frozen-inputs.json",dest/"frozen-inputs.json")
    copy(t.lane/"runner-freeze.json",dest/"runner-freeze.json")
    previous=[r for r in json.loads((t.lane/"previous-table-rows.json").read_text()) if r["parameter"]==p]
    (dest/"previous").mkdir()
    save(dest/"previous/table-rows.json",previous)
    shutil.copytree(work/"prior-preserved",dest/"previous/evidence")
    for tag in accepted["raw_sha256"]:
        copy(work/(tag+".json"),dest/"raw"/(tag+".json"))
        for suffix in (".command.json",".exit.json",".log"):copy(work/(tag+suffix),dest/"runner-replay"/(tag+suffix))
    for side in ("current","candidate","parent","main"):
        base=t.lane/side/p;rec=old.receipt(t,p,side)
        copy(base/"build"/(t.identity+".build.json"),dest/side/"build.json")
        copy(base/"build"/(t.identity+".build.log"),dest/side/"build.log")
        copy(work/("api-"+side+".json"),dest/side/"api.json")
        if side!="current":copy(work/("xof-kernel-"+side+".json"),dest/side/"xof-kernel.json")
        for rel in rec["inputs_sha256"]:copy(Path(rec["source_snapshot"])/rel,dest/side/"source"/rel)
    for side,closure in accepted["closure_sha256"].items():
        for name in closure:copy(Path(name),dest/"compiled-closure"/side/name.lstrip("/"))
    for side in ("reference","current","candidate","parent","main"):
        for f in (work/("kat-"+side)).glob("KAT_*.txt"):copy(f,dest/"generated-kat"/side/f.name)
    for name in ("modules/modules.json","ngcc-build/build.json"):copy(old.BASE/name,dest/"reference"/Path(name).name)
    for name in ("next_chash_release.py","next_chash_report.py","next_chash_fused_trial.py",
                 "next_chash_fused_screen.py","next_chash_model.py","next_chash_prior.py",
                 "next_hash_trial_verify.py","next_hash_tail_prior_archive.py","next_coverage_release.py",
                 "next_coverage_resume.py","next_small_hash_trial.py","next_pair.py",
                 "next_hash_direct_report_evidence.py","next_coverage_report.py"):
        copy(H/name,dest/"tools"/name)
    copy(t.lane/"chash-coverage-audit.py",dest/"tools/chash-coverage-audit.py")
    copy(H/"next_chash_resume.py",dest/"tools/next_chash_resume.py")
    copy(t.lane/"resume-helper-freeze.json",dest/"resume-helper-freeze.json")
    for f in (t.lane/"directory-resume-01").iterdir():
        copy(f,dest/"coordinator-recovery"/f.name)
    for f in (H/"chash-fused-screen-01").iterdir():
        if f.suffix in (".json",".S",".c",".log"):copy(f,dest/"direct-screen"/f.name)
    stats=accepted["statistics"]
    publication=dict(workflow=report.WORKFLOW,state="RELEASED",decision="PROMOTE",candidate_id=t.identity,
        parameter=p,statistics=stats,comparison_scope="参考实现→当前优化实现（同批测量）",
        incremental_scope="冻结此前汇编实现→融合查表与固定常量实现",actual_main_verified=True,native_limit=4)
    save(dest/"publication.json",publication)
    save(dest/"parent-review.json",dict(status="PASS",decision="PROMOTE",statistics=stats,raw_sha256=accepted["raw_sha256"]))
    gains={m:100*(1-stats["wall"]["candidate"]["end_to_end"][m]/stats["wall"]["current"]["end_to_end"][m]) for m in ("mean_us","median_us")}
    (dest/"README.md").write_text(f"""# {p} 固定常量与融合查表优化

每行常量异或并入第二次 S-box 查表，28 轮固定常量预展开为只读表。
完整 Hash API 相对冻结此前优化版本均值降低 {gains['mean_us']:.2f}%，中位数降低 {gains['median_us']:.2f}%。
参考、当前和候选各 90 个样本，分三批轮换，每个样本重复 256 次完整调用。
独立 nibble 模型、位填充与计数器模型、完整 API、页尾、重叠、RNG、ABI、
XOF、生成 KAT、父级与实际仓库重建、编译依赖闭包核对通过。
旧对比行和六份对应测量保存在 previous；压缩筛选记录保存在 direct-screen。
该性能收益对应本机的 56 字节测量负载。
""")
    save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f!=dest/"manifest.json"})
    report.validate(dest)
    return accepted


def release():
    t=MainTrial(TRIAL.identity,TRIAL.parameters,TRIAL.lane,TRIAL.runner_lane,__file__);t.frozen()
    cohort=json.loads((t.lane/"cohort-completed.json").read_text())
    assert all(cohort["decisions"][p]=="PROMOTE" for p in PARAMETERS),"Shared source requires both parameters to pass."
    source=(H/"next_coverage_release.py").read_text()
    check='assert sha(trial.module(p,"current"))==sha(trial.module(p,"reference"))'
    assert source.count(check)==1
    source=source.replace(check,'assert json.loads((work/"api-candidate.json").read_text())["libraries"]["current"]==sha(trial.module(p,"current"))')
    source=source.replace("current_equals_reference=True","current_equals_reference=False")
    adapted=t.lane/"chash-coverage-audit.py";adapted.write_text(source)
    spec=importlib.util.spec_from_file_location("chash_adapted_audit",adapted)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.recompute=report.recompute
    for p in PARAMETERS:
        api=json.loads((t.lane/p/"api-candidate.json").read_text())
        api["derived_from"]="api-candidate.json"
        api["derived_from_sha256"]=sha(t.lane/p/"api-candidate.json")
        save(t.lane/p/"api-current.json",api)
        audit(t,p,module)
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        overlay=R/"vendor/ngcc-opt-aarch64/hash-03";current=t.lane/"current/project/vendor/ngcc-opt-aarch64/hash-03"
        assert {str(f.relative_to(overlay)):sha(f) for f in overlay.rglob("*") if f.is_file()}=={
            str(f.relative_to(current)):sha(f) for f in current.rglob("*") if f.is_file()}
        shutil.copytree(t.lane/"candidate/project/vendor/ngcc-opt-aarch64/hash-03",overlay,dirs_exist_ok=True)
        save(t.lane/"source-staged.json",dict(status="PASS",parameters=PARAMETERS))
    corrected.verify=main_verify
    for p in PARAMETERS:corrected.gate(t,p)
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv";old_bytes=table.read_bytes();rows=list(csv.DictReader(io.StringIO(old_bytes.decode())))
        prior=json.loads((t.lane/"previous-table-rows.json").read_text())
        assert [r for r in rows if r["candidate_id"]==t.identity and r["parameter"] in PARAMETERS]==prior
        for p in PARAMETERS:
            accepted=package(t,p)
            for row in rows:
                if row["candidate_id"]==t.identity and row["parameter"]==p:
                    stats=accepted["statistics"]["wall"]["candidate"][row["operation"]]
                    for key,value in stats.items():row[key]=str(value) if key=="samples" else f"{value:.6f}"
        stream=io.StringIO();writer=csv.DictWriter(stream,fieldnames=rows[0].keys(),lineterminator="\n")
        writer.writeheader();writer.writerows(rows);table.write_text(stream.getvalue())
        save(t.lane/"released.json",dict(status="PASS",parameters=PARAMETERS,replaced_rows=4,table_sha256=sha(table)))
    print("CHASH FUSED RELEASED",flush=True)


if __name__=="__main__":release()
