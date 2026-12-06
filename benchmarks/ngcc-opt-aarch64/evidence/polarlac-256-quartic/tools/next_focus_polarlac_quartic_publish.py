"""Seal quartic256 source, independent cohorts, KAT limitation and final rows."""
import csv
import fcntl
import inspect
import io
import json
import shutil
from pathlib import Path
import next_focus_polarlac_pointwise_publish as publish
import next_focus_polarlac_quartic_main as main_release
from next_pair import H,R,save,sha
import verify_polarlac_quartic_evidence as verifier

publish.release=main_release.release
publish.T=publish.release.T;publish.G=publish.release.G
publish.verifier=verifier
T=publish.T;G=publish.G

def main():
    assert json.loads((G/"completed.json").read_text())["status"]=="PASS"
    source=inspect.getsource(publish.package)
    source=source.replace('d.mkdir()','d.mkdir(exist_ok=True)')
    source=source.replace('p.lower() + "-pointwise"','p.lower() + "-quartic"')
    source=source.replace('("api", "oracle", "runner-abi", "symmetric", "decoder")',
                          '("api", "oracle", "runner-abi", "symmetric")')
    source=source.replace('p.lower() + "-new-coverage"','p.lower() + "-whole-refinement"')
    start=source.index('    for file in (screen.L / p).iterdir():')
    end=source.index('    for side in ("reference",',start)
    source=source[:start]+'''    shutil.copytree(prior,d/"previous/release",dirs_exist_ok=True)
    a["previous_manifest_sha256"]=sha(prior/"manifest.json")
    copy(release.confirmation.L/p/"confirmation.json",d/"confirmation.json")
    for file in main_release.trial.SCREEN.iterdir():
        if file.is_file() and file.suffix in (".json",".log",".c",".h",".S"):
            copy(file,d/"primitive"/file.name)
'''+source[end:]
    source=source.replace("八块并行 NEON 点乘","八块并行 NEON 四次基乘法")
    source=source.replace("八块并行点乘","八块并行四次基乘法")
    source=source.replace("NEON 同时计算八个八系数小块","NEON 同时计算八个四系数小块")
    source=source.replace("输出与输入完全别名时直接计算，部分重叠时沿用原始顺序。",
                          "输出与任一输入重叠时沿用原始顺序，包括完全别名。")
    source=source.replace("3,584 组整数、别名和 ABI 检查。",
                          "3,584 组整数与重叠内存检查、512 组精确页面边界及 ABI 检查。")
    marker='    save(d / "acceptance.json", a)'
    extra='''    for file in H.glob("next_focus_polarlac_quartic*.py"):
        copy(file,d/"tools"/file.name)
    for name in ("verify_polarlac_quartic_evidence.py","verify_polarlac_pointwise_evidence.py"):
        copy(R/"tools"/name,d/"tools"/name)
    for file in G.glob("*.json"):
        copy(file,d/"release-receipts"/file.name)
'''
    assert source.count(marker)==1
    source=source.replace(marker,extra+marker)
    scope=dict(vars(publish),shutil=shutil,main_release=main_release)
    exec(compile(source,__file__,"exec"),scope)
    table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        rows=list(csv.DictReader(table.open()))
        previous=list(csv.DictReader((T.lane/"previous-comparison.csv").open()))
        keys=lambda rs:[r for r in rs if r["candidate_id"]=="kem-30" and r["parameter"]=="POLARLAC-256"]
        assert keys(rows)==keys(previous)
        st=scope["package"]("POLARLAC-256",previous)
        for row in keys(rows):
            row.update({k:str(v) if k=="samples" else f"{v:.6f}"
                        for k,v in st["wall"]["candidate"][row["operation"]].items()})
        out=io.StringIO()
        writer=csv.DictWriter(out,list(rows[0]),lineterminator="\n")
        writer.writeheader();writer.writerows(rows);table.write_text(out.getvalue())
    print("POLAR QUARTIC FINAL ROWS RELEASED",flush=True)

if __name__=="__main__":main()
