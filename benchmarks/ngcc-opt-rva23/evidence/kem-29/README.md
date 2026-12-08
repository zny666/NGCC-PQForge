# PolarKEM（kem-29）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-29/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- PolarKEM perf 剖面（PolarKEM-128 参考）：**sm3_bit_compress ~65% + sm3_bit ~6% ≈ 71% SM3**（DRNG + 哈希），其余 polarkem_secure_clear 等占比小。
- **SM3 硬件化**（`asm/sm3.S` 共享 `pqf_sm3_hw_compress`，zvksh 草稿编码）：auxfunc.c 与 drng.c 的 sm3_bit_compress 均桥接硬件 SM3（blocks≥1 守卫）。同名 sm3_bit_compress 在两文件各一份，须同时替换（参见 Tins 教训）。
- 完整 KAT 通过（3 参数）。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-29/asm/sm3.S)。配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| PolarKEM-128<br>PolarKEM-256<br>PolarKEM-512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-29/auxfunc_rvv.c) · [drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-29/drng_rvv.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。

逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| PolarKEM-128 | 3.77× | 15 |
| PolarKEM-512 | 3.61× | 15 |
| PolarKEM-256 | 3.48× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
