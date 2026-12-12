# MORNING-Scabbard（kem-24）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| scabbard128 | 1.69x | 30 |
| scabbard256 | 2.01x | 30 |
| scabbard512 | 2.80x | 30 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-24/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

Scabbard 的 Toom 求值、点乘累加和结果折回接入 NEON 汇编；所有操作按模 2^16 回绕，polyvec 另组织批量 pseudoXOF。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/arithmetic.S](../../../../vendor/ngcc-opt-aarch64/kem-24/asm/arithmetic.S)、[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-24/asm/sm3.S)。

配置声明的 ISA 要求：`AdvSIMD`、`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| scabbard128<br>scabbard256<br>scabbard512 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-24/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-24/glue/drng.c)<br>[glue/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-24/glue/poly.c)<br>[glue/polyvec.c](../../../../vendor/ngcc-opt-aarch64/kem-24/glue/polyvec.c)<br>[glue/xof_batch.c](../../../../vendor/ngcc-opt-aarch64/kem-24/glue/xof_batch.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
