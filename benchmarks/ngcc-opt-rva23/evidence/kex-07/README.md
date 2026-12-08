# NEV_AKE（kex-07）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-07/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- NEV_AKE 为格基认证密钥交换（9 参数，512/1024/2048 × 1409/769/769_C）。perf：sm3_bit_compress 21%。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 auxfunc/drng 的 sm3_bit_compress。
- 完整 KAT 通过（9 参数，complete_protocol 计时）。SM3 硬件化主导，剩余 NTT/多项式。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kex-07/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| NEV_AKE_1024_1409 | [auxfunc_NEV_AKE_1024_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_1024_1409_rvv.c)<br>[drng_NEV_AKE_1024_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_1024_1409_rvv.c) |
| NEV_AKE_1024_769 | [auxfunc_NEV_AKE_1024_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_1024_769_rvv.c)<br>[drng_NEV_AKE_1024_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_1024_769_rvv.c) |
| NEV_AKE_1024_769_C | [auxfunc_NEV_AKE_1024_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_1024_769_C_rvv.c)<br>[drng_NEV_AKE_1024_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_1024_769_C_rvv.c) |
| NEV_AKE_2048_1409 | [auxfunc_NEV_AKE_2048_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_2048_1409_rvv.c)<br>[drng_NEV_AKE_2048_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_2048_1409_rvv.c) |
| NEV_AKE_2048_769 | [auxfunc_NEV_AKE_2048_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_2048_769_rvv.c)<br>[drng_NEV_AKE_2048_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_2048_769_rvv.c) |
| NEV_AKE_2048_769_C | [auxfunc_NEV_AKE_2048_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_2048_769_C_rvv.c)<br>[drng_NEV_AKE_2048_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_2048_769_C_rvv.c) |
| NEV_AKE_512_1409 | [auxfunc_NEV_AKE_512_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_512_1409_rvv.c)<br>[drng_NEV_AKE_512_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_512_1409_rvv.c) |
| NEV_AKE_512_769 | [auxfunc_NEV_AKE_512_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_512_769_rvv.c)<br>[drng_NEV_AKE_512_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_512_769_rvv.c) |
| NEV_AKE_512_769_C | [auxfunc_NEV_AKE_512_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_512_769_C_rvv.c)<br>[drng_NEV_AKE_512_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_512_769_C_rvv.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| NEV_AKE_1024_1409 | 1.67× | 15 |
| NEV_AKE_1024_769 | 1.62× | 15 |
| NEV_AKE_1024_769_C | 1.56× | 15 |
| NEV_AKE_2048_1409 | 1.86× | 15 |
| NEV_AKE_2048_769 | 1.90× | 15 |
| NEV_AKE_2048_769_C | 1.83× | 15 |
| NEV_AKE_512_1409 | 1.87× | 15 |
| NEV_AKE_512_769 | 1.71× | 15 |
| NEV_AKE_512_769_C | 1.61× | 15 |


逐参数 complete_protocol 均值收益（相对同平台参考基线）：

| 参数 | complete_protocol 均值提升 | N |
| --- | ---: | ---: |
| NEV_AKE_1024_1409 | 1.66× | 15 |
| NEV_AKE_1024_769 | 1.61× | 15 |
| NEV_AKE_1024_769_C | 1.55× | 15 |
| NEV_AKE_2048_1409 | 1.86× | 15 |
| NEV_AKE_2048_769 | 1.90× | 15 |
| NEV_AKE_2048_769_C | 1.83× | 15 |
| NEV_AKE_512_1409 | 1.85× | 15 |
| NEV_AKE_512_769 | 1.69× | 15 |
| NEV_AKE_512_769_C | 1.59× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
