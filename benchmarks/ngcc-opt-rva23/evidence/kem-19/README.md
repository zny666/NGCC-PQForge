# Lore（kem-19）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-19/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Lore 为格基 KEM，提供 SHAKE 与 SM3 两种对称变体。DRNG 一律使用 SM3。
- **硬件 SM3 落地**（`asm/sm3.S`，zvksh）：替换各参数 `auxfunc.c`/`drng.c` 的 `sm3_bit_compress` 体为 `pqf_sm3_hw_compress`，覆盖 Lore-SHAKE-L1..L4 与 Lore-SM3-L1..L4 共 8 参数。
- 完整 KAT 通过（8 参数）。SM3 变体收益明显（Lore-SM3-L1 约 2.01×，L2/L3/L4 约 1.35–1.44×）；SHAKE 变体 SM3 仅占 DRNG 极小部分，约 1.0×。全部 below_target，如实记录。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-19/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Lore-SHAKE-L1 | [auxfunc_Lore-SHAKE-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L1_rvv.c)<br>[drng_Lore-SHAKE-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L1_rvv.c) |
| Lore-SHAKE-L2 | [auxfunc_Lore-SHAKE-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L2_rvv.c)<br>[drng_Lore-SHAKE-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L2_rvv.c) |
| Lore-SHAKE-L3 | [auxfunc_Lore-SHAKE-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L3_rvv.c)<br>[drng_Lore-SHAKE-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L3_rvv.c) |
| Lore-SHAKE-L4 | [auxfunc_Lore-SHAKE-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L4_rvv.c)<br>[drng_Lore-SHAKE-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L4_rvv.c) |
| Lore-SM3-L1 | [auxfunc_Lore-SM3-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L1_rvv.c)<br>[drng_Lore-SM3-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L1_rvv.c) |
| Lore-SM3-L2 | [auxfunc_Lore-SM3-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L2_rvv.c)<br>[drng_Lore-SM3-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L2_rvv.c) |
| Lore-SM3-L3 | [auxfunc_Lore-SM3-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L3_rvv.c)<br>[drng_Lore-SM3-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L3_rvv.c) |
| Lore-SM3-L4 | [auxfunc_Lore-SM3-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L4_rvv.c)<br>[drng_Lore-SM3-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L4_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Lore-SHAKE-L1 | 1.02× | 15 |
| Lore-SHAKE-L2 | 1.00× | 15 |
| Lore-SHAKE-L3 | 1.00× | 15 |
| Lore-SHAKE-L4 | 1.00× | 15 |
| Lore-SM3-L1 | 2.03× | 15 |
| Lore-SM3-L2 | 1.43× | 15 |
| Lore-SM3-L3 | 1.35× | 15 |
| Lore-SM3-L4 | 1.33× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
