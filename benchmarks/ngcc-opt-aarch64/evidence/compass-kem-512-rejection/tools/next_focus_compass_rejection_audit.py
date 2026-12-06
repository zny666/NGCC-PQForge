"""Extend the complete final-table audit with the selective sampler package."""
from pathlib import Path

def main():
    source=Path("/tmp/pqforge_ntt_audit_source.py").read_text()
    source=source.replace("import verify_compass_digest_evidence as digest_report",
        "import verify_compass_digest_evidence as digest_report\nimport verify_compass_rejection_evidence as rejection_report")
    marker='    if d.get("workflow") == "signature-compass-matrix-stream":'
    assert source.count(marker)==1
    source=source.replace(marker,'''    if d.get("workflow") == "signature-compass-rejection":
        try:
            sealed = rejection_report.validate(p.parent)
            audit[d["workflow"] + "_release_packages"] += 1
            audit[d["workflow"] + "_preserved_prior_raws"] += sealed["prior_raw_records"]
            audit[d["workflow"] + "_initial_raws"] += sealed["initial_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("COMPASS rejection validation failed: " + str(p) + ": " + str(error))
            continue
'''+marker)
    marker='("kem-compass-matrix4", "kem-scloud-fused-squeeze", "signature-compass-matrix-stream", "kem-scloud-pair-transpose", "kem-polarlac-pointwise", "kem-compass-digest", "signature-compass-digest", "kem-polarlac-ntt")'
    assert source.count(marker)==1
    source=source.replace(marker,marker[:-1]+', "signature-compass-rejection")')
    marker='(OUT/"PROGRESS.md").write_text("\\n".join(md),encoding="utf-8")'
    assert source.count(marker)==1
    source=source.replace(marker,'''
rejection_path = EV/"compass-sig-384-rejection/publication.json"
if rejection_path.exists():
    pub = json.loads(rejection_path.read_text())
    w = pub["statistics"]["wall"]
    gains = {m:100*(1-w["candidate"]["end_to_end"][m]/w["current"]["end_to_end"][m])
             for m in ("mean_us","median_us")}
    md += ["", "## COMPASS-SIG-384 八系数拒绝采样", "",
           f"独立复测完整流程平均耗时下降 {gains['mean_us']:.2f}%，中位数下降 {gains['median_us']:.2f}%。",
           "仅 384 参数启用。两轮完整流程、完整 API 与整数模型、作者 KAT、页面边界、ABI、干净二次构建和主树验证通过。",
           link(rejection_path.parent/"README.md","完整证据"), "",
           link(EV/"small-products-attempts/README.md","小矩阵与采样尝试原始数据")]
'''+marker)
    Path("/tmp/pqforge_rejection_audit_source.py").write_text(source)
    scope={"__file__":__file__, "__name__":"__main__"}
    exec(compile(source,__file__,"exec"),scope)

if __name__=="__main__":
    main()
