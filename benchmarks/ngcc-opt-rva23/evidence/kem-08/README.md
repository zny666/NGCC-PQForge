# BW_KEM（kem-08）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-08/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- BW_KEM 为格基 KEM（3 参数 BW_KEM_C128/256/512）。perf：sm3_bit_compress 占 20%，poly_cbd_eta1 3.5%。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 auxfunc/drng 的 sm3_bit_compress。
- **CBD 采样无分支 popcount**（`cbd_*.c`）：perf 优化版发现剩余 poly_cbd_eta1 19.88%（Kyber CBD，eta=6 逐比特 get_bit 累加）。eta=6 改用 3 字节块（24-bit = 2 系数）+ `__builtin_popcount`（zbb cpop）计算 `popcount(low6)-popcount(high6)`，无分支（避免 reservoir 循环分支预测失败）。
- 完整 KAT 通过（3 参数）。端到端 2.04–2.44×（3/3 below_target），SM3 硬件化 + CBD popcount 双重收益，剩余 NTT/Montgomery。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-08/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| BW_KEM_C128 | [auxfunc_BW_KEM_C128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-08/auxfunc_BW_KEM_C128_rvv.c)<br>[drng_BW_KEM_C128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-08/drng_BW_KEM_C128_rvv.c) |
| BW_KEM_C256 | [auxfunc_BW_KEM_C256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-08/auxfunc_BW_KEM_C256_rvv.c)<br>[drng_BW_KEM_C256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-08/drng_BW_KEM_C256_rvv.c) |
| BW_KEM_C512 | [auxfunc_BW_KEM_C512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-08/auxfunc_BW_KEM_C512_rvv.c)<br>[drng_BW_KEM_C512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-08/drng_BW_KEM_C512_rvv.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| BW_KEM_C128 | 2.45× | 15 |
| BW_KEM_C512 | 2.36× | 15 |
| BW_KEM_C256 | 2.03× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
