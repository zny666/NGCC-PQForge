"""Independent V2 acceptance, main closure, evidence and fixed table release."""
from next_pair import H,R,PY,budget,run,save,sha
from next_wchain_v2_trial import TRIAL,PARAMETER,kernel_check,digest
from next_hash_trial_verify import verify
import next_coverage_release as old
import next_coverage_resume as corrected
import csv
import fcntl
import hashlib
import io
import json
from pathlib import Path
import shutil


def records(t,p,side):
    work=t.lane/p;api=json.loads((work/("api-"+side+".json")).read_text())
    assert api["status"]=="PASS" and side in api["api_abi_verified"]
    assert api["libraries"][side]==sha(t.module(p,side))
    save(work/("oracle-"+side+".json"),dict(status="PASS",integer_records=api["integer_records"],
        source_receipt_sha256=sha(work/("api-"+side+".json")),scope="Independent V2 integer complete bitstream digest."))
    save(work/("runner-abi-"+side+".json"),dict(status="PASS",fingerprints=api["runner_fingerprints"],
        api_abi=True,source_receipt_sha256=sha(work/("api-"+side+".json"))))
    basis=json.loads((work/("loaded-basis-"+side+".json")).read_text())
    assert basis["status"]=="PASS" and basis["basis_bits"]==3456 and basis["checks"]==6913


def main_verify(t,p,side):
    kernel_check(t,side)
    result=verify(t,p,digest,1024,2304,side=side)
    records(t,p,side)
    return result


def release():
    t=TRIAL;p=PARAMETER;work=t.lane/p;t.frozen()
    assert json.loads((t.lane/"cohort-completed.json").read_text())["decisions"][p]=="PROMOTE"
    for side in ("candidate","parent"):records(t,p,side)
    old.audit(t,p)
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        overlay=R/"vendor/ngcc-opt-aarch64/hash-34";prior=t.lane/"prior-overlay"
        assert {str(f.relative_to(overlay)):sha(f) for f in overlay.rglob("*") if f.is_file()}=={
            str(f.relative_to(prior)):sha(f) for f in prior.rglob("*") if f.is_file()}
        shutil.copytree(t.lane/"candidate/project/vendor/ngcc-opt-aarch64/hash-34",overlay,dirs_exist_ok=True)
        save(t.lane/"source-staged.json",dict(status="PASS",parameters=[p]))
    corrected.verify=main_verify;corrected.gate(t,p)
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv";previous=table.read_bytes()
        rows=list(csv.DictReader(io.StringIO(previous.decode())))
        assert not any(r["candidate_id"]==t.identity and r["parameter"]==p for r in rows)
        dest,accepted=old.package(t,p)
        for helper in (Path(__file__),H/"next_wchain_v2_trial.py",H/"next_wchain_v2_model.py",
                       H/"next_wchain_v2_neon_screen.py",H/"next_wchain_micro.c",H/"next_coverage_resume.py",
                       H.parent/"breadth-r05/parent_wchain_oracle.py"):
            old.text_copy(helper,dest/"tools"/helper.name)
        for side in ("candidate","parent","main"):
            old.text_copy(work/("loaded-basis-"+side+".json"),dest/side/"loaded-basis.json")
        for f in (H/"wchain-v2-neon-screen-01").iterdir():
            if f.suffix in (".json",".S",".c",".log"):old.text_copy(f,dest/"direct-screen"/f.name)
        w=accepted["statistics"]["wall"]
        gains={m:100*(1-w["candidate"]["end_to_end"][m]/w["reference"]["end_to_end"][m])
               for m in ("mean_us","median_us")}
        (dest/"README.md").write_text(f"""# WChain-V2-1024 优化与验证证据

24 轮压缩将左右两组 64 位字配对放入 NEON 向量，融合消息递推与轮注入。
保留提交版本的 Hash API、位填充、sigma、链状态与最终输出。

56 字节完整 Hash API 平均耗时降低 {gains['mean_us']:.2f}%，中位数降低 {gains['median_us']:.2f}%。
参考、冻结当前与候选各 90 个样本，分三批轮换，每个样本重复 256 次完整调用。
此前 V2 无汇编覆盖，当前对照是冻结的原参考模块。
完整位流整数模型、页尾边界、重叠、RNG、ABI、生成 KAT、父级与实际仓库重建通过。
候选、父级、实际仓库各完成 3,456 个基向量的已加载消息压缩验证及 ABI 检查。
此前 V1 覆盖保存在 previous/overlay，压缩函数独立筛选记录保存在 direct-screen。
性能收益对应本机该测量负载；汇编本体未进行 sanitizer 插桩。
""")
        save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f.name!="manifest.json"})
        old.validate(dest)
        name=next(m["name"] for m in json.loads((R/"metadata/ngcc/candidates.json").read_text())["candidates"] if m["id"]==t.identity)
        additions=[]
        for op in ("hash","end_to_end"):
            stats=accepted["statistics"]["wall"]["candidate"][op]
            additions.append(dict(category="hash",candidate_id=t.identity,algorithm=name,parameter=p,
                backend="AArch64_Assembly",api="reference",operation=op,
                **{k:str(v) if k=="samples" else f"{v:.6f}" for k,v in stats.items()}))
        stream=io.StringIO();csv.DictWriter(stream,fieldnames=rows[0].keys(),lineterminator="\n").writerows(additions)
        assert previous.endswith(b"\n");table.write_bytes(previous+stream.getvalue().encode())
        entry=R/"benchmarks/ngcc-opt-aarch64/README.md"
        entry.write_text(entry.read_text()+"\n[WChain-V2-1024 压缩优化与验证证据](evidence/wchain-v2-1024-new-coverage/README.md)。\n")
        save(t.lane/"released.json",dict(status="PASS",parameters=[p],added_rows=2,
            previous_table_sha256=hashlib.sha256(previous).hexdigest(),table_sha256=sha(table),actual_main_verified=True))
    print("WCHAIN V2 RELEASED",json.dumps(gains),flush=True)


if __name__=="__main__":release()
