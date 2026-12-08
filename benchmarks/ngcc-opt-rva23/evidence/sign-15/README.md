# lwrdsa（sign-15）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-15/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- lwrdsa 为格基签名（4 参数）。perf：sm3_bit_compress 占 55%。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 auxfunc/drng 的 sm3_bit_compress。
- 完整 KAT 通过（4 参数）。端到端约 1.46–2.05×（below_target），SM3 硬件化主导，剩余 NTT/多项式。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-15/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| lwrdsa128 | [auxfunc_lwrdsa128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/auxfunc_lwrdsa128_rvv.c)<br>[drng_lwrdsa128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/drng_lwrdsa128_rvv.c) |
| lwrdsa192 | [auxfunc_lwrdsa192_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/auxfunc_lwrdsa192_rvv.c)<br>[drng_lwrdsa192_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/drng_lwrdsa192_rvv.c) |
| lwrdsa256 | [auxfunc_lwrdsa256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/auxfunc_lwrdsa256_rvv.c)<br>[drng_lwrdsa256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/drng_lwrdsa256_rvv.c) |
| lwrdsa512 | [auxfunc_lwrdsa512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/auxfunc_lwrdsa512_rvv.c)<br>[drng_lwrdsa512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-15/drng_lwrdsa512_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| lwrdsa128 | 1.87× | 15 |
| lwrdsa192 | 2.34× | 15 |
| lwrdsa256 | 1.23× | 15 |
| lwrdsa512 | 1.56× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
