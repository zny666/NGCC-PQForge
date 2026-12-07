# RVA23 算法内核优化性能

[完整性能表](COMPARISON.md) · [完整 CSV](comparison.csv) · [结果汇总](SUMMARY.md) · [算法优化说明](evidence/) · [采用源码](../../vendor/ngcc-opt-rva23/)

性能表收录 44 个候选、195 个参数、769 行操作统计，每个参数保存当前采用实现的最终测量结果。当前采用结果以 [CSV](comparison.csv) 为准，保存均值、中位数、P95、标准差、最小值、最大值和样本数，耗时单位为 µs；逐参数收益与验证范围见各算法 [evidence](evidence/) 说明。

实测平台为 SpacemiT K3（RVA23U64 子集，VLEN=256，无 Zacas/Zabha/Zicclsm），后端为 `RVA23_Assembly`，cpu2 严格绑核、测前核验 2.2GHz 定频，kernel 6.18.3，Bianbu gcc 15.2.0 板上原生构建，`CLOCK_MONOTONIC_RAW` 分辨率 1 ns。每参数 30 样本 × 3 批次（长耗时算法按组件约定缩减样本），AB/BA 交替、单进程，逐样本核对正确性和确定性公开输出，确认运行期间板上无其他计算负载；多任务并行数据标为探索结果。采集方法见[性能采集](../../docs/performance-collection.md)，RVA23 优化约定与 K3 实测 quirks 见 [rva23-optimization](../../docs/rva23-optimization.md)。

每个算法的优化方法、逐参数接入源码与验证范围保存在 `evidence/<候选 ID>/README.md`。每算法证据目录仅保留 README，总大小最多 100 KB（100,000 字节）。完整样本、源码／模块摘要、构建和验证记录保存在工作区外缓存。发布检查命令为 `python3 tools/check_evidence_size.py`。

同平台参考结果见[参考性能表](../ngcc/rva23/COMPARISON.md)，算法名称与编号见[候选索引](../../vendor/CANDIDATES.md)。

发布前需在测量证据中明确 RVA23U64 配置，以及实际 CPU、系统、工具链、可选密码扩展和向量长度条件。通用 `riscv64` 平台名称不足以生成 RVA23 结果。实测平台为 RVA23U64 子集时（当前参考基线实测于 SpacemiT K3，VLEN=256，缺 Zacas/Zabha/Zicclsm），证据须记录 `isa_profile: RVA23U64-subset`、完整 `isa_actual` ISA 字符串与 `isa_deviations` 差异清单；优化内核不得依赖缺失扩展。

本目录保存当前采用实现的 `COMPARISON.md` 和 `comparison.csv`。参考 API 结果放入 `../ngcc/rva23/`。完整原始样本、构建记录、源码与二进制快照及 KAT 生成向量保存在工作区外缓存；仓库保留采用源码、最终统计和必要说明。

候选名称与编号见 [完整索引](../../vendor/CANDIDATES.md)，现有结果见 [性能入口](../README.md)。

采用实现的精简证据按 `evidence/<候选 ID>/` 保存，每算法目录最多 100 KB（100,000 字节，所有参数与子目录合计）。发布检查命令为 `python3 tools/check_evidence_size.py`。
