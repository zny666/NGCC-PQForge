# WChain Hash Function（hash-34）优化说明

[English](README-en.md)

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-34/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

WChain V1 将整个压缩过程接入标量汇编，持续维护工作状态并融合消息递推；V2 把两个独立 64 位半部放入 NEON lane，共用轮组织。

汇编入口：[asm/compression.S](../../../../vendor/ngcc-opt-aarch64/hash-34/asm/compression.S)、[asm/compression-v2.S](../../../../vendor/ngcc-opt-aarch64/hash-34/asm/compression-v2.S)。

配置声明的 ISA 要求：。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| WChain-V1-512 | [glue/wchain_c.c](../../../../vendor/ngcc-opt-aarch64/hash-34/glue/wchain_c.c) |
| WChain-V2-1024 | [glue/v2/wchain_c.c](../../../../vendor/ngcc-opt-aarch64/hash-34/glue/v2/wchain_c.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
