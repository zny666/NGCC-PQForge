# HQPQ（kem-17）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-17/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- HQPQ 为 HQC 码基 KEM（4 参数 hep-qc-1/3/5/7）。perf：SM3 79.7%（hep-qc-1）+ 生成矩阵位访问 + gf2x karatsuba_mul（SM3/位访问优化后剩余 13.6%）。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 api/auxfunc/drng sm3_bit_compress。
- **字级矩阵位访问**（`code_rvv.c`，移植 aarch64 平台中立 C）：matrix_permute_columns/fill_random_tail 内联位读写、列索引外提、memcpy。
- **gf2x schoolbook clmul**（`gf2x_*.c`，`asm/gf2.S` zvbc）：karatsuba 基例 schoolbook_mul（n≤16 比特串行 n×64 shift-xor）改 clmul schoolbook（pqf_clmul_acc，n² 次），同 Mito/BRQC 模式。
- 完整 KAT 通过（4 参数）。端到端 hep-qc-1/3 约 4.0/3.7×（target）、5 约 3.25×（pass）、7 约 1.66×（below，大参数 FFT/RM 主导）。SM3 + 位访问 + gf2x clmul 三重收益（剩余热点复查范例）。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-17/asm/sm3.S)、[asm/gf2.S](../../../../vendor/ngcc-opt-rva23/kem-17/asm/gf2.S)。

配置声明的 ISA 要求：`v`、`zvksh`、`zvbc`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| hep-qc-1 | [auxfunc_hep-qc-1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/auxfunc_hep-qc-1_rvv.c)<br>[code_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/code_rvv.c)<br>[drng_hep-qc-1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/drng_hep-qc-1_rvv.c) |
| hep-qc-3 | [auxfunc_hep-qc-3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/auxfunc_hep-qc-3_rvv.c)<br>[code_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/code_rvv.c)<br>[drng_hep-qc-3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/drng_hep-qc-3_rvv.c) |
| hep-qc-5 | [auxfunc_hep-qc-5_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/auxfunc_hep-qc-5_rvv.c)<br>[code_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/code_rvv.c)<br>[drng_hep-qc-5_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/drng_hep-qc-5_rvv.c) |
| hep-qc-7 | [auxfunc_hep-qc-7_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/auxfunc_hep-qc-7_rvv.c)<br>[code_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/code_rvv.c)<br>[drng_hep-qc-7_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/drng_hep-qc-7_rvv.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| hep-qc-1 | 3.94× | 15 |
| hep-qc-3 | 3.55× | 15 |
| hep-qc-5 | 3.18× | 15 |
| hep-qc-7 | 1.56× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
