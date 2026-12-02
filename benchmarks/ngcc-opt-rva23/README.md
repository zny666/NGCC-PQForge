# RVA23 优化性能

对应 [vendor/ngcc-opt-rva23](../../vendor/ngcc-opt-rva23/) 的目标目录。选定用户态配置为 RVA23U64，优化实现与性能实测待完成。

发布前需在测量证据中明确 RVA23U64 配置，以及实际 CPU、系统、工具链、可选密码扩展和向量长度条件。通用 `riscv64` 平台名称不足以生成 RVA23 结果。

采集后在本目录生成 `COMPARISON.md` 和 `comparison.csv`，并保留同接口 scalar 对照。原始样本放入 `../data/rva23/`，参考 API 结果放入 `../ngcc/rva23/`。

候选名称与编号见 [完整索引](../../vendor/CANDIDATES.md)，现有结果见 [性能入口](../README.md)。
