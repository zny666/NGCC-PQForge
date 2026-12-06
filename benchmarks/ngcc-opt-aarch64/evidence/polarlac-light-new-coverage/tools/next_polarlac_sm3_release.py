"""KEM-specific audit, actual-main build, immutable publication and prior HOLD."""
from next_pair import H,R,PY,budget,run,save,sha
from next_polarlac_sm3_trial import TRIAL,PARAMETER,symmetric_check
from next_polarlac_whole_trial import verify
from next_polarlac_whole_resume import kat
import next_polarlac_report as report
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
    # Freeze explicit adaptations of the audited hash new-coverage contract.
    # KEM has three operations, one 100-record KAT, and no hash repeat argument.
    source=inspect.getsource(old.audit)
    changes={
        ',"56","256"]))':',"56"]))',
        'assert len(files)==2 and kat_records(files)==4100':'assert len(files)==1 and kat_records(files)==100',
        'generated_kat_records=4100':'generated_kat_records=100'}
    for before,after in changes.items():
        assert source.count(before)==1,(before,source.count(before))
        source=source.replace(before,after)
    path=t.lane/"independent-kem-audit.py";path.write_text(source)
    scope=dict(vars(old));scope.update(recompute=report.recompute,kat_records=report.kat_records)
    exec(compile(source,str(path),"exec"),scope)
    scope["audit"](t,p)
    target=t.lane/p/"coverage-acceptance"
    acceptance=json.loads((target/"acceptance.json").read_text())
    acceptance["kem_audit_adaptations"]=changes
    acceptance["kem_audit_sha256"]=sha(path)
    acceptance["independent_recompute_sha256"]=sha(H/"next_polarlac_report.py")
    save(target/"acceptance.json",acceptance)


def main_verify(t,p,side):
    fp=verify(t,p,side)
    symmetric_check(t,p,side)
    return fp


def release():
    t=TRIAL;p=PARAMETER;work=t.lane/p;t.frozen()
    assert json.loads((t.lane/"cohort-completed.json").read_text())["decisions"][p]=="PROMOTE"
    audit(t,p)
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        overlay=R/"vendor/ngcc-opt-aarch64/kem-30"
        assert not overlay.exists()
        shutil.copytree(t.lane/"candidate/project/vendor/ngcc-opt-aarch64/kem-30",overlay)
        save(t.lane/"source-staged.json",dict(status="PASS",parameters=[p]))
    corrected.verify=main_verify;corrected.kat=kat
    corrected.gate(t,p)
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
        previous=table.read_bytes();rows=list(csv.DictReader(io.StringIO(previous.decode())))
        assert not any(r["candidate_id"]=="kem-30" for r in rows)
        old.WORKFLOW=report.WORKFLOW;old.validate=report.validate
        dest,accepted=old.package(t,p)
        for side in ("candidate","parent","main"):
            old.text_copy(work/("symmetric-"+side+".json"),dest/side/"symmetric.json")
            for path in (work/("api-records-"+side)).iterdir():
                old.text_copy(path,dest/side/"api-records"/path.name)
        for name in ("native-symmetric.json","native-sanitized.log","native-sanitized.command.json","native-sanitized.exit.json","allocation.log","allocation.command.json","allocation.exit.json"):
            old.text_copy(work/name,dest/"native-symmetric"/name)
        for helper in (Path(__file__),H/"next_polarlac_sm3_trial.py",H/"next_polarlac_whole_trial.py",H/"next_polarlac_whole_resume.py",H/"next_polarlac_report.py",H/"next_polarlac_hold_archive.py",t.lane/"independent-kem-audit.py",t.lane/"kem_api_check.py",t.lane/"test_sm3.py",t.lane/"test_drng.py",t.lane/"test_native.c",t.lane/"test_alloc.c",H/"next_polarlac_whole_screen.py",H/"next_polarlac_whole_micro.c",H/"next_coverage_resume.py"):
            old.text_copy(helper,dest/"tools"/helper.name)
        prior=R/"benchmarks/ngcc-opt-aarch64/evidence/polarlaclight-whole-ntt-hold"
        for rel,value in json.loads((prior/"manifest.json").read_text()).items():assert sha(prior/rel)==value
        shutil.copytree(prior,dest/"previous/whole-ntt-hold")
        nested=dest/"previous/whole-ntt-hold/manifest.json";nested.rename(nested.with_name("source-manifest.json"))
        w=accepted["statistics"]["wall"]
        gain={m:100*(1-w["candidate"]["end_to_end"][m]/w["reference"]["end_to_end"][m]) for m in ("mean_us","median_us")}
        (dest/"README.md").write_text(f"""# POLARLAC-Light 优化与验证证据

整段 AArch64 NTT/INTT 将短层融合在寄存器中；SM3 四路汇编复用 XOF 前缀并批量生成 DRNG 输出。
有符号 16 位变换代表元、提交 KEM 接口和随机数状态更新保持精确一致。
完整 KEM（KeyGen＋Encaps＋Decaps）的均值降低 {gain['mean_us']:.2f}%，中位数降低 {gain['median_us']:.2f}%。
参考、冻结当前、候选各 90 个样本，三批轮换顺序，当前对照等于参考模块。
30 条完整 API/随机数状态记录、646 项篡改检查、25 项 NULL/长度错误检查、12,292 次变换检查、SM3/XOF/DRNG 差分与 ABI 验证通过。
100 条生成 KAT 与参考逐字节一致；父级和实际仓库重建与编译依赖核对通过。
SM3 辅助代码另通过 ASan/UBSan 与实际标量/向量入口计数测试、两次 XOF 分配失败测试；汇编本体未插桩，未宣称官方向量核对。
NTT-only HOLD 的全部源码和测量保存在 previous/whole-ntt-hold；本机测量收益限于该参数和测试负载。
""")
        save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f.name!="manifest.json"})
        report.validate(dest)
        name=next(m["name"] for m in json.loads((R/"metadata/ngcc/candidates.json").read_text())["candidates"] if m["id"]=="kem-30")
        additions=[]
        for op in ("keygen","encaps","decaps","end_to_end"):
            values=w["candidate"][op]
            additions.append(dict(category="kem",candidate_id="kem-30",algorithm=name,parameter=p,
                backend="AArch64_Assembly",api="reference",operation=op,
                **{k:str(v) if k=="samples" else f"{v:.6f}" for k,v in values.items()}))
        stream=io.StringIO();csv.DictWriter(stream,fieldnames=rows[0].keys(),lineterminator="\n").writerows(additions)
        assert previous.endswith(b"\n");table.write_bytes(previous+stream.getvalue().encode())
        entry=R/"benchmarks/ngcc-opt-aarch64/README.md"
        entry.write_text(entry.read_text()+"\n[POLARLAC-Light 整段 NTT 与 SM3 优化验证证据](evidence/polarlac-light-new-coverage/README.md)。\n")
        save(t.lane/"released.json",dict(status="PASS",parameters=[p],added_rows=4,
            previous_table_sha256=hashlib.sha256(previous).hexdigest(),table_sha256=sha(table),
            actual_main_verified=True,prior_hold_preserved=True))
    print("POLARLAC SM3 WHOLE RELEASED",gain,flush=True)


if __name__=="__main__":release()
