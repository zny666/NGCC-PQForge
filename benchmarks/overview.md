# 三平台性能 Overview CSV 说明

[English](overview-en.md)

[完整 CSV](overview.csv) · [各平台数据入口](README.md)

`overview.csv` 将各平台的参考性能与当前采用优化性能按同一操作对齐，用于查看平台内的优化倍数和跨平台测量结果。当前覆盖 119 个候选、589 个参数、2295 行操作，共 22 列。

前 7 列为 `category`、`candidate_id`、`algorithm`、`parameter`、`backend`、`api`、`operation`，沿用参考表标识。数据按候选编号、参数、接口和操作对齐，`backend` 为 `Reference_Implementation`。

随后分别是 `aarch64`、`rva23`、`x86_64` 的 5 列：`baseline_us` 为参考均值，`best_us` 为当前采用优化实现的均值，`speedup` 为两者之比；`baseline_cycles_estimated` 和 `best_cycles_estimated` 为对应估算周期数。耗时单位 µs，倍数以 x 为后缀，小于 1 表示采用实现比参考基线慢。`best_us` 使用均值，单次最小耗时见各平台 CSV 的 `min_us`。

缺少实测、被排除或受限的数值留空；参考或优化均值缺失、优化均值为零时，倍数留空。x86_64 当前尚未发布实测数据。

`end_to_end` 对 KEM 汇总 keygen、encaps、decaps，对签名汇总 keygen、sign、verify；密钥交换取 complete_protocol，哈希取 hash。优化 CSV 已有 end_to_end 时直接使用，缺失时按上述规则汇总；必要操作缺失时留空。

估算周期数 = 均值 µs × 频率 GHz × 1000，四舍五入到整数。ARM 使用 M4 Pro 性能核的假定 4.5 GHz，RVA23 使用 K3 记录的 2.2 GHz；频率与依据见[配置](overview-frequencies.json)。这些值是频率估算，原测量未记录硬件周期数，ARM 也未绑核或记录有效频率。

数据来自各平台的参考 CSV 和采用优化 CSV，入口见[性能目录](README.md)。各平台使用自己的参考基线，采样条件可能不同；具体改动的配对收益与验证范围见对应算法的 evidence 说明。

生成命令：`python3 tools/generate_benchmark_overview.py`。`python3 tools/generate_optimized_comparison.py` 也会同步更新 CSV 和本说明。


## 内存与尺寸入口

[AArch64 内存与尺寸合并表](ngcc-opt-aarch64/memory/comparison.csv) 提供两侧资源用量与输出长度，
其统计口径见 [内存采集说明](../docs/zh/memory-collection.md)。
