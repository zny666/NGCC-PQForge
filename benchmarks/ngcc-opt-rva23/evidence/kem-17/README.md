# HQPQ（kem-17）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-17/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- HQPQ 为基于 HQC 的 KEM（4 参数 hep-qc-1/3/5/7）。perf 剖面：hep-qc-1 的 **sm3_bit_compress 占 79.7%**（软件 SM3），大参数 hep-qc-7 的 **vect_get_bit 53% + vect_set_bit 7%**（生成矩阵逐位列置换，且位助手为跨 TU 外联函数，每位 2 次调用）。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换共享 `api/auxfunc.c`/`api/drng.c` 的 `sm3_bit_compress` 体为 `pqf_sm3_hw_compress`。
- **字级位访问重构**（`code_rvv.c`，移植 aarch64 平台中立 C）：`matrix_permute_columns`/`matrix_fill_random_tail` 内联位读写（消除外联 `vect_get_bit/set_bit` 调用），列索引 src_word/src_bit/dst_mask 提到行循环外，矩阵拷贝改 memcpy。位级结果不变。
- 完整 KAT 通过（4 参数）。端到端 hep-qc-1/3/5 约 3.41/3.04/2.51×（3/4 pass），hep-qc-7 约 1.46× below_target（最大参数 FFT/Reed-Muller/位置换占比高，SM3 占比小）。gf2x 参考已高效（gf_carryless_mul），非热点。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-17/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| hep-qc-1 | [auxfunc_hep-qc-1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/auxfunc_hep-qc-1_rvv.c)<br>[code_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/code_rvv.c)<br>[drng_hep-qc-1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/drng_hep-qc-1_rvv.c) |
| hep-qc-3 | [auxfunc_hep-qc-3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/auxfunc_hep-qc-3_rvv.c)<br>[code_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/code_rvv.c)<br>[drng_hep-qc-3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/drng_hep-qc-3_rvv.c) |
| hep-qc-5 | [auxfunc_hep-qc-5_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/auxfunc_hep-qc-5_rvv.c)<br>[code_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/code_rvv.c)<br>[drng_hep-qc-5_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/drng_hep-qc-5_rvv.c) |
| hep-qc-7 | [auxfunc_hep-qc-7_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/auxfunc_hep-qc-7_rvv.c)<br>[code_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/code_rvv.c)<br>[drng_hep-qc-7_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-17/drng_hep-qc-7_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| hep-qc-1 | 3.41× | 15 |
| hep-qc-3 | 3.02× | 15 |
| hep-qc-5 | 2.49× | 15 |
| hep-qc-7 | 1.36× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
