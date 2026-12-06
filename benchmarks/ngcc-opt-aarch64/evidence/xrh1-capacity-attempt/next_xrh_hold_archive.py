"""Preserve the completed capacity-only attempt without promoting its sources."""
from pathlib import Path
import json
import shutil
from next_pair import H,R,C,save,sha
from next_coverage_report import recompute


def main():
    lane=C/"xrh1-capacity-r83"
    completed=json.loads((lane/"cohort-completed.json").read_text())
    assert completed["status"]=="PASS" and set(completed["decisions"].values())=={"HOLD"}
    dest=R/"benchmarks/ngcc-opt-aarch64/evidence/xrh1-capacity-attempt"
    dest.mkdir()
    for p in completed["decisions"]:
        statistics_,hashes,fingerprints,decision=recompute(lane/p,"hash-28",p)
        assert decision=="HOLD"
        for path in (lane/p).rglob("*"):
            if path.is_file() and path.suffix in (".json",".log",".txt"):
                target=dest/p/path.relative_to(lane/p)
                target.parent.mkdir(parents=True,exist_ok=True)
                shutil.copy2(path,target)
        save(dest/p/"independent-review.json",dict(status="PASS",decision=decision,
             statistics=statistics_,raw_sha256=hashes,fingerprints=fingerprints))
    source=lane/"candidate/project/vendor/ngcc-opt-aarch64/hash-28"
    shutil.copytree(source,dest/"attempted-source")
    for path in (lane/"frozen-inputs.json",lane/"cohort-completed.json",
                 H/"next_xrh_capacity.py",H/"next_xrh_hold_archive.py",H/"next_coverage_report.py"):
        shutil.copy2(path,dest/path.name)
    (dest/"README.md").write_text("""# XRH-1 容量反馈保存尝试

仅保存参与反馈的容量区，并用 AArch64 汇编完成保存与 XOR；提交版本的置换保持原样。
512、768、1024 参数均通过 API、独立整数模型、ABI 与生成 KAT 检查，
完整 API 的轮换配对测量未达到收益门槛，决策均为 HOLD。
本目录保留尝试源码和原始测量，仓库当前实现与性能表保持原样。
""")
    save(dest/"manifest.json",{str(p.relative_to(dest)):sha(p) for p in dest.rglob("*")
                              if p.is_file() and p.name!="manifest.json"})
    print("XRH CAPACITY HOLD RECORDS PRESERVED",flush=True)


if __name__=="__main__":
    main()
