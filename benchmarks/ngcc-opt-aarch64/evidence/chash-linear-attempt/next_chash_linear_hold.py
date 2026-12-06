"""Seal the weak linear/table-preload screen without another full API trial."""
from next_pair import H,R,budget,save,sha
import fcntl
import json
import shutil


def main():
    screen=H/"chash-linear-screen-01"
    result=json.loads((screen/"summary.json").read_text())
    assert result["status"]=="PASS"
    assert not all(v>=1 for v in result["reduction_percent"]["wall_ns"].values())
    with budget.slot():
        with (H.parent/"main-publication.lock").open("a+b") as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            dest=R/"benchmarks/ngcc-opt-aarch64/evidence/chash-linear-attempt";dest.mkdir()
            for f in screen.iterdir():
                if f.suffix in (".json",".S",".log"):shutil.copy2(f,dest/f.name)
            for name in ("next_chash_linear_screen.py","next_chash_linear_hold.py","next_chash_fused_screen.py","next_chash_model.py"):
                shutil.copy2(H/name,dest/name)
            save(dest/"decision.json",dict(status="PASS",decision="HOLD",stage="compression_screen",
                reduction_percent=result["reduction_percent"],full_api_trial_started=False))
            (dest/"README.md").write_text("""# C Hash 线性层与查表预加载尝试

简化半行旋转并预加载三张查表；1,536 个基向量、参考差分、独立模型、ABI 和页边界通过。
压缩筛选均值收益不足 1%，按 HOLD 保存，不启动完整 API 试验。
本目录保存汇编、编译记录、轮换原始测量和决定依据。
""")
            save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f.name!="manifest.json"})
    print("CHASH LINEAR SCREEN HOLD SEALED",flush=True)


if __name__=="__main__":main()
