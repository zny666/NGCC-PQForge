# Rhyme（sign-22）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-22/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Rhyme 为模 NTRU 格签名，8 参数（SHAKE/SM3 各 128/256/384/512）。keygen 占端到端 ~97.5%（128 约 164 ms），含 CRT-NTT _minor 求值、大整数结式与 gcd 折叠、模 p 高斯消元。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 `auxfunc.c`/`drng.c` 的 `sm3_bit_compress`（DRNG）。
- **Barrett 模乘**（`kg_ntt_*_rvv.c`/`kg_solver_*_rvv.c`）：keygen 的素数 p 为运行期变量，参考 `mulmod=(uint64)a*b%p` 与 `det_mod` 高斯消元用硬件除法。改为缓存 reciprocal 的 Barrett（`mu=floor(2^64/p)`，`q=(x*mu)>>64`，单次条件减），消除 NTT 蝶形与行列式消元的硬件除法。
- 完整 KAT 通过（8 参数）。端到端约 1.08–1.19×，below_target：perf 复核显示 keygen 剩余耗时分散于已 Barrett 的 ntt_cyclic、大整数 zi_add/abs_sub/zi_mod_exact（移位减法，非除法）与 coprime 下降，属固有昂贵 NTRU 求解，K3 上无进一步显著算法点，如实记录。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-22/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Rhyme-SHAKE-128 | [auxfunc_Rhyme-SHAKE-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/auxfunc_Rhyme-SHAKE-128_rvv.c)<br>[drng_Rhyme-SHAKE-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/drng_Rhyme-SHAKE-128_rvv.c)<br>[kg_ntt_Rhyme-SHAKE-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_ntt_Rhyme-SHAKE-128_rvv.c)<br>[kg_solver_Rhyme-SHAKE-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_solver_Rhyme-SHAKE-128_rvv.c) |
| Rhyme-SHAKE-256 | [auxfunc_Rhyme-SHAKE-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/auxfunc_Rhyme-SHAKE-256_rvv.c)<br>[drng_Rhyme-SHAKE-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/drng_Rhyme-SHAKE-256_rvv.c)<br>[kg_ntt_Rhyme-SHAKE-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_ntt_Rhyme-SHAKE-256_rvv.c)<br>[kg_solver_Rhyme-SHAKE-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_solver_Rhyme-SHAKE-256_rvv.c) |
| Rhyme-SHAKE-384 | [auxfunc_Rhyme-SHAKE-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/auxfunc_Rhyme-SHAKE-384_rvv.c)<br>[drng_Rhyme-SHAKE-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/drng_Rhyme-SHAKE-384_rvv.c)<br>[kg_ntt_Rhyme-SHAKE-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_ntt_Rhyme-SHAKE-384_rvv.c)<br>[kg_solver_Rhyme-SHAKE-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_solver_Rhyme-SHAKE-384_rvv.c) |
| Rhyme-SHAKE-512 | [auxfunc_Rhyme-SHAKE-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/auxfunc_Rhyme-SHAKE-512_rvv.c)<br>[drng_Rhyme-SHAKE-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/drng_Rhyme-SHAKE-512_rvv.c)<br>[kg_ntt_Rhyme-SHAKE-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_ntt_Rhyme-SHAKE-512_rvv.c)<br>[kg_solver_Rhyme-SHAKE-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_solver_Rhyme-SHAKE-512_rvv.c) |
| Rhyme-SM3-128 | [auxfunc_Rhyme-SM3-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/auxfunc_Rhyme-SM3-128_rvv.c)<br>[drng_Rhyme-SM3-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/drng_Rhyme-SM3-128_rvv.c)<br>[kg_ntt_Rhyme-SM3-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_ntt_Rhyme-SM3-128_rvv.c)<br>[kg_solver_Rhyme-SM3-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_solver_Rhyme-SM3-128_rvv.c) |
| Rhyme-SM3-256 | [auxfunc_Rhyme-SM3-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/auxfunc_Rhyme-SM3-256_rvv.c)<br>[drng_Rhyme-SM3-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/drng_Rhyme-SM3-256_rvv.c)<br>[kg_ntt_Rhyme-SM3-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_ntt_Rhyme-SM3-256_rvv.c)<br>[kg_solver_Rhyme-SM3-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_solver_Rhyme-SM3-256_rvv.c) |
| Rhyme-SM3-384 | [auxfunc_Rhyme-SM3-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/auxfunc_Rhyme-SM3-384_rvv.c)<br>[drng_Rhyme-SM3-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/drng_Rhyme-SM3-384_rvv.c)<br>[kg_ntt_Rhyme-SM3-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_ntt_Rhyme-SM3-384_rvv.c)<br>[kg_solver_Rhyme-SM3-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_solver_Rhyme-SM3-384_rvv.c) |
| Rhyme-SM3-512 | [auxfunc_Rhyme-SM3-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/auxfunc_Rhyme-SM3-512_rvv.c)<br>[drng_Rhyme-SM3-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/drng_Rhyme-SM3-512_rvv.c)<br>[kg_ntt_Rhyme-SM3-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_ntt_Rhyme-SM3-512_rvv.c)<br>[kg_solver_Rhyme-SM3-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-22/kg_solver_Rhyme-SM3-512_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Rhyme-SHAKE-128 | 1.52× | 15 |
| Rhyme-SHAKE-256 | 1.14× | 15 |
| Rhyme-SHAKE-384 | 1.34× | 15 |
| Rhyme-SHAKE-512 | 0.92× | 15 |
| Rhyme-SM3-128 | 1.30× | 15 |
| Rhyme-SM3-256 | 1.90× | 15 |
| Rhyme-SM3-384 | 2.75× | 15 |
| Rhyme-SM3-512 | 1.63× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
