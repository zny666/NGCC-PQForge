# Mozi Hash Function（hash-20）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| MOZI-1024 | 4.46x | 90 |
| MOZI-384 | 4.62x | 90 |
| MOZI-384-XOF-1024 | 4.61x | 90 |
| MOZI-384-XOF-2048 | 4.72x | 90 |
| MOZI-384-XOF-256 | 5.90x | 90 |
| MOZI-512 | 4.40x | 90 |
| MOZI-512-XOF-1024 | 3.74x | 90 |
| MOZI-512-XOF-2048 | 3.40x | 90 |
| MOZI-512-XOF-256 | 4.14x | 90 |
| MOZI-768 | 4.22x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-20/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

使用固定状态布局的 AdvSIMD 核心，MDS 旋转通过编译期寄存器路由实现；EOR3 与向量 Boolean 运算合并混合步骤。

汇编入口：[asm/mozi.S](../../../../vendor/ngcc-opt-aarch64/hash-20/asm/mozi.S)。

配置声明的 ISA 要求：`AdvSIMD`、`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| MOZI-384 | [MOZI-384.c](../../../../vendor/ngcc-opt-aarch64/hash-20/MOZI-384.c) |
| MOZI-512 | [MOZI-512.c](../../../../vendor/ngcc-opt-aarch64/hash-20/MOZI-512.c) |
| MOZI-768 | [MOZI-768.c](../../../../vendor/ngcc-opt-aarch64/hash-20/MOZI-768.c) |
| MOZI-1024 | [MOZI-1024.c](../../../../vendor/ngcc-opt-aarch64/hash-20/MOZI-1024.c) |
| MOZI-384-XOF-256<br>MOZI-384-XOF-1024<br>MOZI-384-XOF-2048 | [MOZI-384-XOF.c](../../../../vendor/ngcc-opt-aarch64/hash-20/MOZI-384-XOF.c) |
| MOZI-512-XOF-256<br>MOZI-512-XOF-1024<br>MOZI-512-XOF-2048 | [MOZI-512-XOF.c](../../../../vendor/ngcc-opt-aarch64/hash-20/MOZI-512-XOF.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
