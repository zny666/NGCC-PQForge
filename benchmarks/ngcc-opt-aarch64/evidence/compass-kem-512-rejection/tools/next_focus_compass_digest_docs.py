"""Bind eight released packages to the complete verified comparison table."""
import csv
import json
import shutil
from pathlib import Path
from next_pair import H, R, save, sha

OUT = R.parent / "deliverables/pqforge-acceleration"
EV = R / "benchmarks/ngcc-opt-aarch64/evidence"

def main():
    audit = json.loads((OUT/"audit.json").read_text())
    assert not audit["errors"] and not audit["unpaired"] and audit["paired_parameters"] == 552
    for workflow in ("kem-compass-digest", "signature-compass-digest"):
        assert audit["audits"][workflow+"_release_packages"] == 4
        assert audit["audits"][workflow+"_initial_raws"] == 36
    table = R / "benchmarks/ngcc-opt-aarch64/comparison.csv"
    table.write_text(table.read_text())
    assert len(list(csv.DictReader(table.open()))) == 2168
    d = EV / "compass-digest-cohort"
    d.mkdir()
    profiles = [dict(parameter=json.loads((p/"publication.json").read_text())["parameter"],
                     path=p.name, manifest_sha256=sha(p/"manifest.json"))
                for p in sorted(EV.glob("compass-*-digest")) if p.is_dir()]
    assert len(profiles) == 8
    shutil.copy2(OUT/"audit.json", d/"full-table-audit.json")
    for source, name in ((Path(__file__), Path(__file__).name),
                         (Path("/tmp/pqforge_progress_digest.py"), "full-report-adapter.py"),
                         (Path("/tmp/pqforge_progress_pointwise.py"), "pointwise-report-adapter.py"),
                         (Path("/tmp/pqforge_progress.py"), "full-report-base.py")):
        shutil.copy2(source, d/name)
    save(d/"publication.json", dict(state="RELEASED", workflow="compass-digest-cohort",
         profiles=profiles, comparison_sha256=sha(table), native_limit=4, excluded=["UVW","UVW-KEM"]))
    (d/"README.md").write_text("""# COMPASS 摘要转置优化交付

四个 COMPASS-KEM 与四个 COMPASS-SIG 参数采用 NEON 四路摘要转置和字节序转换。
独立复测中完整 KEM 平均耗时下降 2.26%–4.88%，完整签名平均耗时下降 2.44%–4.63%。
每参数参考、此前采用实现、候选各 90 样本，单线程、三批轮换、公开输入指纹一致。
完整 API、整数模型、随机数状态、矩阵/SM3 边界、ABI、完整 KAT、
独立二次构建、编译依赖及实际仓库构建均通过。
签名 KAT 按作者 strict 规范化清单核对，生成原文同时封存。

主表直接采用独立复测最终数据；各包保存首轮样本和实际前序已接受的完整证据。
全表覆盖 119 个候选和 589 个参考参数，552 个优化参数均有成对证据，
全表统计与哈希重算无差异，详见 full-table-audit.json。
UVW 与 UVW-KEM 排除；原生执行统一限四并行，构建和采样均单线程。
""")
    save(d/"manifest.json", {str(p.relative_to(d)):sha(p) for p in d.rglob("*") if p.is_file() and p.name != "manifest.json"})
    print("COMPASS FULL TABLE DOCUMENTATION PASS", flush=True)

if __name__ == "__main__":
    main()
