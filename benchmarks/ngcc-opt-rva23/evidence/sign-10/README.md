# Facto-DSA（sign-10）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-10/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Facto-DSA 为多元二次（MQ）签名，3 参数（128/256/512）。perf 剖面：sig_keygen 52% + add_linlin_to_quad 35%（二次映射合成），sm3_bit_compress 7%，poly_mul_mod 仅 2.6%。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 `auxfunc.c`/`drng.c` 的 `sm3_bit_compress`。
- **add_linlin_to_quad 外提**（`SIG_*_rvv.c`）：`f_mul(coeff, f_mul(ai, B[j]))` 改为每 i 先算 `cai=f_mul(coeff,ai)`、内层只 `f_mul(cai,B[j])`，减半域乘次数（数学等价）。
- 完整 KAT 通过（3 参数）。端到端 1.20–1.32×，3/3 below_target：真热点 sig_keygen 的多元二次映射合成（aarch64 亦未优化）在 K3 小域散写上收益有限，常量模 P=65519 已被 GCC 强度削减，如实记录。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-10/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Facto-DSA-128 | [SIG_Facto-DSA-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/SIG_Facto-DSA-128_rvv.c)<br>[auxfunc_Facto-DSA-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/auxfunc_Facto-DSA-128_rvv.c)<br>[drng_Facto-DSA-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/drng_Facto-DSA-128_rvv.c) |
| Facto-DSA-256 | [SIG_Facto-DSA-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/SIG_Facto-DSA-256_rvv.c)<br>[auxfunc_Facto-DSA-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/auxfunc_Facto-DSA-256_rvv.c)<br>[drng_Facto-DSA-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/drng_Facto-DSA-256_rvv.c) |
| Facto-DSA-512 | [SIG_Facto-DSA-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/SIG_Facto-DSA-512_rvv.c)<br>[auxfunc_Facto-DSA-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/auxfunc_Facto-DSA-512_rvv.c)<br>[drng_Facto-DSA-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-10/drng_Facto-DSA-512_rvv.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Facto-DSA-128 | 1.32× | 15 |
| Facto-DSA-256 | 1.20× | 15 |
| Facto-DSA-512 | 1.20× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
