# DTRU（kem-14）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| DTRU-1024 | 1.26x | 90 |
| DTRU-1024-PACK_PK | 1.07x | 90 |
| DTRU-1536 | 1.17x | 90 |
| DTRU-1536-PACK_PK | 1.13x | 90 |
| DTRU-2048 | 1.35x | 90 |
| DTRU-2048-PACK_PK | 1.12x | 90 |
| DTRU-648 | 1.40x | 90 |
| DTRU-648-PACK_PK | 1.11x | 90 |
| DTRU-768 | 1.72x | 90 |
| DTRU-768-PACK_PK | 0.89x | 90 |
| DTRU-Light | 1.19x | 90 |
| DTRU-Prime | 1.07x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-14/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

按参数接入八路 16 位正逆蝶形、混合 radix 阶段和多项式乘法；DTRU-Prime 另用 32 位内核。各路径保持原变换表、约减与截断点。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-14/asm/sm3.S)、[asm/butterfly16.S](../../../../vendor/ngcc-opt-aarch64/kem-14/asm/butterfly16.S)、[asm/arithmetic.S](../../../../vendor/ngcc-opt-aarch64/kem-14/asm/arithmetic.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| DTRU-648 | [glue/DTRU-648/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-648/auxfunc.c)<br>[glue/DTRU-648/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-648/drng.c)<br>[glue/DTRU-648/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-648/ntt.c) |
| DTRU-768 | [glue/DTRU-768/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-768/auxfunc.c)<br>[glue/DTRU-768/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-768/drng.c)<br>[glue/DTRU-768/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-768/ntt.c) |
| DTRU-1024 | [glue/DTRU-1024/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1024/auxfunc.c)<br>[glue/DTRU-1024/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1024/drng.c)<br>[glue/DTRU-1024/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1024/ntt.c) |
| DTRU-1536 | [glue/DTRU-1536/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1536/auxfunc.c)<br>[glue/DTRU-1536/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1536/drng.c)<br>[glue/DTRU-1536/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1536/ntt.c) |
| DTRU-2048 | [glue/DTRU-2048/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-2048/auxfunc.c)<br>[glue/DTRU-2048/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-2048/drng.c)<br>[glue/DTRU-2048/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-2048/ntt.c) |
| DTRU-Light | [glue/DTRU-Light/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-Light/auxfunc.c)<br>[glue/DTRU-Light/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-Light/drng.c)<br>[glue/DTRU-Light/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-Light/ntt.c) |
| DTRU-Prime | [glue/DTRU-Prime/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-Prime/auxfunc.c)<br>[glue/DTRU-Prime/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-Prime/drng.c)<br>[glue/DTRU-Prime/radix_ntt_n1087.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-Prime/radix_ntt_n1087.c) |
| DTRU-648-PACK_PK | [glue/DTRU-648-PACK_PK/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-648-PACK_PK/auxfunc.c)<br>[glue/DTRU-648-PACK_PK/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-648-PACK_PK/drng.c)<br>[glue/DTRU-648/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-648/ntt.c) |
| DTRU-768-PACK_PK | [glue/DTRU-768-PACK_PK/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-768-PACK_PK/auxfunc.c)<br>[glue/DTRU-768-PACK_PK/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-768-PACK_PK/drng.c)<br>[glue/DTRU-768/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-768/ntt.c) |
| DTRU-1024-PACK_PK | [glue/DTRU-1024-PACK_PK/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1024-PACK_PK/auxfunc.c)<br>[glue/DTRU-1024-PACK_PK/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1024-PACK_PK/drng.c)<br>[glue/DTRU-1024/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1024/ntt.c) |
| DTRU-1536-PACK_PK | [glue/DTRU-1536-PACK_PK/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1536-PACK_PK/auxfunc.c)<br>[glue/DTRU-1536-PACK_PK/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1536-PACK_PK/drng.c)<br>[glue/DTRU-1536/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-1536/ntt.c) |
| DTRU-2048-PACK_PK | [glue/DTRU-2048-PACK_PK/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-2048-PACK_PK/auxfunc.c)<br>[glue/DTRU-2048-PACK_PK/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-2048-PACK_PK/drng.c)<br>[glue/DTRU-2048/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-2048/ntt.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
