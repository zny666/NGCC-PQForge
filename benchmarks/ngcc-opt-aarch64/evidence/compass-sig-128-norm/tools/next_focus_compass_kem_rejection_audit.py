"""Extend the final full-table audit with the accepted 512-only sampler."""
from pathlib import Path

def main():
    source = Path("/tmp/pqforge_rejection_audit_source.py").read_text()
    source = source.replace("import verify_compass_rejection_evidence as rejection_report",
        "import verify_compass_rejection_evidence as rejection_report\nimport verify_compass_kem_rejection_evidence as kem_rejection_report")
    marker = '    if d.get("workflow") == "signature-compass-rejection":'
    assert source.count(marker) == 1
    source = source.replace(marker, '''    if d.get("workflow") == "kem-compass-rejection":
        try:
            sealed = kem_rejection_report.validate(p.parent)
            audit[d["workflow"] + "_release_packages"] += 1
            audit[d["workflow"] + "_preserved_prior_raws"] += sealed["prior_raw_records"]
            audit[d["workflow"] + "_initial_raws"] += sealed["initial_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("COMPASS KEM rejection validation failed: " + str(p) + ": " + str(error))
            continue
'''+marker)
    source = source.replace('"kem-polarlac-ntt", "signature-compass-rejection")',
                            '"kem-polarlac-ntt", "signature-compass-rejection", "kem-compass-rejection")')
    marker = '(OUT/"PROGRESS.md").write_text("\\n".join(md),encoding="utf-8")'
    assert source.count(marker) == 1
    source = source.replace(marker, '''
kem_rejection_path = EV/"compass-kem-512-rejection/publication.json"
if kem_rejection_path.exists():
    pub = json.loads(kem_rejection_path.read_text())
    w = pub["statistics"]["wall"]
    gains = {m:100*(1-w["candidate"]["end_to_end"][m]/w["current"]["end_to_end"][m])
             for m in ("mean_us","median_us")}
    md += ["", "## COMPASS-KEM-512 八系数拒绝采样", "",
           f"独立复测完整流程平均耗时下降 {gains['mean_us']:.2f}%，中位数下降 {gains['median_us']:.2f}%。",
           "仅 512 参数启用。两轮完整流程、完整 API、整数矩阵与采样模型、作者 KAT、页面边界、干净二次构建和主树验证通过。",
           link(kem_rejection_path.parent/"README.md","完整证据"), "",
           "384 在选择性测试中位数回退，保留原实现。",
           link(EV/"compass-kem-rejection-attempts/README.md","全部尝试与失败原始记录")]
'''+marker)
    Path("/tmp/pqforge_kem_rejection_audit_source.py").write_text(source)
    exec(compile(source, __file__, "exec"), {"__file__":__file__, "__name__":"__main__"})

if __name__ == "__main__":
    main()
