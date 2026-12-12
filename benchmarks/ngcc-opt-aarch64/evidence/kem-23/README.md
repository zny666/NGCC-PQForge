# Mito（kem-23）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Mito-1-128 | 11.41x | 30 |
| Mito-1-256 | 18.47x | 30 |
| Mito-1-512 | 26.08x | 30 |
| Mito-1-E-128 | 10.65x | 30 |
| Mito-1-E-256 | 16.94x | 30 |
| Mito-1-E-512 | 26.95x | 30 |
| Mito-2-E-128 | 13.74x | 30 |
| Mito-2-E-256 | 19.12x | 30 |
| Mito-2-E-512 | 32.54x | 30 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-23/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

GF(2) 多项式乘法采用字级 Karatsuba，基例由 PMULL schoolbook 汇编实现；最终按 X^PARAM_N−1 折回。单路 SM3 消息调度与轮计算交错。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-23/asm/sm3.S)、[asm/gf2x_pmull.S](../../../../vendor/ngcc-opt-aarch64/kem-23/asm/gf2x_pmull.S)。

配置声明的 ISA 要求：`AdvSIMD`、`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Mito-1-128<br>Mito-1-256<br>Mito-1-512<br>Mito-1-E-128<br>Mito-1-E-256<br>Mito-1-E-512<br>Mito-2-E-128<br>Mito-2-E-256<br>Mito-2-E-512 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-23/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-23/drng_asm.c)<br>[glue/gf2x_pmull.c](../../../../vendor/ngcc-opt-aarch64/kem-23/glue/gf2x_pmull.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
