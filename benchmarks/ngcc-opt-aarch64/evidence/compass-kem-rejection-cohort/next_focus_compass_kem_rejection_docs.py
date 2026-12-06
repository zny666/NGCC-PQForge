"""Bind the final 512-only table, full audit and archived attempts."""
import csv
import json
import shutil
from pathlib import Path
from next_pair import R, save, sha

def main():
    ev = R/"benchmarks/ngcc-opt-aarch64/evidence"
    package = ev/"compass-kem-512-rejection"
    out = R.parent/"deliverables/pqforge-acceleration"
    audit = json.loads((out/"audit.json").read_text())
    assert not audit["errors"] and not audit["unpaired"] and audit["paired_parameters"] == 552
    assert audit["audits"]["kem-compass-rejection_release_packages"] == 1
    table = R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
    rows = list(csv.DictReader(table.open()))
    pub = json.loads((package/"publication.json").read_text())
    for rel, value in json.loads((package/"main/build.json").read_text())["inputs_sha256"].items():
        assert sha(R/rel) == value, rel
    for op, stats in pub["statistics"]["wall"]["candidate"].items():
        row = next(r for r in rows if (r["candidate_id"],r["parameter"],r["operation"]) == ("kem-11","COMPASS-KEM-512",op))
        assert all(abs(float(row[k])-stats[k]) < 1.1e-6 for k in ("mean_us","median_us","p95_us","stdev_us","min_us","max_us"))
        assert int(row["samples"]) == 90
    d = ev/"compass-kem-rejection-cohort"
    d.mkdir()
    shutil.copy2(out/"audit.json", d/"full-table-audit.json")
    shutil.copy2("/tmp/pqforge_kem_rejection_audit_source.py", d/"full-report.py")
    shutil.copy2(__file__, d/Path(__file__).name)
    attempts = ev/"compass-kem-rejection-attempts"
    for name in ("verify_small_product_attempts.py", "verify_compass_kem_rejection_attempts.py"):
        shutil.copy2(R/"tools"/name, attempts/name)
    save(attempts/"manifest.json", {str(p.relative_to(attempts)):sha(p) for p in attempts.rglob("*")
         if p.is_file() and p.name != "manifest.json"})
    save(d/"publication.json", dict(state="RELEASED",workflow="compass-kem-rejection-cohort",
         parameter="COMPASS-KEM-512",manifest_sha256=sha(package/"manifest.json"),
         comparison_sha256=sha(table),attempts_manifest_sha256=sha(attempts/"manifest.json"),
         native_limit=4,excluded=["UVW","UVW-KEM"]))
    text = """COMPASS-KEM-512 使用八系数 NEON 拒绝采样，完整流程平均耗时进一步下降
5.42%，中位数下降 6.16%。仅 512 参数启用，主表直接采用独立干净构建后的复测数据。
两轮完整流程、完整 API、整数矩阵与采样模型、作者完整 KAT、精确页面边界、
二次构建与实际主树核验均通过。保留首轮和此前摘要转置的完整证据。
384 在选择性测试中位数回退，继续使用原实现。
"""
    (d/"README.md").write_text("# COMPASS-KEM 拒绝采样交付\n\n"+text+
        "\n全表 552 个优化参数均有成对证据，逐包核验无差异。\n"
        "\n[全部尝试与失败日志](../compass-kem-rejection-attempts/README.md)。\n")
    save(d/"manifest.json", {str(p.relative_to(d)):sha(p) for p in d.rglob("*")
         if p.is_file() and p.name != "manifest.json"})
    summary = R/"benchmarks/ngcc-opt-aarch64/SUMMARY.md"
    summary.write_text(summary.read_text()+"\n"+text+
        "[完整交付证据](evidence/compass-kem-rejection-cohort/README.md)。\n")
    index = R/"benchmarks/ngcc-opt-aarch64/README.md"
    index.write_text(index.read_text()+
        "\n[COMPASS-KEM-512 拒绝采样交付](evidence/compass-kem-rejection-cohort/README.md) · "+
        "[完整测试与失败日志](evidence/compass-kem-rejection-attempts/README.md)。\n")
    print("KEM512 FINAL TABLE AND MAIN SOURCE PASS", flush=True)

if __name__ == "__main__":
    main()
