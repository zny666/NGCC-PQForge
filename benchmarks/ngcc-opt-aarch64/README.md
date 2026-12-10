# AArch64 算法内核优化性能

[English](README-en.md)

[完整 CSV](comparison.csv) · [算法优化说明](evidence) · [采用源码](../../vendor/ngcc-opt-aarch64)

`comparison.csv` 收录 118 个候选、576 个参数、2262 行操作统计，保存每个参数当前采用实现的最终测量结果。每行标明类别、候选编号、算法、参数、后端、接口和操作，以及均值、中位数、P95、标准差、最小值、最大值和样本数。耗时单位为 µs。

实测平台为 Apple M4 Pro/macOS，后端为 `AArch64_Assembly`，单线程、未硬绑核。核心隔离、频率、缓存和温度未固定。各参数的实际样本数见 CSV，采集方法见[性能采集](../../docs/zh/performance-collection.md)。

CSV 中的 `mean_cycles_estimated`、`median_cycles_estimated` 为估算周期数，按对应均值／中位数 µs × 假定 4.5 GHz × 1000 计算。频率依据见[配置](../overview-frequencies.json)；原测量未记录运行时有效频率。

每个算法的优化方法、逐参数接入源码、配对收益与验证范围保存在 `evidence/<候选 ID>/README.md`。完整流程与组件收益在对应说明中分别记录，最终 CSV 保存采用实现的完整流程实测值。

每算法证据目录仅保留 `README.md` 与 `README-en.md`，两种语言文件的总大小最多 100 KB（100,000 字节）。完整样本、源码／模块摘要、构建和验证记录保存在工作区外缓存。发布检查命令为 `python3 tools/check_evidence_size.py`。

同平台参考结果见[参考 CSV](../ngcc/aarch64/comparison.csv)与[精简说明](../ngcc/aarch64/README.md)，算法名称与编号见[候选索引](../../vendor/CANDIDATES.md)，接入方法与平台约束见[优化说明](../../docs/zh/optimization.md)。


## 内存与尺寸数据

**[合并大表](memory/comparison.csv)** 在每个配置行列出参考与优化的内存、尺寸、状态及差值。
[memory 目录](memory/README.md) 保存优化模块与操作数据、两侧尺寸明细、状态、汇总和可重建样本。
[参考内存目录](../ngcc/memory/aarch64/README.md) 提供参考侧数据；方法见 [内存采集](../../docs/zh/memory-collection.md)。
