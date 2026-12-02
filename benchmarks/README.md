# 性能数据

**查看 [全部 119 个候选性能对比表](COMPARISON.md)，或下载 [完整 CSV](comparison.csv)。**

只展示一份最终结果：119 个候选、619 个参数/后端/接口条目，覆盖 KEM、签名、密钥交换和哈希。610 项有成功采样，5 项按范围排除，4 项为官方受限参数，所有条目均保留在主表中。

耗时单元格为“均值 / 中位数”，均值放在前，单位 ms。CSV 保留全部操作的均值、中位数、P95、标准差、最大/最小值、样本数、后端、接口及计时精度，耗时单位 µs。

主表直接从唯一的 [最终样本与证据](results/final/performance.json) 生成，确认后的数据已替换对应条目。测量质量说明见 [数据质量](results/final/data-quality.md)。

环境：Apple M4 Pro/macOS，单线程执行、未硬绑核。实验参数明确标注，详细口径见 [采集说明](../docs/performance-collection.md)。

生成主表：`python3 tools/generate_performance_comparison.py`。完整日志、进程记录、被替换的数据和固定输入对照留在工作区外的本地缓存。
