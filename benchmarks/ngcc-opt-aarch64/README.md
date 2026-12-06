# AArch64 算法内核优化性能

[完整性能表](COMPARISON.md) · [完整 CSV](comparison.csv) · [结果汇总](SUMMARY.md) · [采用源码](../../vendor/ngcc-opt-aarch64/)

主表收录 114 个候选、552 个参数、2168 行操作统计，每个参数只展示当前采用实现的最终测量结果。CSV 保存均值、中位数、P95、标准差、最小值、最大值和样本数，单位 µs；展示表的耗时单位为 ms。

实测平台为 Apple M4 Pro/macOS，后端为 `AArch64_Assembly`，单线程、未硬绑核。常规测量为每参数 30 个样本 × 3 个批次；部分长耗时参数采用 5 个样本 × 1 个批次，实际样本数见各行。核心隔离、频率、缓存和温度未固定。

当前重点实现包括 Scloud+ 的 SME 矩阵计算、NEON 成对输入转置与 SHAKE 融合；五组 AES 参数使用限定行尾初始化。PolarLAC-256 使用四系数乘法，512/512-Star 使用 NEON 点乘和正逆 NTT。COMPASS-KEM 和 COMPASS-SIG 使用按需四路 SM3 矩阵流及 NEON 摘要转置；KEM-512、SIG-384 使用 NEON 拒绝采样，SIG-128 使用 NEON 范数检查。

Aigis-Sig+ 的 Sig2、Sig3 使用 NEON 完成四路 SM3 输入与输出转置，完整签名流程均值耗时相对于同轮既有实现下降 9.11%、5.37%，中位数下降 5.81%、5.14%。每侧 90 个样本，完整作者 KAT、API/RNG、页边界、ABI、编译依赖及实际主树构建验证通过。Sig1 保持原有参数选择。收益幅度在不同测量轮次中有变化，不能据此保证其他平台或运行条件下的收益。

重点实现经过完整 API、确定性输出与随机数状态对照、数学模型、边界、ABI 和独立构建验证。Scloud+ 与 COMPASS 的相应作者 KAT 通过。PolarLAC 的参考实现原有作者向量不匹配仍存在，KAT 命令返回 2；其验证范围是参考与采用实现的完整生成结果一致，不能据此声明作者 KAT 通过。

全部候选的同平台参考结果见 [参考性能表](../ngcc/aarch64/COMPARISON.md)，名称与编号见 [候选索引](../../vendor/CANDIDATES.md)，采集方法见 [性能采集](../../docs/performance-collection.md)。UVW 和 UVW-KEM 已排除后续采样，表中保留既有数据。

发布内容为采用源码、最终性能表及必要说明。未采纳候选、重复源码快照、系统头文件副本、构建产物、测试驱动、逐命令日志和前序归档保存在工作区外缓存。

采用实现的精简证据按 `evidence/<候选 ID>/` 保存，每算法目录最多 100 KB（100,000 字节，所有参数与子目录合计）。发布检查命令为 `python3 tools/check_evidence_size.py`。

下一批国内团队候选的作者依据、当前性能与切入点见 [优化筛选](../../docs/domestic-optimization-screening.md)。
