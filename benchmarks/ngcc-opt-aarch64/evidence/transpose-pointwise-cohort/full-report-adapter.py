"""Refresh the complete progress audit with the new sealed release workflows."""
from pathlib import Path
import sys
sys.path.insert(0, "/Users/bytedance/dev/PQForge/tools")
source = Path("/tmp/pqforge_progress.py").read_text()
source = source.replace("import verify_scloud_fused_evidence as scloud_fused_report",
    "import verify_scloud_fused_evidence as scloud_fused_report\n"
    "import verify_scloud_transpose_evidence as transpose_report\n"
    "import verify_polarlac_pointwise_evidence as pointwise_report")
marker = '    if d.get("workflow") == "signature-compass-matrix-stream":'
assert source.count(marker) == 1
source = source.replace(marker, '''    if d.get("workflow") in ("kem-scloud-pair-transpose", "kem-polarlac-pointwise"):
        try:
            validator = transpose_report if d["workflow"] == "kem-scloud-pair-transpose" else pointwise_report
            sealed = validator.validate(p.parent)
            audit[d["workflow"] + "_release_packages"] += 1
            audit[d["workflow"] + "_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("Pointwise/transpose release validation failed: " + str(p) + ": " + str(error))
            continue
''' + marker)
old = '("kem-compass-matrix4", "kem-scloud-fused-squeeze", "signature-compass-matrix-stream")'
assert source.count(old) == 1
source = source.replace(old,
    '("kem-compass-matrix4", "kem-scloud-fused-squeeze", "signature-compass-matrix-stream", "kem-scloud-pair-transpose", "kem-polarlac-pointwise")')
marker = '(OUT/"PROGRESS.md").write_text("\\n".join(md),encoding="utf-8")'
assert source.count(marker) == 1
source = source.replace(marker, '''
for pattern, title, explanation in (
    ("*-pair-transpose/publication.json", "Scloud+ 成对矩阵转置",
     "十组 AES/SHAKE 参数采用 NEON 转置准备 SME 输入；首轮及独立重新编译复测均通过。完整提交 KAT 与主树构建验证通过。"),
    ("*-pointwise/publication.json", "PolarLAC 八块并行点乘",
     "512 与 512-Star 采用 NEON 八块并行点乘；保留整数转换、完全别名和部分重叠语义。五侧完整生成 KAT 一致，参考实现原有作者向量不匹配仍存在。")):
    packages = []
    for path in sorted(EV.glob(pattern)):
        pub = json.loads(path.read_text())
        k = pub["candidate_id"], pub["parameter"]
        if matches(k, pub["statistics"]["wall"]["candidate"]["end_to_end"]):
            packages.append((path, pub))
    if packages:
        md += ["", "## " + title, "", explanation, "",
               "| 参数 | 平均耗时下降 | 中位数下降 | 完整证据 |",
               "|---|---:|---:|---|"]
        for path, pub in packages:
            w = pub["statistics"]["wall"]
            gains = {m:100*(1-w["candidate"]["end_to_end"][m]/w["current"]["end_to_end"][m])
                     for m in ("mean_us", "median_us")}
            md.append(f"| {pub['parameter']} | {gains['mean_us']:.2f}% | {gains['median_us']:.2f}% | {link(path.parent/'README.md','完整证据')} |")
''' + marker)
exec(compile(source, __file__, "exec"))
