# Galas Signature Scheme（sign-12）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Galas-160F | 8.53x | 5 |
| Galas-160S | 3.12x | 5 |
| Galas-256F | 11.07x | 5 |
| Galas-256S | 2.53x | 5 |
| Galas-384F | 12.75x | 5 |
| Galas-384S | 3.61x | 5 |
| Galas-512F | 16.99x | 5 |
| Galas-512S | 4.51x | 5 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-12/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

二元域乘法和平方采用 PMULL 无进位乘法，按原域多项式约减；GF(2^n) 与底层 bf 两组接口分别接入对应内核。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/field.S](../../../../vendor/ngcc-opt-aarch64/sign-12/asm/field.S)、[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-12/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_PMULL`、`AdvSIMD`、`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Galas-160S<br>Galas-160F<br>Galas-256S<br>Galas-256F<br>Galas-384S<br>Galas-384F<br>Galas-512S<br>Galas-512F | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-12/auxfunc_asm.c)<br>[bf_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-12/bf_pmull.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-12/drng_asm.c)<br>[gf2n_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-12/gf2n_pmull.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
