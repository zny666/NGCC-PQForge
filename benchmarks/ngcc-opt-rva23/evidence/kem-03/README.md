# BAG-Loong（kem-03）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-03/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- BAG-Loong 为秩基码 KEM（4 参数，GF(2^47/67/83/97)，与 kem-18 Loong 不同）。perf：SM3 72%（128）+ rbc_elt_mul 34%（SM3 优化后剩余热点）。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 auxfunc/drng sm3_bit_compress。
- **rbc_elt_mul clmul**（`rbcelt_*.c`，`asm/gf2.S` zvbc）：GF(2^m) carry-less 乘积由比特串行（m 次 xor_shifted）改 clmul schoolbook（pqf_clmul_acc，RBC_ELT_WORDS² 次，product+1 防溢出），模约简保留参考。
- 完整 KAT 通过（4 参数）。端到端 128 约 3.58×（target）、256/384/512 约 3.1–3.4×（pass），SM3 + rbc clmul 双重收益（剩余热点复查范例）。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-03/asm/sm3.S)、[asm/gf2.S](../../../../vendor/ngcc-opt-rva23/kem-03/asm/gf2.S)。

配置声明的 ISA 要求：`v`、`zvksh`、`zvbc`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| BAG-Loong-128 | [auxfunc_BAG-Loong-128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-03/auxfunc_BAG-Loong-128_rvv.c)<br>[drng_BAG-Loong-128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-03/drng_BAG-Loong-128_rvv.c) |
| BAG-Loong-256 | [auxfunc_BAG-Loong-256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-03/auxfunc_BAG-Loong-256_rvv.c)<br>[drng_BAG-Loong-256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-03/drng_BAG-Loong-256_rvv.c) |
| BAG-Loong-384 | [auxfunc_BAG-Loong-384_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-03/auxfunc_BAG-Loong-384_rvv.c)<br>[drng_BAG-Loong-384_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-03/drng_BAG-Loong-384_rvv.c) |
| BAG-Loong-512 | [auxfunc_BAG-Loong-512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-03/auxfunc_BAG-Loong-512_rvv.c)<br>[drng_BAG-Loong-512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-03/drng_BAG-Loong-512_rvv.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| BAG-Loong-128 | 3.66× | 15 |
| BAG-Loong-256 | 3.10× | 15 |
| BAG-Loong-384 | 3.39× | 15 |
| BAG-Loong-512 | 3.34× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
