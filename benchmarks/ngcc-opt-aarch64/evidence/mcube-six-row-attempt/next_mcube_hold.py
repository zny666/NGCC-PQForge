"""Seal the slower six-row schedule without launching full API timing."""
from next_pair import H,R,budget,save,sha
import fcntl
import json
from pathlib import Path
import shutil
import statistics

def main():
    screen=H/"mcube-six-screen-01"
    result=json.loads((screen/"summary.json").read_text())
    correctness=json.loads((screen/"correctness.json").read_text())
    assert result["status"]==correctness["status"]=="PASS"
    assert sha(R/"vendor/ngcc-opt-aarch64/hash-17/asm/mastercube.S")==correctness["current_source_sha256"]
    assert sha(H/"next_mcube_model.py")==correctness["model_sha256"]
    assert not (H.parent/"../pqforge-arm-optimization/round2-resume/mcube-six-r101").resolve().exists()
    for tag,clocks in result["micro"].items():
        rows=[json.loads(line) for line in (screen/(tag+".log")).read_text().splitlines()]
        assert len(rows)==180
        for clock,data in clocks.items():
            stats={side:{metric:fn([row[clock] for row in rows if row["side"]==i])
                for metric,fn in (("mean",statistics.mean),("median",statistics.median))}
                for i,side in enumerate(("current","candidate"))}
            assert stats==data["statistics"]
            assert {m:100*(1-stats["candidate"][m]/stats["current"][m]) for m in ("mean","median")}==data["gain_percent"]
        assert json.loads((screen/(tag+".command.json")).read_text())["exclusive_native_measurement"] is True
    assert all(v<0 for n in ("forward","inverse") for v in result["micro"][f"micro-{n}-9"]["wall"]["gain_percent"].values())
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        dest=R/"benchmarks/ngcc-opt-aarch64/evidence/mcube-six-row-attempt";dest.mkdir()
        for f in screen.iterdir():
            if f.suffix in (".json",".log",".S",".c"):shutil.copy2(f,dest/f.name)
        for name in ("next_mcube_six.py","next_mcube_model.py","next_mcube_digest.py",
            "next_mcube_digest_check.py","next_mcube_screen.py","next_mcube_hold.py"):
            shutil.copy2(H/name,dest/name)
        save(dest/"decision.json",dict(status="PASS",decision="HOLD",stage="primitive_screen",
            source_unchanged=True,full_api_timing_started=False,independent_raw_recomputed=True,
            native_limit=4,exclusive_native_measurement=True,micro=result["micro"]))
        (dest/"README.md").write_text("""# MasterCube 六行调度尝试

借用 CrossMix 已闲置的输入寄存器，六条独立行集中旋转、与运算和异或。
独立 16 位模型与参考 C 实现、3,072 个基向量、1,536 个随机用例、
13,824 项 ABI 和 84 项保护页检查通过；三个参考参数的完整摘要模型预检查通过。
四组内核微基准使用共享槽位锁独占测量，原始 720 个样本经独立复算。
实际使用的 9 轮正向均值/中位数慢 2.69%/2.14%，逆向慢 2.84%/2.79%。
判为 HOLD，不启动完整 API 性能试验。当前仓库汇编保持不变。
""")
        save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f!=dest/"manifest.json"})
        for rel,value in json.loads((dest/"manifest.json").read_text()).items():assert sha(dest/rel)==value
    save(screen/"hold-archived.json",dict(status="PASS",decision="HOLD",archive=str(dest)))
    print("MCUBE SIX ROW SCREEN HOLD SEALED",flush=True)

if __name__=="__main__":
    with budget.slot():main()
