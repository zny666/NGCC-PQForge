# MAMBA-Frost（kem-20）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| MAMBA-Frost-128 | 11.01x | 90 |
| MAMBA-Frost-192 | 11.55x | 90 |
| MAMBA-Frost-256 | 12.74x | 90 |
| MAMBA-Frost-384 | 13.81x | 90 |
| MAMBA-Frost-512 | 9.41x | 90 |
| MAMBA-Frost-CC-128 | 10.42x | 90 |
| MAMBA-Frost-CC-192 | 11.57x | 90 |
| MAMBA-Frost-CC-256 | 12.97x | 90 |
| MAMBA-Frost-CC-384 | 14.03x | 90 |
| MAMBA-Frost-CC-512 | 11.67x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-20/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

Frost 矩阵计算用 NEON 低半字乘加，在 Z/(2^16) 中累加并保留截断；AES 参数通过硬件 AES 轮生成对应数据。

汇编入口：[asm/aes.S](../../../../vendor/ngcc-opt-aarch64/kem-20/asm/aes.S)、[asm/matrix.S](../../../../vendor/ngcc-opt-aarch64/kem-20/asm/matrix.S)。

配置声明的 ISA 要求：`AdvSIMD`、`FEAT_AES`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| MAMBA-Frost-128 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frost128.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frost128.c) |
| MAMBA-Frost-192 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frost192.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frost192.c) |
| MAMBA-Frost-256 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frost256.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frost256.c) |
| MAMBA-Frost-384 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frost384.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frost384.c) |
| MAMBA-Frost-512 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frost512.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frost512.c) |
| MAMBA-Frost-CC-128 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frostcc128.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frostcc128.c) |
| MAMBA-Frost-CC-192 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frostcc192.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frostcc192.c) |
| MAMBA-Frost-CC-256 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frostcc256.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frostcc256.c) |
| MAMBA-Frost-CC-384 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frostcc384.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frostcc384.c) |
| MAMBA-Frost-CC-512 | [glue/aes.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/aes.c)<br>[glue/frostcc512.c](../../../../vendor/ngcc-opt-aarch64/kem-20/glue/frostcc512.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
