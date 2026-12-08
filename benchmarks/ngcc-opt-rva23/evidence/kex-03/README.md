# CreTAKE（kex-03）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-03/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- CreTAKE 为密钥交换（采用 6 个 K2K-PLAC/ZEN 参数，SM3 主导；其余 K2S/S2K/S2S 含 BiT 子协议 libc-bound 不纳入）。perf：sm3_bit_compress 占 38%，mq_poly_ntt 7.65%。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 auxfunc/drng 的 sm3_bit_compress。
- 完整 KAT 通过（6 参数，complete_protocol 计时）。SM3 硬件化主导，剩余 MQ NTT。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kex-03/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| CreTAKE-K2K-PLAC128 | [auxfunc_CreTAKE-K2K-PLAC128_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/auxfunc_CreTAKE-K2K-PLAC128_rvv.c)<br>[drng_CreTAKE-K2K-PLAC128_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/drng_CreTAKE-K2K-PLAC128_rvv.c) |
| CreTAKE-K2K-PLAC256 | [auxfunc_CreTAKE-K2K-PLAC256_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/auxfunc_CreTAKE-K2K-PLAC256_rvv.c)<br>[drng_CreTAKE-K2K-PLAC256_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/drng_CreTAKE-K2K-PLAC256_rvv.c) |
| CreTAKE-K2K-PLAC512 | [auxfunc_CreTAKE-K2K-PLAC512_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/auxfunc_CreTAKE-K2K-PLAC512_rvv.c)<br>[drng_CreTAKE-K2K-PLAC512_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/drng_CreTAKE-K2K-PLAC512_rvv.c) |
| CreTAKE-K2K-ZEN128 | [auxfunc_CreTAKE-K2K-ZEN128_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/auxfunc_CreTAKE-K2K-ZEN128_rvv.c)<br>[drng_CreTAKE-K2K-ZEN128_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/drng_CreTAKE-K2K-ZEN128_rvv.c) |
| CreTAKE-K2K-ZEN256 | [auxfunc_CreTAKE-K2K-ZEN256_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/auxfunc_CreTAKE-K2K-ZEN256_rvv.c)<br>[drng_CreTAKE-K2K-ZEN256_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/drng_CreTAKE-K2K-ZEN256_rvv.c) |
| CreTAKE-K2K-ZEN512 | [auxfunc_CreTAKE-K2K-ZEN512_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/auxfunc_CreTAKE-K2K-ZEN512_rvv.c)<br>[drng_CreTAKE-K2K-ZEN512_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/drng_CreTAKE-K2K-ZEN512_rvv.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| CreTAKE-K2K-PLAC128 | 1.95× | 15 |
| CreTAKE-K2K-PLAC256 | 1.90× | 15 |
| CreTAKE-K2K-PLAC512 | 2.32× | 15 |
| CreTAKE-K2K-ZEN128 | 1.67× | 15 |
| CreTAKE-K2K-ZEN256 | 1.71× | 15 |
| CreTAKE-K2K-ZEN512 | 1.79× | 15 |


逐参数 complete_protocol 均值收益（相对同平台参考基线）：

| 参数 | complete_protocol 均值提升 | N |
| --- | ---: | ---: |
| CreTAKE-K2K-PLAC128 | 1.93× | 15 |
| CreTAKE-K2K-PLAC256 | 1.89× | 15 |
| CreTAKE-K2K-PLAC512 | 2.31× | 15 |
| CreTAKE-K2K-ZEN128 | 1.66× | 15 |
| CreTAKE-K2K-ZEN256 | 1.71× | 15 |
| CreTAKE-K2K-ZEN512 | 1.78× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
