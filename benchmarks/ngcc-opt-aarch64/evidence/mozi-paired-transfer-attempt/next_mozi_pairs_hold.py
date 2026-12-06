"""Archive insufficient paired-transfer gains against the XOR3 draft."""
from next_pair import H,R,budget,save,sha
import fcntl
import json
import shutil
import statistics

def main():
    screen=H/"mozi-paired-screen-01"
    result=json.loads((screen/"summary.json").read_text())
    correctness=json.loads((screen/"correctness.json").read_text())
    assert result["status"]==correctness["status"]=="PASS"
    for n,clocks in result["micro"].items():
        rows=[json.loads(line) for line in (screen/f"micro-{n}.log").read_text().splitlines()]
        assert len(rows)==180
        for clock,data in clocks.items():
            stats={side:{metric:fn([row[clock] for row in rows if row["side"]==i])
                for metric,fn in (("mean",statistics.mean),("median",statistics.median))}
                for i,side in enumerate(("current","candidate"))}
            assert stats==data["statistics"]
            assert {m:100*(1-stats["candidate"][m]/stats["current"][m]) for m in ("mean","median")}==data["gain_percent"]
    assert not all(v>=1 for clocks in result["micro"].values() for v in clocks["wall"]["gain_percent"].values())
    for side,value in correctness["sources"].items():assert sha(screen/(side+".S"))==value
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        dest=R/"benchmarks/ngcc-opt-aarch64/evidence/mozi-paired-transfer-attempt";dest.mkdir()
        for f in screen.iterdir():
            if f.suffix in (".json",".log",".S",".c"):shutil.copy2(f,dest/f.name)
        for name in ("next_mozi_fused.py","next_mozi_pairs.py","next_mozi_pairs_screen.py","next_mozi_pairs_hold.py"):
            shutil.copy2(H/name,dest/name)
        save(dest/"decision.json",dict(status="PASS",decision="HOLD",stage="primitive_screen",
            full_api_timing_started=False,independent_raw_recomputed=True,
            comparison_scope="XOR3 draft -> paired state loads/stores",micro=result["micro"]))
        (dest/"README.md").write_text("""# MOZI 成对状态加载和存储尝试

本次比较已通过初筛的三输入异或草稿与加入成对加载/存储的草稿。
两侧各通过 9,042 项独立 GF(16) 模型检查，合计 100 项 ABI 与 100 项保护页检查。
20/24 轮各三批轮换测量，使用共享槽位锁独占原生测量窗口。
20 轮平均额外收益 0.30%，24 轮平均 0.15%、中位数退化 0.07%。
收益不足 1%，判为 HOLD；不启动成对加载/存储版本的完整 API 性能试验。
此次比较两侧均为隔离草稿，未替换仓库实现；异或融合草稿的完整 API 试验另行进行。
""")
        save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f!=dest/"manifest.json"})
        for rel,value in json.loads((dest/"manifest.json").read_text()).items():assert sha(dest/rel)==value
    save(screen/"hold-archived.json",dict(status="PASS",decision="HOLD",archive=str(dest)))
    print("MOZI PAIRED TRANSFER SCREEN HOLD SEALED",flush=True)

if __name__=="__main__":
    with budget.slot():main()
