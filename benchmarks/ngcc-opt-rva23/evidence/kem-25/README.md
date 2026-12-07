# NEV（kem-25）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-25/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- NEV 为格基 KEM（NTT + Karatsuba 多项式乘），12 个参数覆盖 Q=769/1409/3329 与 N=512/1024/2048。
- **硬件 SM3 落地**（`asm/sm3.S`，zvksh）：替换各参数 `auxfunc.c`/`drng.c` 的 `sm3_bit_compress` 体为 `pqf_sm3_hw_compress`。NTT 为常数模 Montgomery/Barrett，参考已强度削减，K3 上 RVV 宽化收益有限。
- 完整 KAT 通过（12 参数）。端到端约 1.37–1.96×（Q=3329 变体收益最高，NEV_512_3329 约 1.96×），全部 below_target，如实记录。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-25/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| NEV_1024_1409_ICCS | [auxfunc_NEV_1024_1409_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_1024_1409_ICCS_rvv.c)<br>[drng_NEV_1024_1409_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_1024_1409_ICCS_rvv.c) |
| NEV_1024_3329_ICCS | [auxfunc_NEV_1024_3329_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_1024_3329_ICCS_rvv.c)<br>[drng_NEV_1024_3329_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_1024_3329_ICCS_rvv.c) |
| NEV_1024_769_C_ICCS | [auxfunc_NEV_1024_769_C_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_1024_769_C_ICCS_rvv.c)<br>[drng_NEV_1024_769_C_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_1024_769_C_ICCS_rvv.c) |
| NEV_1024_769_ICCS | [auxfunc_NEV_1024_769_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_1024_769_ICCS_rvv.c)<br>[drng_NEV_1024_769_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_1024_769_ICCS_rvv.c) |
| NEV_2048_1409_ICCS | [auxfunc_NEV_2048_1409_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_2048_1409_ICCS_rvv.c)<br>[drng_NEV_2048_1409_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_2048_1409_ICCS_rvv.c) |
| NEV_2048_3329_ICCS | [auxfunc_NEV_2048_3329_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_2048_3329_ICCS_rvv.c)<br>[drng_NEV_2048_3329_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_2048_3329_ICCS_rvv.c) |
| NEV_2048_769_C_ICCS | [auxfunc_NEV_2048_769_C_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_2048_769_C_ICCS_rvv.c)<br>[drng_NEV_2048_769_C_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_2048_769_C_ICCS_rvv.c) |
| NEV_2048_769_ICCS | [auxfunc_NEV_2048_769_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_2048_769_ICCS_rvv.c)<br>[drng_NEV_2048_769_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_2048_769_ICCS_rvv.c) |
| NEV_512_1409_ICCS | [auxfunc_NEV_512_1409_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_512_1409_ICCS_rvv.c)<br>[drng_NEV_512_1409_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_512_1409_ICCS_rvv.c) |
| NEV_512_3329_ICCS | [auxfunc_NEV_512_3329_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_512_3329_ICCS_rvv.c)<br>[drng_NEV_512_3329_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_512_3329_ICCS_rvv.c) |
| NEV_512_769_C_ICCS | [auxfunc_NEV_512_769_C_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_512_769_C_ICCS_rvv.c)<br>[drng_NEV_512_769_C_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_512_769_C_ICCS_rvv.c) |
| NEV_512_769_ICCS | [auxfunc_NEV_512_769_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/auxfunc_NEV_512_769_ICCS_rvv.c)<br>[drng_NEV_512_769_ICCS_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-25/drng_NEV_512_769_ICCS_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| NEV_1024_1409_ICCS | 1.43× | 15 |
| NEV_1024_3329_ICCS | 1.70× | 15 |
| NEV_1024_769_C_ICCS | 1.38× | 15 |
| NEV_1024_769_ICCS | 1.34× | 15 |
| NEV_2048_1409_ICCS | 1.46× | 15 |
| NEV_2048_3329_ICCS | 1.83× | 15 |
| NEV_2048_769_C_ICCS | 1.52× | 15 |
| NEV_2048_769_ICCS | 1.51× | 15 |
| NEV_512_1409_ICCS | 1.58× | 15 |
| NEV_512_3329_ICCS | 1.94× | 15 |
| NEV_512_769_C_ICCS | 1.41× | 15 |
| NEV_512_769_ICCS | 1.44× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
