# The ZC-DMC Hash Function（hash-31）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| ZC-DMC-1280-1024 | 1.60x | 90 |
| ZC-DMC-1280-512 | 1.67x | 90 |
| ZC-DMC-1280-768 | 1.62x | 90 |
| ZC-DMC-1536-1024 | 1.50x | 90 |
| ZC-DMC-1536-512 | 1.56x | 90 |
| ZC-DMC-1536-768 | 1.65x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-31/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

1280 位 ZuD 全轮状态驻留标量寄存器；1536 位提供 24 lane NEON 通用路径及固定 6/12 轮入口，通过 rho 寄存器分组和两条 XAR 的 theta 计算减少状态搬移。

汇编入口：[asm/rounds.S](../../../../vendor/ngcc-opt-aarch64/hash-31/asm/rounds.S)、[asm/rounds1536.S](../../../../vendor/ngcc-opt-aarch64/hash-31/asm/rounds1536.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| ZC-DMC-1280-512<br>ZC-DMC-1280-768<br>ZC-DMC-1280-1024 | [glue/plain/ZuD1280-plain.c](../../../../vendor/ngcc-opt-aarch64/hash-31/glue/plain/ZuD1280-plain.c) |
| ZC-DMC-1536-512<br>ZC-DMC-1536-768<br>ZC-DMC-1536-1024 | [glue/1536/plain/ZuD1536-plain.c](../../../../vendor/ngcc-opt-aarch64/hash-31/glue/1536/plain/ZuD1536-plain.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
