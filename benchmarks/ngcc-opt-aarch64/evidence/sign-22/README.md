# Rhyme（sign-22）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Rhyme-SHAKE-128 | 5.32x | 30 |
| Rhyme-SHAKE-256 | 4.13x | 30 |
| Rhyme-SHAKE-384 | 2.71x | 30 |
| Rhyme-SHAKE-512 | 3.31x | 30 |
| Rhyme-SM3-128 | 3.76x | 30 |
| Rhyme-SM3-256 | 3.44x | 30 |
| Rhyme-SM3-384 | 2.41x | 30 |
| Rhyme-SM3-512 | 2.80x | 30 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-22/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

密钥生成 NTT 用 Barrett 替代蝶形中的 64 位余数，预生成并按素数缓存 twiddle；高斯消元按列批量求逆，将逐 NTT 点的求逆合并为每列一次。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-22/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Rhyme-SHAKE-128 | [glue/Rhyme-SHAKE-128/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SHAKE-128/auxfunc.c)<br>[glue/Rhyme-SHAKE-128/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SHAKE-128/drng.c)<br>[glue/keygen/kg_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_ntt.c)<br>[glue/keygen/kg_solver.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_solver.c)<br>[glue/keygen/kg_zint.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_zint.c) |
| Rhyme-SHAKE-256 | [glue/Rhyme-SHAKE-256/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SHAKE-256/auxfunc.c)<br>[glue/Rhyme-SHAKE-256/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SHAKE-256/drng.c)<br>[glue/keygen/kg_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_ntt.c)<br>[glue/keygen/kg_solver.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_solver.c)<br>[glue/keygen/kg_zint.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_zint.c) |
| Rhyme-SHAKE-384 | [glue/Rhyme-SHAKE-384/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SHAKE-384/auxfunc.c)<br>[glue/Rhyme-SHAKE-384/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SHAKE-384/drng.c)<br>[glue/keygen/kg_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_ntt.c)<br>[glue/keygen/kg_solver.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_solver.c)<br>[glue/keygen/kg_zint.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_zint.c) |
| Rhyme-SHAKE-512 | [glue/Rhyme-SHAKE-512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SHAKE-512/auxfunc.c)<br>[glue/Rhyme-SHAKE-512/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SHAKE-512/drng.c)<br>[glue/keygen/kg_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_ntt.c)<br>[glue/keygen/kg_solver.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_solver.c)<br>[glue/keygen/kg_zint.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_zint.c) |
| Rhyme-SM3-128 | [glue/Rhyme-SM3-128/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SM3-128/auxfunc.c)<br>[glue/Rhyme-SM3-128/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SM3-128/drng.c)<br>[glue/keygen/kg_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_ntt.c)<br>[glue/keygen/kg_solver.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_solver.c)<br>[glue/keygen/kg_zint.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_zint.c) |
| Rhyme-SM3-256 | [glue/Rhyme-SM3-256/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SM3-256/auxfunc.c)<br>[glue/Rhyme-SM3-256/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SM3-256/drng.c)<br>[glue/keygen/kg_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_ntt.c)<br>[glue/keygen/kg_solver.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_solver.c)<br>[glue/keygen/kg_zint.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_zint.c) |
| Rhyme-SM3-384 | [glue/Rhyme-SM3-384/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SM3-384/auxfunc.c)<br>[glue/Rhyme-SM3-384/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SM3-384/drng.c)<br>[glue/keygen/kg_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_ntt.c)<br>[glue/keygen/kg_solver.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_solver.c)<br>[glue/keygen/kg_zint.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_zint.c) |
| Rhyme-SM3-512 | [glue/Rhyme-SM3-512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SM3-512/auxfunc.c)<br>[glue/Rhyme-SM3-512/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/Rhyme-SM3-512/drng.c)<br>[glue/keygen/kg_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_ntt.c)<br>[glue/keygen/kg_solver.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_solver.c)<br>[glue/keygen/kg_zint.c](../../../../vendor/ngcc-opt-aarch64/sign-22/glue/keygen/kg_zint.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
