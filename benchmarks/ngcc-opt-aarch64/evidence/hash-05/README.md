# Cryptographic Hash Algorithm uHash（hash-05）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| uHash-1024 | 6.73x | 90 |
| uHash-512 | 6.06x | 90 |
| uHash-768 | 6.71x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-05/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

将密码轮和半字节置换改为 NEON 汇编；TBL 并行执行 S-box 与 nibble 重排，移位和按位操作组合高低半字节。

汇编入口：[asm/cipher.S](../../../../vendor/ngcc-opt-aarch64/hash-05/asm/cipher.S)。

配置声明的 ISA 要求：。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| uHash-512<br>uHash-768<br>uHash-1024 | [hash_asm.c](../../../../vendor/ngcc-opt-aarch64/hash-05/hash_asm.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
