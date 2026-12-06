"""Archive the completed CRT-specific Star candidate, including KAT limitation."""
import json
import shutil
from pathlib import Path
import next_focus_more_attempts_archive as archive
from next_pair import R, save, sha

archive.DEST = R/"benchmarks/ngcc-opt-aarch64/evidence/polarlac-star-crt-attempt"
archive.LANES = (("focus-polarlac-star-crt-r150", "kem-30", "COMPLETED"),)


if __name__ == "__main__":
    archive.main()
    d = archive.DEST
    shutil.copy2(__file__, d/Path(__file__).name)
    shutil.copy2("/tmp/pqforge-polarlac-star-crt.log", d/"cohort.log")
    (d/"README.md").write_text("""# PolarLAC-512-Star CRT 分块打包尝试

完整 KEM 平均耗时降低 0.19%、中位数降低 1.07%，未同时达到至少 1%
的采纳门槛，结果为 HOLD。正式源码及主性能表保持已采用实现。

候选将 base-769 CRT 编码按 20 系数块直接读写；输入输出重叠时回退原实现。
2048 次逐侧整数模型、任意 int16 输入、畸形编码、页面边界与重叠检查，
完整 KEM API 和随机数状态对照、SM3/XOF/DRNG、ABI、ASan/UBSan 和
分配检查通过。三方各 90 个完整流程样本均封存。

本候选生成的完整 KAT 与当前和参考生成结果一致；
三侧 KAT 均存在此前已记录的作者摘要不匹配（退出码 2），
该记录不表述为作者 KAT 验收通过，原始日志与生成文件完整保留。

index.json 将原始路径映射至 SHA256，objects/<SHA256>.gz 保存原始内容。
解压后验证摘要可恢复源码、检查记录、测量和构建日志。
""")
    decision = json.loads((d/"decision.json").read_text())
    decision["kat_scope"] = "Generated candidate/current/reference identical; submitted manifest mismatch on all three sides (exit 2)."
    save(d/"decision.json", decision)
    save(d/"manifest.json", {str(p.relative_to(d)): sha(p) for p in d.rglob("*") if p.is_file() and p.name != "manifest.json"})
    print("POLARLAC STAR CRT HOLD ARCHIVED", flush=True)
