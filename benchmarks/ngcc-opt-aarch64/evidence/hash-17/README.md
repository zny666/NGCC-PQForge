# MasterCube（hash-17）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| MasterCube-1024 | 4.88x | 90 |
| MasterCube-512 | 7.50x | 90 |
| MasterCube-768 | 5.72x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-17/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

完整 1536 位状态使用向量寄存器组织；CrossMixs 在两组寄存器间交替计算，编译期选择 SHA3 Boolean 融合路径。

汇编入口：[asm/mastercube.S](../../../../vendor/ngcc-opt-aarch64/hash-17/asm/mastercube.S)。

配置声明的 ISA 要求：`AdvSIMD`、`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| MasterCube-512 | [MasterCube-512.c](../../../../vendor/ngcc-opt-aarch64/hash-17/MasterCube-512.c) |
| MasterCube-768 | [MasterCube-768.c](../../../../vendor/ngcc-opt-aarch64/hash-17/MasterCube-768.c) |
| MasterCube-1024 | [MasterCube-1024.c](../../../../vendor/ngcc-opt-aarch64/hash-17/MasterCube-1024.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
