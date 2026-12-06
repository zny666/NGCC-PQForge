# RVA23 优化性能

对应 [vendor/ngcc-opt-rva23](../../vendor/ngcc-opt-rva23/) 的目标目录。选定用户态配置为 RVA23U64；实测平台为 SpacemiT K3（RVA23U64 子集，VLEN=256）。

**首批实测结果**：kem-35 Scloud+ AES/SM3 家族 10 参数（`RVA23_Assembly`），9/10 达标（端到端 2.58–4.30×，及格 2.5×/期望 3.5×），完整 KAT 通过；[完整 CSV](comparison.csv) · [证据与确认运行](evidence/scloud-plus-aes-sm3/README.md)。SHAKE 家族与其余候选待实现。

发布前需在测量证据中明确 RVA23U64 配置，以及实际 CPU、系统、工具链、可选密码扩展和向量长度条件。通用 `riscv64` 平台名称不足以生成 RVA23 结果。实测平台为 RVA23U64 子集时（当前参考基线实测于 SpacemiT K3，VLEN=256，缺 Zacas/Zabha/Zicclsm），证据须记录 `isa_profile: RVA23U64-subset`、完整 `isa_actual` ISA 字符串与 `isa_deviations` 差异清单；优化内核不得依赖缺失扩展。

采集后在本目录生成 `COMPARISON.md` 和 `comparison.csv`，并保留同接口 scalar 对照。原始样本放入 `../data/rva23/`，参考 API 结果放入 `../ngcc/rva23/`。

候选名称与编号见 [完整索引](../../vendor/CANDIDATES.md)，现有结果见 [性能入口](../README.md)。
