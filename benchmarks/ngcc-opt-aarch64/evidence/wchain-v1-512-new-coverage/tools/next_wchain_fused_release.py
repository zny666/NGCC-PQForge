"""Independent raw audit, actual-main gate, sealed WChain compression release."""
from next_pair import H,R,PY,budget,run,save,sha
from next_wchain_fused_trial import TRIAL,PARAMETER,digest
from next_hash_trial_verify import verify as api_verify
import next_coverage_release as old
import next_coverage_resume as corrected
import csv
import fcntl
import hashlib
import io
import json
from pathlib import Path
import shutil


def records(trial,p,side):
    work=trial.lane/p
    api=json.loads((work/("api-"+side+".json")).read_text())
    assert api["status"]=="PASS" and side in api["api_abi_verified"]
    assert api["libraries"][side]==sha(trial.module(p,side))
    save(work/("oracle-"+side+".json"),dict(status="PASS",
        integer_records=api["integer_records"],source_receipt="api-"+side+".json",
        source_receipt_sha256=sha(work/("api-"+side+".json")),
        library_sha256=api["libraries"][side],scope="Independent complete WChain bitstream digests."))
    save(work/("runner-abi-"+side+".json"),dict(status="PASS",
        fingerprints=api["runner_fingerprints"],api_abi=True,
        source_receipt="api-"+side+".json",source_receipt_sha256=sha(work/("api-"+side+".json"))))
    run(work,"loaded-basis-"+side,[PY,"-B",H/"next_wchain_loaded_checks.py",
                                 trial.module(p,side),work/("loaded-basis-"+side+".json")])
    basis=json.loads((work/("loaded-basis-"+side+".json")).read_text())
    assert basis["checks"]==3524 and basis["basis_bits"]==1728


def main_verify(trial,p,side):
    result=api_verify(trial,p,digest,512,1152,side=side)
    records(trial,p,side)
    return result


def release():
    frozen=TRIAL
    trial=old.MainTrial(frozen.identity,frozen.parameters,frozen.lane,frozen.runner_lane,__file__)
    p=PARAMETER;work=trial.lane/p
    assert json.loads((trial.lane/"cohort-completed.json").read_text())["decisions"][p]=="PROMOTE"
    trial.frozen()
    for side in ("candidate","parent"):
        records(trial,p,side)
    old.audit(trial,p)
    accepted=json.loads((work/"coverage-acceptance/acceptance.json").read_text())
    assert accepted["fingerprints"]==json.loads((work/"api-candidate.json").read_text())["runner_fingerprints"]
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        overlay=R/"vendor/ngcc-opt-aarch64/hash-34"
        assert not overlay.exists()
        shutil.copytree(trial.lane/"candidate/project/vendor/ngcc-opt-aarch64/hash-34",overlay)
        save(trial.lane/"source-staged.json",dict(status="PASS",parameters=[p]))
    corrected.verify=main_verify
    corrected.gate(trial,p)
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
        previous=table.read_bytes();rows=list(csv.DictReader(io.StringIO(previous.decode())))
        assert not any(r["candidate_id"]=="hash-34" for r in rows)
        dest,accepted=old.package(trial,p)
        for helper in (Path(__file__),H/"next_wchain_loaded_checks.py",
                       H/"next_wchain_fused_trial.py",H/"next_wchain_fused_v2.py",
                       H/"next_coverage_resume.py",H/"next_wchain_micro.c",
                       H.parent/"breadth-r05/parent_wchain_oracle.py"):
            old.text_copy(helper,dest/"tools"/helper.name)
        for side in ("candidate","parent","main"):
            old.text_copy(work/("loaded-basis-"+side+".json"),dest/side/"loaded-basis.json")
        for folder in ("wchain-fused-screen-01","wchain-fused-screen-02"):
            for f in (H/folder).iterdir():
                if f.suffix in (".json",".S",".log",".py"):
                    old.text_copy(f,dest/"direct-screen"/folder/f.name)
        prior=R/"benchmarks/ngcc-opt-aarch64/evidence/wchain-v1-512"
        manifest=json.loads((prior/"manifest.json").read_text())
        for rel,value in manifest.items():
            assert sha(prior/rel)==value
        shutil.copytree(prior,dest/"previous/round-only-hold")
        wall=accepted["statistics"]["wall"]
        gains={m:100*(1-wall["candidate"]["end_to_end"][m]/wall["reference"]["end_to_end"][m])
               for m in ("mean_us","median_us")}
        (dest/"README.md").write_text(f"""# WChain-V1-512 优化与验证证据

18 轮压缩采用 AArch64 标量汇编：工作状态常驻寄存器，消息递推直接注入轮函数。
原实现的消息加载、填充、sigma、链状态和输出逻辑保持一致。

56 字节完整 Hash API 平均耗时降低 {gains['mean_us']:.2f}%，中位数降低 {gains['median_us']:.2f}%。
参考实现、冻结当前对照和候选各 90 个样本，分三批轮换顺序，每个样本重复 256 次完整调用。
完整位流整数模型、页尾边界、重叠、ABI、4,100 条生成 KAT、父级重建与实际仓库构建验证通过。
候选、父级和实际仓库模块各通过 1,728 个基向量及随机输入的 3,524 次已加载消息压缩验证。

此前单轮优化 HOLD 的源码、测量和证明完整保存在 previous/round-only-hold；
整块压缩筛选与生成器修正记录保存在 direct-screen。
该收益来自本机该负载的测量；汇编本体未作 sanitizer 插桩，生成 KAT 未宣称官方向量验证。
""")
        save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f.name!="manifest.json"})
        # Include nested manifests as ordinary archived files.
        manifest={str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f!=dest/"manifest.json"}
        save(dest/"manifest.json",manifest)
        # Base validator excludes all filenames manifest.json; keep the nested
        # prior manifest with a distinct filename and retain its exact bytes.
        nested=dest/"previous/round-only-hold/manifest.json"
        nested.rename(nested.with_name("source-manifest.json"))
        save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f.name!="manifest.json"})
        old.validate(dest)
        name=next(m["name"] for m in json.loads((R/"metadata/ngcc/candidates.json").read_text())["candidates"] if m["id"]=="hash-34")
        additions=[]
        for op in ("hash","end_to_end"):
            stats=accepted["statistics"]["wall"]["candidate"][op]
            additions.append(dict(category="hash",candidate_id="hash-34",algorithm=name,
                parameter=p,backend="AArch64_Assembly",api="reference",operation=op,
                **{k:str(v) if k=="samples" else f"{v:.6f}" for k,v in stats.items()}))
        stream=io.StringIO();csv.DictWriter(stream,fieldnames=rows[0].keys(),lineterminator="\n").writerows(additions)
        assert previous.endswith(b"\n");table.write_bytes(previous+stream.getvalue().encode())
        entry=R/"benchmarks/ngcc-opt-aarch64/README.md"
        entry.write_text(entry.read_text()+"\n[WChain-V1-512 整块压缩优化与验证证据](evidence/wchain-v1-512-new-coverage/README.md)。\n")
        save(trial.lane/"released.json",dict(status="PASS",parameters=[p],added_rows=2,
            previous_table_sha256=hashlib.sha256(previous).hexdigest(),table_sha256=sha(table),
            prior_hold_preserved=True,actual_main_verified=True))
    print("WCHAIN FUSED RELEASED",gains,flush=True)


if __name__=="__main__":release()
