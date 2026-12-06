"""Archive sealed fused-assembly attempts and independently recompute decisions."""
import fcntl
import json
from pathlib import Path
import shutil
from next_pair import H, R, C, budget, save, sha
from next_coverage_report import recompute
from next_zc1536 import GROUPS


def main():
    with budget.slot():
        with (H.parent/"main-publication.lock").open("a+b") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            dest = R/"benchmarks/ngcc-opt-aarch64/evidence/zc1536-sha3-fused-attempt"
            dest.mkdir()
            summary = {}
            for group, (identity, parameters) in GROUPS.items():
                lane = C/f"zc1536-sha3-{group}-r87"
                completed = json.loads((lane/"cohort-completed.json").read_text())
                assert completed["status"] == "PASS"
                shutil.copytree(lane/"candidate/project/vendor/ngcc-opt-aarch64"/identity,
                                dest/group/"attempted-source")
                for name in ("frozen-inputs.json", "runner-freeze.json", "cohort-completed.json"):
                    shutil.copy2(lane/name, dest/group/name)
                for p in parameters:
                    stats, hashes, fingerprints, decision = recompute(lane/p, identity, p)
                    assert decision == completed["decisions"][p]
                    assert hashes == json.loads((lane/p/"timing-review.json").read_text())["raw_sha256"]
                    for source in (lane/p).rglob("*"):
                        if source.is_file() and source.suffix in (".json", ".log", ".txt"):
                            target = dest/group/p/source.relative_to(lane/p)
                            target.parent.mkdir(parents=True, exist_ok=True)
                            shutil.copy2(source, target)
                    save(dest/group/p/"independent-review.json", dict(status="PASS", decision=decision,
                         statistics=stats, raw_sha256=hashes, fingerprints=fingerprints))
                    summary[p] = dict(decision=decision, publication_pending=True, statistics=stats)
            save(dest/"summary.json", dict(status="PASS", parameters=summary,
                 purpose="Preserved intermediate arithmetic experiment; final implementation subject to separate release audit."))
            for helper in ("next_zc1536.py", "next_zc1536_model.py", "next_zc1536_sha3.py",
                           "next_zc1536_sha3_run.py", "next_zc1536_attempt_archive.py", "next_coverage_report.py"):
                shutil.copy2(H/helper, dest/helper)
            (dest/"README.md").write_text("""# ZC 1536 位 SHA3 指令合并尝试

使用 BCAX 实现逐次更新的 χ，EOR3 计算列奇偶，XAR 实现向量旋转。
九项均通过正确性、接口、ABI 和生成 KAT 检查。
DM-1536-512 达到同批测量收益门槛并完成父级重建，其余八项为 HOLD。
本目录保留中间尝试记录，最终优化实现需另行通过发布审计。
""")
            save(dest/"manifest.json", {str(p.relative_to(dest)): sha(p) for p in dest.rglob("*")
                                       if p.is_file() and p.name != "manifest.json"})
    print("FUSED SHA3 INTERMEDIATE RECORDS SEALED", flush=True)


if __name__ == "__main__":
    main()
