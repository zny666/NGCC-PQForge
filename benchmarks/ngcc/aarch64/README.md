# AArch64 参考性能

[English](README-en.md)

[完整 CSV](comparison.csv) · [样本与证据](../../data/aarch64/performance.json) · [数据质量](../../data/aarch64/data-quality.md) · [候选索引](../../../vendor/CANDIDATES.md)

`comparison.csv` 收录 119 个候选、589 个参考参数条目和 1707 行操作统计：580 项有成功采样，5 项按范围排除，4 项官方受限。

后端与接口统一为 `Reference_Implementation / reference`。CSV 保留均值、中位数、P95、样本标准差、最小值、最大值和样本数，耗时单位 µs；未测量及受限项的耗时为空。

环境：Apple M4 Pro/macOS，1 线程执行、未硬绑核。实验参数单独标识。

CSV 的 cycles 按 µs × 假定 4.5 GHz × 1000 估算，并非硬件计数器实测。频率及依据见[配置](../../overview-frequencies.json)。

采样方法与限制见[数据质量说明](../../data/aarch64/data-quality.md)。完整操作统计以 CSV 为入口。


## 内存与尺寸数据

同平台的 [参考内存数据](../memory/aarch64/README.md) 与 [参考／优化合并表](../../ngcc-opt-aarch64/memory/comparison.csv)
提供堆工作空间、存活堆、栈水位、原生 RSS 及输出长度。方法见 [内存采集](../../../docs/zh/memory-collection.md)。
