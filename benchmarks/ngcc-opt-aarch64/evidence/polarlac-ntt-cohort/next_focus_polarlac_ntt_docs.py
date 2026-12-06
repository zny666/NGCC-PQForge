"""Bind NTT releases to complete final table, installed source and full audit."""
import csv
import json
import shutil
from pathlib import Path
from next_pair import R, save, sha

OUT = R.parent / "deliverables/pqforge-acceleration"
EV = R / "benchmarks/ngcc-opt-aarch64/evidence"

def main():
    audit = json.loads((OUT/"audit.json").read_text())
    assert not audit["errors"] and not audit["unpaired"] and audit["paired_parameters"] == 552
    assert audit["audits"]["kem-polarlac-ntt_release_packages"] == 2
    assert audit["audits"]["kem-polarlac-ntt_initial_raws"] == 18
    table = R / "benchmarks/ngcc-opt-aarch64/comparison.csv"
    table.write_text(table.read_text())
    rows = list(csv.DictReader(table.open()))
    assert len(rows) == 2168
    indexed = {(r["candidate_id"],r["parameter"],r["operation"]):r for r in rows}
    d = EV / "polarlac-ntt-cohort"
    d.mkdir()
    profiles = []
    for p in ("POLARLAC-512","POLARLAC-512-Star"):
        package = EV / (p.lower()+"-ntt")
        pub = json.loads((package/"publication.json").read_text())
        build = json.loads((package/"main/build.json").read_text())
        for rel, value in build["inputs_sha256"].items():
            assert sha(R/rel) == value, rel
        for op, stats in pub["statistics"]["wall"]["candidate"].items():
            row = indexed["kem-30",p,op]
            for key in ("mean_us","median_us","p95_us","stdev_us","min_us","max_us"):
                assert abs(float(row[key])-stats[key]) < 1.1e-6
            assert int(row["samples"]) == 90
        profiles.append(dict(parameter=p,path=package.name,manifest_sha256=sha(package/"manifest.json")))
    shutil.copy2(OUT/"audit.json", d/"full-table-audit.json")
    shutil.copy2("/tmp/pqforge_ntt_audit_source.py",d/"full-report.py")
    shutil.copy2(__file__,d/Path(__file__).name)
    save(d/"publication.json",dict(state="RELEASED",workflow="polarlac-ntt-cohort",profiles=profiles,
         comparison_sha256=sha(table),native_limit=4,excluded=["UVW","UVW-KEM"]))
    (d/"README.md").write_text("""# PolarLAC NTT 蝶形优化交付

PolarLAC-512 与 512-Star 的正逆 NTT 采用八系数 NEON 蝶形。
独立复测完整 KEM 平均耗时相对此前点乘优化版分别下降 1.38%、2.47%，
中位数分别下降 1.78%、2.11%。各参数三方各 90 样本，单线程、三批轮换。
首轮和独立二次构建复测均通过完整流程均值、中位数和 CPU 耗时门槛。
主表直接采用最终复测数据。

每参数 12,288 组完整整数、非 16 字节对齐、前后页面边界及 ASan/UBSan 模型通过。
实际当前、候选、二次构建、主树每库通过 2,048 组变换页面边界和 ABI 检查，
并保留每库 3,584 组点乘完全别名、部分重叠与 ABI 检查。
完整 KEM API、随机数状态、失败路径、SM3 与编译依赖闭包验证通过。
五侧完整生成 KAT 各 100 条，内容一致。参考实现原有作者向量不匹配
仍存在，KAT 命令返回 2；此项限制保存在各包的 acceptance.json。

各参数包保存两轮原始样本及实际前序点乘发布完整证据，并核对前序已发布
主树源码与本轮当前源码一致。全表覆盖 119 个候选、589 个参考参数，
552 个优化参数均有同参数对照，完整逐包重算无差异。
UVW 与 UVW-KEM 排除后续测试，原生执行统一限四并行，构建及采样单线程。
""")
    save(d/"manifest.json",{str(f.relative_to(d)):sha(f) for f in d.rglob("*")
         if f.is_file() and f.name != "manifest.json"})
    summary = R/"benchmarks/ngcc-opt-aarch64/SUMMARY.md"
    summary.write_text(summary.read_text()+"""
PolarLAC 正逆 NTT 进一步采用八系数 NEON 蝶形，保留完整整数转换与根表语义。
相对此前点乘优化版，512 与 512-Star 的完整 KEM 平均耗时分别再下降
1.38%、2.47%，中位数分别下降 1.78%、2.11%。两轮完整流程测量、整数模型、
页面边界、ABI、二次构建与实际主树验证均通过，最终数据直接替换主表。
五侧完整生成 KAT 一致，参考实现原有作者向量不匹配仍存在。
完整证据见[PolarLAC NTT 交付](evidence/polarlac-ntt-cohort/README.md)。
""")
    index = R/"benchmarks/ngcc-opt-aarch64/README.md"
    index.write_text(index.read_text()+"\n[PolarLAC NTT 蝶形交付证据](evidence/polarlac-ntt-cohort/README.md)。\n")
    print("POLAR NTT FULL TABLE AND ACTUAL MAIN DOCUMENTATION PASS",flush=True)

if __name__ == "__main__":
    main()
