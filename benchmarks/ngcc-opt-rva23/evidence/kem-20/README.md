# MAMBA-Frost（kem-20）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-20/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- **硬件 AES-128/256 ECB**（zvkned，`asm/aes_ecb.S`）：8 块/迭代 e32 m4，替代参考逐块 Cipher。
- **向量化矩阵乘加**（`asm/macrify.S` `pqf_frost_muladd_row`，e16 m8 `vmul.vx`）：`frost_mul_add_sa_plus_e` 的生成-乘热点。
- **组件剖面核实（pcprof ITIMER_PROF 采样）**：Frost-384 优化前 `frost_mul_add_sa_plus_e` 占 **94.6%**，AES 仅 1.15%、SHAKE 可忽略。**修正此前「矩阵算术与 SHAKE 行生成主导」的归因——实为矩阵乘加独大，SHAKE 非瓶颈。**
- 关键：128/192/256/384 走 **MATERIALIZED** matmul 路径（仅 512 定义 `FROST_U16_STREAMING_MATMUL`）。参考 MATERIALIZED 内层为跨步 `A[j*N+i]` 点积（缓存不友好）；**重排为 k/j/i 序**使 A 行 j 与 out 行 k 连续，内层 i 循环即 `out[k*N+i] += A[j*N+i]*sp`，用 `pqf_frost_muladd_row` 向量化。uint16 回绕加法满足交换/结合律，重排数学等价（KAT 证实）。
- 此前仅优化 AES（占 1%）故 Frost-384 仅 2.43× below_target；向量化 94.6% 的矩阵乘加后跃升至 27×，全 10 参数 target。
- 差分：完整 KAT 通过（10 参数）。

汇编入口：[asm/aes_ecb.S](../../../../vendor/ngcc-opt-rva23/kem-20/asm/aes_ecb.S)、[asm/macrify.S](../../../../vendor/ngcc-opt-rva23/kem-20/asm/macrify.S)。

配置声明的 ISA 要求：`v`、`zvkned`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| MAMBA-Frost-128 | [aes_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-20/aes_rvv.c)<br>[frostinc_MAMBA-Frost-128.c](../../../../vendor/ngcc-opt-rva23/kem-20/frostinc_MAMBA-Frost-128.c) |
| MAMBA-Frost-192 | [aes_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-20/aes_rvv.c)<br>[frostinc_MAMBA-Frost-192.c](../../../../vendor/ngcc-opt-rva23/kem-20/frostinc_MAMBA-Frost-192.c) |
| MAMBA-Frost-256 | [aes_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-20/aes_rvv.c)<br>[frostinc_MAMBA-Frost-256.c](../../../../vendor/ngcc-opt-rva23/kem-20/frostinc_MAMBA-Frost-256.c) |
| MAMBA-Frost-384 | [aes_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-20/aes_rvv.c)<br>[frostinc_MAMBA-Frost-384.c](../../../../vendor/ngcc-opt-rva23/kem-20/frostinc_MAMBA-Frost-384.c) |
| MAMBA-Frost-512 | [aes_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-20/aes_rvv.c)<br>[frostinc_MAMBA-Frost-512.c](../../../../vendor/ngcc-opt-rva23/kem-20/frostinc_MAMBA-Frost-512.c) |
| MAMBA-Frost-CC-128 | [aes_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-20/aes_rvv.c)<br>[frostinc_MAMBA-Frost-CC-128.c](../../../../vendor/ngcc-opt-rva23/kem-20/frostinc_MAMBA-Frost-CC-128.c) |
| MAMBA-Frost-CC-192 | [aes_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-20/aes_rvv.c)<br>[frostinc_MAMBA-Frost-CC-192.c](../../../../vendor/ngcc-opt-rva23/kem-20/frostinc_MAMBA-Frost-CC-192.c) |
| MAMBA-Frost-CC-256 | [aes_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-20/aes_rvv.c)<br>[frostinc_MAMBA-Frost-CC-256.c](../../../../vendor/ngcc-opt-rva23/kem-20/frostinc_MAMBA-Frost-CC-256.c) |
| MAMBA-Frost-CC-384 | [aes_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-20/aes_rvv.c)<br>[frostinc_MAMBA-Frost-CC-384.c](../../../../vendor/ngcc-opt-rva23/kem-20/frostinc_MAMBA-Frost-CC-384.c) |
| MAMBA-Frost-CC-512 | [aes_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-20/aes_rvv.c)<br>[frostinc_MAMBA-Frost-CC-512.c](../../../../vendor/ngcc-opt-rva23/kem-20/frostinc_MAMBA-Frost-CC-512.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| MAMBA-Frost-128 | 18.50× | 90 |
| MAMBA-Frost-192 | 19.19× | 90 |
| MAMBA-Frost-256 | 20.34× | 90 |
| MAMBA-Frost-384 | 27.01× | 90 |
| MAMBA-Frost-512 | 16.73× | 90 |
| MAMBA-Frost-CC-128 | 17.33× | 90 |
| MAMBA-Frost-CC-192 | 17.98× | 90 |
| MAMBA-Frost-CC-256 | 18.99× | 90 |
| MAMBA-Frost-CC-384 | 24.99× | 90 |
| MAMBA-Frost-CC-512 | 17.79× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
