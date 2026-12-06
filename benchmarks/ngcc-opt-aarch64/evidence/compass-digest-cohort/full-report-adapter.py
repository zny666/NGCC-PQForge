"""Extend the complete audit for independently confirmed COMPASS digests."""
from pathlib import Path
wrapper = Path("/tmp/pqforge_progress_pointwise.py").read_text()
marker = 'exec(compile(source, __file__, "exec"))'
assert wrapper.count(marker) == 1
extension = '''
source = source.replace("import verify_compass_matrix4_evidence as compass_matrix4_report",
    "import verify_compass_matrix4_evidence as compass_matrix4_report\\nimport verify_compass_digest_evidence as digest_report")
marker = '    if d.get("workflow") == "signature-compass-matrix-stream":'
assert source.count(marker) == 1
source = source.replace(marker, """    if d.get("workflow") in ("kem-compass-digest", "signature-compass-digest"):
        try:
            sealed = digest_report.validate(p.parent)
            audit[d["workflow"] + "_release_packages"] += 1
            audit[d["workflow"] + "_preserved_prior_raws"] += sealed["prior_raw_records"]
            audit[d["workflow"] + "_initial_raws"] += sealed["initial_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("COMPASS digest validation failed: " + str(p) + ": " + str(error))
            continue
""" + marker)
source = source.replace('"kem-scloud-pair-transpose", "kem-polarlac-pointwise")',
                        '"kem-scloud-pair-transpose", "kem-polarlac-pointwise", "kem-compass-digest", "signature-compass-digest")')
source = source.replace('if d.get("workflow") in ("kem-scloud-pair-transpose", "kem-polarlac-pointwise", "kem-compass-digest", "signature-compass-digest"):',
                        'if d.get("workflow") in ("kem-scloud-pair-transpose", "kem-polarlac-pointwise"):')
marker = '(OUT/"PROGRESS.md").write_text("\\\\n".join(md),encoding="utf-8")'
assert source.count(marker) == 1
source = source.replace(marker, """
digest_packages = []
for path in sorted(EV.glob("*-digest/publication.json")):
    pub = json.loads(path.read_text())
    if pub["workflow"] in ("kem-compass-digest", "signature-compass-digest"):
        k = pub["candidate_id"], pub["parameter"]
        if matches(k, pub["statistics"]["wall"]["candidate"]["end_to_end"]):
            digest_packages.append((path, pub))
if digest_packages:
    md += ["", "## COMPASS 四路摘要转置", "",
           "签名与 KEM 共八组参数通过独立二次构建、完整 KAT 与实际仓库构建验证。主表直接采用独立复测数据；首轮和实际前序完整证据均保留。", "",
           "| 参数 | 平均耗时下降 | 中位数下降 | 完整证据 |",
           "|---|---:|---:|---|"]
    for path, pub in digest_packages:
        w = pub["statistics"]["wall"]
        gains = {m:100*(1-w["candidate"]["end_to_end"][m]/w["current"]["end_to_end"][m])
                 for m in ("mean_us", "median_us")}
        md.append(f"| {pub['parameter']} | {gains['mean_us']:.2f}% | {gains['median_us']:.2f}% | {link(path.parent/'README.md','完整证据')} |")
""" + marker)
exec(compile(source, __file__, "exec"))
'''
exec(compile(wrapper.replace(marker, extension), __file__, "exec"))
