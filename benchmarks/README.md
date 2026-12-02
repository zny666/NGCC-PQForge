# 性能数据

**查看完整的 [119 个候选性能对比表](COMPARISON.md)，或下载 [完整对比 CSV](comparison.csv)。**

主表覆盖 119 个候选、619 个参数/后端/接口条目，涵盖 KEM、签名、密钥交换和哈希。610 项有成功采样，5 项按范围排除，4 项为 Phoenix 官方受限参数；排除和受限项同样保留在表中。

Markdown 表中每个耗时单元格为“均值 / 中位数”，均值放在前，单位 ms。CSV 包含全部操作，保留均值、中位数、P95、标准差、最大/最小值、样本数、输入长度、后端、接口和来源，耗时单位 µs。

四个完成追加复测的条目采用三批合计 90 次测量，明确标记为 `20261203-recheck-3x30`，其他条目沿用原基线。Scloud+ 固定输入对照独立保留，没有混入普通新密钥采样。

原始数据与核对依据：

- [全量原始样本及来源证据](results/20261202-macos-reference/performance.json)
- [原始数据质量核对](results/20261202-macos-reference/data-quality.md)
- [追加复测与成对 CPU 时间](results/20261203-macos-recheck/README.md)

环境为 Apple M4 Pro/macOS，单线程执行、未硬绑核。UVW 签名三参数和两组 TRINE-512 仅保留源码及功能验证；四个官方 Phoenix 宽输出参数受限，独立实验参数另行标识。详细口径见 [性能采集说明](../docs/performance-collection.md)。

生成主表：`python3 tools/generate_performance_comparison.py`。旧 Scloud+/Frost 局部性能表已移出当前仓库目录；日志、进程记录、失效样本和历史局部表保存在工作区外的本地缓存。
