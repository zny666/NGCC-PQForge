"""Seal direct screen data; the 1920 variant is not promoted."""
from next_pair import H,R,budget,save,sha
import fcntl
import json
import math
import shutil
import statistics

def main():
    work=H/"duet-alternating-screen-01";summary=json.loads((work/"summary.json").read_text())
    assert summary["status"]=="PASS" and not summary["full_api_verified"]
    for size in ("960","1920"):
        arrays={clock:{side:[] for side in ("current","candidate")} for clock in ("wall","cpu")}
        for batch in range(3):
            for sample in range(30):
                for side in ("current","candidate"):
                    tag=f"micro-{size}-{batch}-{sample}-{side}"
                    assert json.loads((work/(tag+".exit.json")).read_text())["exit"]==0
                    command=json.loads((work/(tag+".command.json")).read_text())
                    assert command["native_limit"]==4 and command["argv"][2]==f"pqf_duet{size}"
                    raw=json.loads((work/(tag+".log")).read_text())
                    for clock in arrays:arrays[clock][side].append(raw[clock])
        for clock in arrays:
            stats={side:dict(mean=statistics.mean(v),median=statistics.median(v)) for side,v in arrays[clock].items()}
            assert stats==summary["micro"][size][clock]["statistics"]
            for metric in ("mean","median"):
                gain=100*(1-stats["candidate"][metric]/stats["current"][metric])
                assert math.isclose(gain,summary["micro"][size][clock]["gain_percent"][metric],abs_tol=1e-12)
    assert all(v<1 for v in summary["micro"]["1920"]["wall"]["gain_percent"].values())
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        dest=R/"benchmarks/ngcc-opt-aarch64/evidence/duet-alternating-screen-attempt";dest.mkdir()
        for f in work.iterdir():
            if f.suffix in (".json",".log",".S",".c"):shutil.copy2(f,dest/f.name)
        shutil.copy2(H/"duet-alternating-preflight-01/duet.S",dest/"candidate.S")
        shutil.copy2(R/"vendor/ngcc-opt-aarch64/hash-08/asm/duet.S",dest/"current.S")
        for path in (H/"next_duet_screen.py",H/"next_duet_alternating.py",H/"next_duet_screen_archive.py",
                     R/"vendor/ngcc-opt-aarch64/hash-08/tests/oracle.py",R/"vendor/ngcc-opt-aarch64/hash-08/tests/abi.S"):
            shutil.copy2(path,dest/path.name)
        save(dest/"screen-acceptance.json",dict(status="PASS",decision_960="ADVANCE_TO_FULL_API",decision_1920="HOLD",current_main_unchanged=True,statistics=summary["micro"],counts=summary["counts"]))
        (dest/"README.md").write_text("""# Duet 交替寄存器轮调度筛选

960 与 1920 位内核均通过基向量、独立真值表模型、奇偶轮次、重叠、ABI 和页尾检查。
960 位内核微测量达到进入完整 API 验证的条件。
1920 位内核均值与中位数收益不足 1%，结果为 HOLD；后续候选保留原 1920 位内核。
本目录是筛选证据，性能对比表不使用这里的内核耗时。完整源码和三批各 30 样本的原始记录已保留。
""")
        save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f!=dest/"manifest.json"})
    print("DUET DIRECT SCREEN SEALED",flush=True)

if __name__=="__main__":
    with budget.slot():main()
