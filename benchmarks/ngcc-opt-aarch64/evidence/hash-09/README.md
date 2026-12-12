# Eijen Hash Function（hash-09）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Eijen-1024 | 2.85x | 90 |
| Eijen-256 | 2.66x | 90 |
| Eijen-384 | 3.53x | 90 |
| Eijen-512 | 3.08x | 90 |
| Eijen-768 | 2.57x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-09/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

将置换改为 NEON 向量加法与状态重排，EOR3 合并三项异或，XAR 融合异或和旋转；LD4/ST4 接入交错状态布局。

汇编入口：[asm/permutation.S](../../../../vendor/ngcc-opt-aarch64/hash-09/asm/permutation.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Eijen-256 | [glue/Eijen-256/eijen_ref.c](../../../../vendor/ngcc-opt-aarch64/hash-09/glue/Eijen-256/eijen_ref.c) |
| Eijen-384 | [glue/Eijen-384/eijen_ref.c](../../../../vendor/ngcc-opt-aarch64/hash-09/glue/Eijen-384/eijen_ref.c) |
| Eijen-512 | [glue/Eijen-512/eijen_ref.c](../../../../vendor/ngcc-opt-aarch64/hash-09/glue/Eijen-512/eijen_ref.c) |
| Eijen-768 | [glue/Eijen-768/eijen_ref.c](../../../../vendor/ngcc-opt-aarch64/hash-09/glue/Eijen-768/eijen_ref.c) |
| Eijen-1024 | [glue/Eijen-1024/eijen_ref.c](../../../../vendor/ngcc-opt-aarch64/hash-09/glue/Eijen-1024/eijen_ref.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
