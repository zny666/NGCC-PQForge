# Lore（kem-19）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Lore-SHAKE-L1 | 1.55x | 30 |
| Lore-SHAKE-L2 | 1.17x | 30 |
| Lore-SHAKE-L3 | 1.12x | 30 |
| Lore-SHAKE-L4 | 1.06x | 30 |
| Lore-SM3-L1 | 1.71x | 30 |
| Lore-SM3-L2 | 1.56x | 30 |
| Lore-SM3-L3 | 2.05x | 30 |
| Lore-SM3-L4 | 2.61x | 30 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-19/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

Lore 的 NTT 接入 NEON 蝶形；低位卷积以 16 路 8 位 lane 累加，较大乘法保留 Karatsuba/Toom 组织；SHAKE 路径使用寄存器驻留 Keccak 与 EOR3/XAR/BCAX。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-19/asm/sm3.S)、[asm/keccak.S](../../../../vendor/ngcc-opt-aarch64/kem-19/asm/keccak.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Lore-SHAKE-L1 | [glue/Lore-SHAKE-L1/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L1/auxfunc.c)<br>[glue/Lore-SHAKE-L1/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L1/drng.c)<br>[glue/Lore-SHAKE-L1/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L1/poly.c)<br>[glue/fips202.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/fips202.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/ntt.c)<br>[glue/toomcook.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/toomcook.c) |
| Lore-SHAKE-L2 | [glue/Lore-SHAKE-L2/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L2/auxfunc.c)<br>[glue/Lore-SHAKE-L2/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L2/drng.c)<br>[glue/Lore-SHAKE-L2/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L2/poly.c)<br>[glue/fips202.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/fips202.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/ntt.c)<br>[glue/toomcook.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/toomcook.c) |
| Lore-SHAKE-L3 | [glue/Lore-SHAKE-L3/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L3/auxfunc.c)<br>[glue/Lore-SHAKE-L3/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L3/drng.c)<br>[glue/Lore-SHAKE-L3/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L3/poly.c)<br>[glue/fips202.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/fips202.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/ntt.c)<br>[glue/toomcook.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/toomcook.c) |
| Lore-SHAKE-L4 | [glue/Lore-SHAKE-L4/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L4/auxfunc.c)<br>[glue/Lore-SHAKE-L4/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L4/drng.c)<br>[glue/Lore-SHAKE-L4/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SHAKE-L4/poly.c)<br>[glue/fips202.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/fips202.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/ntt.c)<br>[glue/toomcook.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/toomcook.c) |
| Lore-SM3-L1 | [glue/Lore-SM3-L1/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L1/auxfunc.c)<br>[glue/Lore-SM3-L1/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L1/drng.c)<br>[glue/Lore-SM3-L1/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L1/poly.c)<br>[glue/lore_sm3_wrapper.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/lore_sm3_wrapper.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/ntt.c)<br>[glue/sm3_batch.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/sm3_batch.c)<br>[glue/toomcook.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/toomcook.c) |
| Lore-SM3-L2 | [glue/Lore-SM3-L2/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L2/auxfunc.c)<br>[glue/Lore-SM3-L2/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L2/drng.c)<br>[glue/Lore-SM3-L2/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L2/poly.c)<br>[glue/lore_sm3_wrapper.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/lore_sm3_wrapper.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/ntt.c)<br>[glue/sm3_batch.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/sm3_batch.c)<br>[glue/toomcook.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/toomcook.c) |
| Lore-SM3-L3 | [glue/Lore-SM3-L3/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L3/auxfunc.c)<br>[glue/Lore-SM3-L3/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L3/drng.c)<br>[glue/Lore-SM3-L3/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L3/poly.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/ntt.c)<br>[glue/sm3_batch.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/sm3_batch.c)<br>[glue/sm3_xof.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/sm3_xof.c)<br>[glue/toomcook.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/toomcook.c) |
| Lore-SM3-L4 | [glue/Lore-SM3-L4/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L4/auxfunc.c)<br>[glue/Lore-SM3-L4/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L4/drng.c)<br>[glue/Lore-SM3-L4/poly.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/Lore-SM3-L4/poly.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/ntt.c)<br>[glue/sm3_batch.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/sm3_batch.c)<br>[glue/sm3_xof.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/sm3_xof.c)<br>[glue/toomcook.c](../../../../vendor/ngcc-opt-aarch64/kem-19/glue/toomcook.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
