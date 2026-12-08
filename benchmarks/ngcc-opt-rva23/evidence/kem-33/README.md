# QUBE（kem-33）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-33/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- QUBE 为码基 KEM（5 参数 qube-128/192/256/384/512）。perf：gf_carryless_mul（GF8 窗口化常数时间乘）21% + sm3_bit_compress 20.5% + gf2x vect_mul。aarch64 仅优化 SM3（1.6–2.1×）未碰 gf2x。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 auxfunc/drng 的 sm3_bit_compress。GF8 窗口化乘与 gf2x 为剩余（GF8 clmul+约简复杂、gf2x 占比小）。
- 完整 KAT 通过（5 参数）。端到端约 1.2–1.5×（below_target），SM3 硬件化主导。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-33/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| qube-128 | [auxfunc_qube-128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/auxfunc_qube-128_rvv.c)<br>[drng_qube-128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/drng_qube-128_rvv.c) |
| qube-192 | [auxfunc_qube-192_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/auxfunc_qube-192_rvv.c)<br>[drng_qube-192_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/drng_qube-192_rvv.c) |
| qube-256 | [auxfunc_qube-256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/auxfunc_qube-256_rvv.c)<br>[drng_qube-256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/drng_qube-256_rvv.c) |
| qube-384 | [auxfunc_qube-384_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/auxfunc_qube-384_rvv.c)<br>[drng_qube-384_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/drng_qube-384_rvv.c) |
| qube-512 | [auxfunc_qube-512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/auxfunc_qube-512_rvv.c)<br>[drng_qube-512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/drng_qube-512_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| qube-128 | 1.43× | 15 |
| qube-192 | 1.34× | 15 |
| qube-256 | 1.23× | 15 |
| qube-384 | 1.26× | 15 |
| qube-512 | 1.52× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
