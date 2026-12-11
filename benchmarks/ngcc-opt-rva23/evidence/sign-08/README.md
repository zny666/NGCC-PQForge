# DARTS（sign-08）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-08/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- DARTS 为格基签名（3 参数）。perf：sm3_bit_compress 占 67%，sample_gauss_sigma76 12.7%。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 auxfunc/drng 的 sm3_bit_compress。
- **高斯 CDF 扫描 RVV 化**（`asm/gauss112.S` pqf_gauss112_cdt + `sampler_rvv.c`）：perf 优化版发现剩余 sample_gauss_sigma76 29.86%，其中 sample_gauss112 是 CDT112 表（195 项 128-bit HI:LO）的常数时间扫描 `r = count(CDT[i] < rand)`。RVV e64m8 用 vmsltu.vx（lt_hi）+ vmseq.vx（eq_hi）+ vmsltu.vx（lt_lo）+ vmand/vmor 组合 128-bit 比较 + vcpop.m 计数，替代 195 次标量借位减法。2000 组随机差分匹配。
- 完整 KAT 通过（3 参数）。端到端 2.10–2.83×（DARTS256/512 pass，DARTS128 2.10× below_target），SM3 硬件化 + 高斯 CDF RVV 双重收益。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-08/asm/sm3.S) · [asm/gauss112.S](../../../../vendor/ngcc-opt-rva23/sign-08/asm/gauss112.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| DARTS128 | [auxfunc_DARTS128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-08/auxfunc_DARTS128_rvv.c)<br>[drng_DARTS128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-08/drng_DARTS128_rvv.c) |
| DARTS256 | [auxfunc_DARTS256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-08/auxfunc_DARTS256_rvv.c)<br>[drng_DARTS256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-08/drng_DARTS256_rvv.c) |
| DARTS512 | [auxfunc_DARTS512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-08/auxfunc_DARTS512_rvv.c)<br>[drng_DARTS512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-08/drng_DARTS512_rvv.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| DARTS512 | 2.63× | 15 |
| DARTS256 | 2.83× | 15 |
| DARTS128 | 2.10× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
