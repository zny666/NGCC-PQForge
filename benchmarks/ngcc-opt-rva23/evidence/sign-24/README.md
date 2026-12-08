# Sigurd（sign-24）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-24/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Sigurd 为基于 Reed-Solomon 的签名（3 参数）。perf：sm3_bit_compress 22% + rs_eval_codeword 19.86%（GF(2^16) RS 编码，RAW_POLY_LEN 独立 lane 各 51 点 CT NTT）。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 auxfunc/drng 的 sm3_bit_compress。
- rs_eval 的 GF(2^16) 乘用 65536 项 log/exp 大表（gf_mul_log），vrgather 容纳不下（m8 上限 256 字节）、索引 gather 在 K3 慢，故非 RVV 友好，未向量化。
- 完整 KAT 通过（3 参数）。端到端约 1.28–1.61×（below_target），SM3 硬件化主导，rs_eval 大表 NTT 为剩余瓶颈。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-24/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Sigurd-128 | [auxfunc_Sigurd-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-24/auxfunc_Sigurd-128_rvv.c)<br>[drng_Sigurd-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-24/drng_Sigurd-128_rvv.c) |
| Sigurd-256 | [auxfunc_Sigurd-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-24/auxfunc_Sigurd-256_rvv.c)<br>[drng_Sigurd-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-24/drng_Sigurd-256_rvv.c) |
| Sigurd-512 | [auxfunc_Sigurd-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-24/auxfunc_Sigurd-512_rvv.c)<br>[drng_Sigurd-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-24/drng_Sigurd-512_rvv.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Sigurd-128 | 1.27× | 15 |
| Sigurd-256 | 1.57× | 15 |
| Sigurd-512 | 1.61× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
