# AArch64 算法内核优化性能

[English](README-en.md)

[完整性能表](COMPARISON.md) · [完整 CSV](comparison.csv) · [结果汇总](SUMMARY.md) · [算法优化说明](evidence/) · [采用源码](../../vendor/ngcc-opt-aarch64/)

性能表收录 116 个候选、572 个参数、2252 行操作统计，每个参数展示当前采用实现的最终测量结果。CSV 保存均值、中位数、P95、标准差、最小值、最大值和样本数，耗时单位为 µs。

实测平台为 Apple M4 Pro/macOS，后端为 `AArch64_Assembly`，单线程、未硬绑核。核心隔离、频率、缓存和温度未固定。各参数的实际样本数见 CSV，采集方法见[性能采集](../../docs/performance-collection.md)。

CSV 中的 `mean_cycles_estimated`、`median_cycles_estimated` 为估算周期数，按对应均值／中位数 µs × 假定 4.5 GHz × 1000 计算。频率依据见[配置](../overview-frequencies.json)；原测量未记录运行时有效频率。

每个算法的优化方法、逐参数接入源码、配对收益与验证范围保存在 `evidence/<候选 ID>/README.md`。完整流程与组件收益在对应说明中分别记录，最终 CSV 保存采用实现的完整流程实测值。

每算法证据目录仅保留 README.md 和 README-en.md，合计大小最多 100 KB（100,000 字节）。完整样本、源码／模块摘要、构建和验证记录保存在工作区外缓存。发布检查命令为 `python3 tools/check_evidence_size.py`。

同平台参考结果见[参考性能表](../ngcc/aarch64/COMPARISON.md)，算法名称与编号见[候选索引](../../vendor/CANDIDATES.md)，优化筛选依据见[国内团队候选筛选](../../docs/domestic-optimization-screening.md)。
