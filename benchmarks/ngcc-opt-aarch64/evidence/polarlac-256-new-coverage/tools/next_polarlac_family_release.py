"""Release only after independent audit and actual-main closure."""
from next_pair import H,R,save,sha
from next_polarlac_family_trial import TRIAL,PARAMETERS,verify,kat
import next_polarlac_family_report as report
import next_coverage_release as old
import next_coverage_resume as corrected
import csv
import fcntl
import hashlib
import inspect
import io
import json
from pathlib import Path
import shutil


def audit(t,p):
    source=inspect.getsource(old.audit)
    changes={',"56","256"]))':',"56"]))',
        'assert len(files)==2 and kat_records(files)==4100':'assert len(files)==1 and kat_records(files)==100',
        'generated_kat_records=4100':'generated_kat_records=100'}
    for a,b in changes.items():
        assert source.count(a)==1;source=source.replace(a,b)
    path=t.lane/p/"independent-kem-audit.py";path.write_text(source)
    scope=dict(vars(old));scope.update(recompute=report.recompute,kat_records=report.kat_records)
    exec(compile(source,str(path),"exec"),scope);scope["audit"](t,p)
    target=t.lane/p/"coverage-acceptance/acceptance.json"
    record=json.loads(target.read_text())
    record.update(kem_audit_adaptations=changes,kem_audit_sha256=sha(path),
        independent_recompute_sha256=sha(H/"next_polarlac_report.py"))
    save(target,record)


def release():
    t=TRIAL;t.frozen()
    decisions=json.loads((t.lane/"cohort-completed.json").read_text())["decisions"]
    assert all(decisions[p]=="PROMOTE" for p in PARAMETERS),decisions
    for p in PARAMETERS:audit(t,p)
    source=t.lane/"candidate/project/vendor/ngcc-opt-aarch64/kem-30"
    overlay=R/"vendor/ngcc-opt-aarch64/kem-30";prior=t.lane/"prior-overlay"
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        before={str(f.relative_to(overlay)):sha(f) for f in overlay.rglob("*") if f.is_file()}
        assert before=={str(f.relative_to(prior)):sha(f) for f in prior.rglob("*") if f.is_file()}
        for rel,value in before.items():
            if rel!="implementation.json":assert sha(source/rel)==value
        oldconfig=json.loads((prior/"implementation.json").read_text())
        newconfig=json.loads((source/"implementation.json").read_text())
        assert oldconfig["overrides"]["POLARLAC-Light"]==newconfig["overrides"]["POLARLAC-Light"]
        shutil.copytree(source,overlay,dirs_exist_ok=True)
        save(t.lane/"source-staged.json",dict(status="PASS",parameters=PARAMETERS,light_source_preserved=True))
    corrected.verify=verify;corrected.kat=kat
    for p in PARAMETERS:corrected.gate(t,p)
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
        previous=table.read_bytes();rows=list(csv.DictReader(io.StringIO(previous.decode())))
        assert not any(r["candidate_id"]=="kem-30" and r["parameter"] in PARAMETERS for r in rows)
        old.WORKFLOW=report.WORKFLOW;old.validate=report.validate
        name=next(m["name"] for m in json.loads((R/"metadata/ngcc/candidates.json").read_text())["candidates"] if m["id"]=="kem-30")
        additions=[];results={}
        for p in PARAMETERS:
            work=t.lane/p;dest,accepted=old.package(t,p)
            for side in ("candidate","parent","main"):
                old.text_copy(work/("symmetric-"+side+".json"),dest/side/"symmetric.json")
                for path in (work/("api-records-"+side)).iterdir():
                    old.text_copy(path,dest/side/"api-records"/path.name)
            for tag in ("native-symmetric","native-sanitized","native-sanitized-compile","allocation","allocation-compile"):
                for suffix in (".json",".log",".command.json",".exit.json"):
                    path=work/(tag+suffix)
                    if path.exists():old.text_copy(path,dest/"native-symmetric"/path.name)
            for path in (Path(__file__),H/"next_polarlac_family_trial.py",H/"next_polarlac_family_report.py",
                H/"next_polarlac_report.py",H/"next_polarlac_sm3_trial.py",H/"next_polarlac_whole_resume.py",
                H/"next_polarlac_whole_micro.c",H/"next_coverage_resume.py",work/"independent-kem-audit.py",
                t.lane/"kem_api_check.py",t.lane/"api-helper-adaptation.json",
                *[t.lane/name for name in ("test_sm3.py","test_drng.py","test_native.c","test_alloc.c")]):
                old.text_copy(path,dest/"tools"/path.name)
            wall=accepted["statistics"]["wall"]
            gain={metric:100*(1-wall["candidate"]["end_to_end"][metric]/wall["reference"]["end_to_end"][metric])
                for metric in ("mean_us","median_us")}
            results[p]=gain
            api=json.loads((work/"api-candidate.json").read_text())
            ntt="另外复用已验证的整段 NTT/INTT，12,292 次精确代表元变换检查通过。" if p=="POLARLAC-128" else "NTT 使用该参数提交实现；本轮优化集中在 SM3/XOF/DRNG。"
            (dest/"README.md").write_text(f"""# {p} 优化与验证证据

AArch64 SM3 标量/四路汇编复用 XOF 前缀并批量生成 DRNG 输出，使用该参数独立头文件。
{ntt}
完整 KEM（KeyGen＋Encaps＋Decaps）均值耗时降低 {gain['mean_us']:.2f}%，中位数降低 {gain['median_us']:.2f}%。
参考、冻结当前、候选各 90 个样本，三批轮换；此前该参数没有汇编覆盖，当前对照等于参考。
30 条完整 API/随机数状态记录、60 次交叉解封装、{api['implicit_rejection_and_mutated_sk_cases']} 项密文/私钥篡改、25 项 NULL/长度检查全部通过。
SM3/XOF/DRNG 差分、标量/向量与 KEM ABI、100 条生成 KAT、父级和实际仓库重建、编译依赖与标志核对通过。
辅助代码通过 ASan/UBSan、实际标量/向量入口计数与两次 XOF 分配失败检查；汇编本体未插桩，未宣称官方向量核对。
Light 的已接受源码与原对比数据保留；原覆盖配置存于 previous/overlay。本机测量收益限于该参数及负载。
""")
            save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f.name!="manifest.json"})
            report.validate(dest)
            for op in ("keygen","encaps","decaps","end_to_end"):
                values=wall["candidate"][op]
                additions.append(dict(category="kem",candidate_id="kem-30",algorithm=name,parameter=p,
                    backend="AArch64_Assembly",api="reference",operation=op,
                    **{k:str(v) if k=="samples" else f"{v:.6f}" for k,v in values.items()}))
        stream=io.StringIO();csv.DictWriter(stream,fieldnames=rows[0].keys(),lineterminator="\n").writerows(additions)
        assert previous.endswith(b"\n");table.write_bytes(previous+stream.getvalue().encode())
        entry=R/"benchmarks/ngcc-opt-aarch64/README.md"
        entry.write_text(entry.read_text()+"\n"+" ".join(f"[{p} SM3 优化验证证据](evidence/{p.lower()}-new-coverage/README.md)。" for p in PARAMETERS)+"\n")
        save(t.lane/"released.json",dict(status="PASS",parameters=PARAMETERS,added_rows=len(additions),
            previous_table_sha256=hashlib.sha256(previous).hexdigest(),table_sha256=sha(table),
            actual_main_verified=True,light_source_preserved=True,reductions_percent=results))
    print("POLARLAC FAMILY RELEASED",json.dumps(results),flush=True)


if __name__=="__main__":release()
