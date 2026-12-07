# MORNING-Scabbard（kem-24）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-24/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Scabbard 为 Kyber 类 KEM（SCABBARD_N=64/128/256），环乘用 Toom-Cook，`poly_TC_pointwise_acc` 做 9 个 N_SM_16×N_SM_16（16/32/64）u16 竖式乘；哈希用 NGCC SM3。
- **向量化 mul16**（`asm/poly16.S`）：RVV e16 m4（VLMAX 64）`vmul.vx` 条带化 NxN 竖式乘加（acc[i+j] += a[i]·b[j]），N_SM_16=16/32/64 单 chunk 处理；9 个 Toom-Cook 积各调一次。N 越大收益越大（512: 8.45×）。
- **硬件 SM3**（`asm/sm3.S`）：auxfunc/drng 的 sm3_bit_compress 委托 K3 硬件 SM3。
- 各参数 poly.c 其余函数不同，按参数分派 poly_rvv_<param>.c（仅替换 pointwise_acc）。
- 差分：完整 KAT 通过（修正了固定 16 宽内核在 N_SM_16=32/64 时的正确性，及单胶水误用他参数 poly.c 的问题）。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-24/asm/sm3.S)、[asm/poly16.S](../../../../vendor/ngcc-opt-rva23/kem-24/asm/poly16.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| scabbard128 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-24/auxfunc_rvv.c)<br>[drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-24/drng_rvv.c)<br>[poly_rvv_scabbard128.c](../../../../vendor/ngcc-opt-rva23/kem-24/poly_rvv_scabbard128.c) |
| scabbard256 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-24/auxfunc_rvv.c)<br>[drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-24/drng_rvv.c)<br>[poly_rvv_scabbard256.c](../../../../vendor/ngcc-opt-rva23/kem-24/poly_rvv_scabbard256.c) |
| scabbard512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-24/auxfunc_rvv.c)<br>[drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-24/drng_rvv.c)<br>[poly_rvv_scabbard512.c](../../../../vendor/ngcc-opt-rva23/kem-24/poly_rvv_scabbard512.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| scabbard128 | 3.27× | 90 |
| scabbard256 | 5.05× | 90 |
| scabbard512 | 8.43× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
