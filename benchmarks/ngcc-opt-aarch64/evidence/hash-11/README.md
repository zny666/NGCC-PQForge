# Garnet（hash-11）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Garnet_1024 | 2.86x | 90 |
| Garnet_1024_DM4x4 | 2.71x | 90 |
| Garnet_512_Cap1024 | 2.69x | 90 |
| Garnet_512_Cap512 | 2.63x | 90 |
| Garnet_512_Cap640 | 2.30x | 90 |
| Garnet_512_Cap768 | 2.87x | 90 |
| Garnet_512_Cap896 | 2.76x | 90 |
| Garnet_768 | 2.63x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-11/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

用 AESE/AESMC 加速原生 AES 轮，零轮密钥执行轮变换后再异或算法轮密钥；宽状态的混合仍按原轮结构组织。

汇编入口：[asm/aes.S](../../../../vendor/ngcc-opt-aarch64/hash-11/asm/aes.S)。

配置声明的 ISA 要求：`FEAT_AES`、`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Garnet_512_Cap512 | [Garnet_1024.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_1024.c)<br>[Garnet_512_512.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_512_512.c)<br>[Garnet_768.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_768.c) |
| Garnet_512_Cap640 | [Garnet_1024.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_1024.c)<br>[Garnet_512_640.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_512_640.c)<br>[Garnet_768.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_768.c) |
| Garnet_512_Cap768 | [Garnet_1024.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_1024.c)<br>[Garnet_512_768.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_512_768.c)<br>[Garnet_768.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_768.c) |
| Garnet_512_Cap896 | [Garnet_1024.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_1024.c)<br>[Garnet_512_896.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_512_896.c)<br>[Garnet_768.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_768.c) |
| Garnet_512_Cap1024<br>Garnet_768<br>Garnet_1024<br>Garnet_1024_DM4x4 | [Garnet_1024.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_1024.c)<br>[Garnet_512.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_512.c)<br>[Garnet_768.c](../../../../vendor/ngcc-opt-aarch64/hash-11/Garnet_768.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
