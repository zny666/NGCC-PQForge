"""Seal all nine unsuccessful basic-NEON trials with an independent raw review."""
import fcntl
import json
from pathlib import Path
import shutil
from next_pair import H, R, budget, save, sha
from next_zc1536 import selected
from next_coverage_report import recompute


def main():
    with budget.slot():
        with (H.parent/"main-publication.lock").open("a+b") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            dest = R/"benchmarks/ngcc-opt-aarch64/evidence/zc1536-basic-neon-attempt"
            dest.mkdir()
            summaries = {}
            for group in ("dm", "dmc", "edmc"):
                trial = selected(group)
                trial.frozen()
                complete = json.loads((trial.lane/"cohort-completed.json").read_text())
                assert complete["status"] == "PASS" and set(complete["decisions"].values()) == {"HOLD"}
                shutil.copytree(trial.lane/"candidate/project/vendor/ngcc-opt-aarch64"/trial.identity,
                                dest/group/"attempted-source")
                for file in ("frozen-inputs.json", "cohort-completed.json", "runner-freeze.json"):
                    shutil.copy2(trial.lane/file, dest/group/file)
                for p in trial.parameters:
                    work = trial.lane/p
                    statistics_, hashes, fingerprints, decision = recompute(work, trial.identity, p)
                    assert decision == "HOLD"
                    assert json.loads((work/"timing-review.json").read_text())["raw_sha256"] == hashes
                    for side in ("reference", "candidate"):
                        for tag in ("api", "oracle", "runner-abi"):
                            record = json.loads((work/(tag+"-"+side+".json")).read_text())
                            assert record["status"] == "PASS"
                    for path in work.rglob("*"):
                        if path.is_file() and path.suffix in (".json", ".log", ".txt"):
                            target = dest/group/p/path.relative_to(work)
                            target.parent.mkdir(parents=True, exist_ok=True)
                            shutil.copy2(path, target)
                    save(dest/group/p/"independent-review.json", dict(status="PASS", decision=decision,
                         statistics=statistics_, raw_sha256=hashes, fingerprints=fingerprints))
                    summaries[p] = dict(decision=decision, statistics=statistics_)
            for helper in ("next_zc1536.py", "next_zc1536_model.py", "next_zc1536_hold.py", "next_coverage_report.py"):
                shutil.copy2(H/helper, dest/helper)
            save(dest/"summary.json", dict(status="PASS", decisions=summaries, native_limit=4))
            (dest/"README.md").write_text("""# ZC 1536 位基础 NEON 尝试

DM、DMC、EDMC 的三种输出长度均通过独立整数模型、1536 个单比特置换状态、
轮数边界、完整接口、DRNG、ABI 和生成 KAT 检查。
三批轮换的完整 Hash API 测量未达到收益门槛，九项均为 HOLD。
本目录保留尝试源码、原始测量和独立复算结果。
""")
            save(dest/"manifest.json", {str(p.relative_to(dest)): sha(p) for p in dest.rglob("*")
                                       if p.is_file() and p.name != "manifest.json"})
    print("NINE BASIC NEON HOLD TRIALS SEALED", flush=True)


if __name__ == "__main__":
    main()
