# 性能数据

**查看 [全部 119 个候选参考 baseline](COMPARISON.md)、[参考 CSV](comparison.csv)，以及[按架构划分的优化表](optimized/README.md)。**

主表只包含 Reference_Implementation / reference：119 个候选、589 个参考参数条目，覆盖 KEM、签名、密钥交换和哈希。580 项有成功采样，5 项按范围排除，4 项为官方受限参数，所有参考条目均保留。

ARM64 优化表包含 Scloud+ 的 5 组参数，分别对比 scalar / NEON 的 native 与 EVP 接口，共 20 个条目、60 个操作统计。Frost 当前只有 scalar，其集成样本保留在证据文件中。x86_64 和 RISC-V 结果待各自架构实测后单独成表。

耗时单元格为“均值 / 中位数”，均值放在前，单位 ms。CSV 保留全部操作的均值、中位数、P95、标准差、最大/最小值、样本数、后端、接口及计时精度，耗时单位 µs。

主表和优化表直接从唯一的 [最终样本与证据](results/final/performance.json) 生成，确认后的数据已替换对应条目。测量质量说明见 [数据质量](results/final/data-quality.md)。

环境：Apple M4 Pro/macOS，单线程执行、未硬绑核。实验参数明确标注，详细口径见 [采集说明](../docs/performance-collection.md)。

测试入口：`python3 tools/performance.py baseline --id kem-01`；优化测试：`python3 tools/performance.py optimized --id kem-35`。完整用法见[采集说明](../docs/performance-collection.md)。

生成全部发布表：`python3 tools/generate_performance_comparison.py`。完整日志、进程记录、被替换的数据和固定输入对照留在工作区外的本地缓存。
