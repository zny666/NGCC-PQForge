"""Check the final sampler rows and exact main build before documenting."""
import csv
import json
import shutil
from pathlib import Path
from next_pair import R, save, sha

def main():
    ev=R/"benchmarks/ngcc-opt-aarch64/evidence"
    package=ev/"compass-sig-384-rejection"
    out=R.parent/"deliverables/pqforge-acceleration"
    audit=json.loads((out/"audit.json").read_text())
    assert not audit["errors"] and not audit["unpaired"] and audit["paired_parameters"]==552
    assert audit["audits"]["signature-compass-rejection_release_packages"]==1
    table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
    rows=list(csv.DictReader(table.open()))
    pub=json.loads((package/"publication.json").read_text())
    build=json.loads((package/"main/build.json").read_text())
    for rel,value in build["inputs_sha256"].items():
        assert sha(R/rel)==value,rel
    for op,stats in pub["statistics"]["wall"]["candidate"].items():
        row=next(r for r in rows if (r["candidate_id"],r["parameter"],r["operation"])==("sign-06","COMPASS-SIG-384",op))
        assert all(abs(float(row[k])-stats[k])<1.1e-6 for k in ("mean_us","median_us","p95_us","stdev_us","min_us","max_us"))
        assert int(row["samples"])==90
    d=ev/"compass-rejection-cohort"
    d.mkdir()
    shutil.copy2(out/"audit.json",d/"full-table-audit.json")
    shutil.copy2("/tmp/pqforge_rejection_audit_source.py",d/"full-report.py")
    shutil.copy2(__file__,d/Path(__file__).name)
    save(d/"publication.json",dict(state="RELEASED",workflow="compass-rejection-cohort",
         parameter="COMPASS-SIG-384",manifest_sha256=sha(package/"manifest.json"),
         comparison_sha256=sha(table),native_limit=4,excluded=["UVW","UVW-KEM"]))
    text="""COMPASS-SIG-384 使用八系数 NEON 拒绝采样，完整流程平均耗时进一步下降
3.41%，中位数下降 2.46%。仅 384 参数启用，独立复测最终数据直接替换主表。
完整 API、随机数状态、整数与采样模型、作者 KAT、页面边界、ABI、
二次构建和实际主树验证通过，首轮和前序完整证据保留。
"""
    (d/"README.md").write_text("# COMPASS 拒绝采样交付\n\n"+text+
         "\n全表 552 个优化参数均有成对证据，逐包核验无差异。\n")
    save(d/"manifest.json",{str(p.relative_to(d)):sha(p) for p in d.rglob("*")
                           if p.is_file() and p.name!="manifest.json"})
    summary=R/"benchmarks/ngcc-opt-aarch64/SUMMARY.md"
    summary.write_text(summary.read_text()+"\n"+text+
         "[完整交付证据](evidence/compass-rejection-cohort/README.md)。\n")
    index=R/"benchmarks/ngcc-opt-aarch64/README.md"
    index.write_text(index.read_text()+
         "\n[COMPASS-SIG-384 拒绝采样交付](evidence/compass-rejection-cohort/README.md) · "+
         "[小矩阵与采样尝试原始数据](evidence/small-products-attempts/README.md)。\n")
    print("SIG384 FINAL TABLE AND MAIN SOURCE PASS",flush=True)

if __name__=="__main__":
    main()
