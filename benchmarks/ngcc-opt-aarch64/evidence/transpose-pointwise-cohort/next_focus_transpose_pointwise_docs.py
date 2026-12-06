"""Finish focused release documentation from the audited final performance table."""
import csv
import json
import shutil
from pathlib import Path
from next_pair import R, H, save, sha

OUT = R.parent / "deliverables/pqforge-acceleration"
E = R / "benchmarks/ngcc-opt-aarch64/evidence"

if __name__ == "__main__":
    audit = json.loads((OUT / "audit.json").read_text())
    assert not audit["errors"] and not audit["unpaired"] and audit["paired_parameters"] == 552
    assert audit["audits"]["kem-scloud-pair-transpose_release_packages"] == 10
    assert audit["audits"]["kem-polarlac-pointwise_release_packages"] == 2
    d = E / "transpose-pointwise-cohort"
    d.mkdir()
    profiles = []
    for pattern in ("scloudplus-*-pair-transpose", "polarlac-*-pointwise"):
        for p in sorted(E.glob(pattern)):
            pub = json.loads((p / "publication.json").read_text())
            profiles.append(dict(parameter=pub["parameter"], path=p.name,
                                 manifest_sha256=sha(p / "manifest.json")))
    assert len(profiles) == 12
    shutil.copy2(OUT / "audit.json", d / "full-table-audit.json")
    shutil.copy2(__file__, d / Path(__file__).name)
    shutil.copy2("/tmp/pqforge_progress_pointwise.py", d / "full-report-adapter.py")
    save(d / "publication.json", dict(state="RELEASED", workflow="transpose-pointwise-cohort",
         profiles=profiles, comparison_sha256=sha(R / "benchmarks/ngcc-opt-aarch64/comparison.csv"),
         native_limit=4, excluded=["UVW", "UVW-KEM"]))
    (d / "README.md").write_text("""# Scloud+ 与 PolarLAC 优化交付

十个 Scloud+ AES/SHAKE 参数采用成对矩阵转置，两个 PolarLAC 参数采用八块并行点乘。
完整性能表采用独立复测的最终数据；首轮原始样本及前序结果保留在各参数证据中。
完整 API、整数模型、随机数状态、ABI、二次构建、编译依赖及实际主树验证通过。
Scloud+ 完整提交 KAT 通过。PolarLAC 五侧完整生成 KAT 一致，
参考实现原有作者向量不匹配仍存在，KAT 命令返回 2。

全表覆盖 119 个候选、589 个参考参数；552 个优化参数均有同参数对照。
完整数据、状态计数和逐包验证结果见 full-table-audit.json。
UVW 与 UVW-KEM 不参与后续测试。原生执行统一限制为四并行，构建及采样均单线程。

COMPASS-KEM 预解码和 PolarLAC 译码局部优化未通过最终完整 KEM 门槛；
完整未采用记录分别保存在相邻的 compass-predecode-attempt 与 polarlac-minsum-attempt。
""")
    save(d / "manifest.json", {str(p.relative_to(d)):sha(p) for p in d.rglob("*") if p.is_file() and p.name != "manifest.json"})
    summary = R / "benchmarks/ngcc-opt-aarch64/SUMMARY.md"
    text = summary.read_text()
    import re
    text = re.sub(r"552 个优化参数均有同参数对照。\d+ 个参数的均值加速超过 2 倍，\n其中 \d+ 个参数的均值与中位数加速均超过 2 倍。",
        f"552 个优化参数均有同参数对照。{audit['speedup_over_2x_mean']} 个参数的均值加速超过 2 倍，\n"
        f"其中 {audit['speedup_over_2x_both']} 个参数的均值与中位数加速均超过 2 倍。", text)
    text += """
Scloud+ 成对矩阵转置与 PolarLAC 八块并行点乘已写入当前采用实现。
十个 Scloud+ 参数的完整 KEM 平均耗时下降 1.75%–8.66%，
PolarLAC-512 与 512-Star 分别下降 10.45% 与 11.06%。
主表采用独立复测的最终数据，完整验证及未采用记录见
[本轮交付证据](evidence/transpose-pointwise-cohort/README.md)。
"""
    summary.write_text(text)
    table = R / "benchmarks/ngcc-opt-aarch64/comparison.csv"
    table.write_text(table.read_text())
    assert len(list(csv.DictReader(table.open()))) == 2168
    print("FOCUSED FULL TABLE DOCUMENTATION PASS", flush=True)
