# Mito（kem-23）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-23/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Mito 为基于 GF(2)[x]/(x^n−1) 环乘的码基 KEM。参考 `gf2x.c` 的 Karatsuba 基例 `schoolbook_mul` 为逐比特移位/掩码异或（每字 64 比特 × n 字），是环乘热点。
- **zvbc 无进位乘**（`asm/gf2.S → _shared/gf2/clmul.S`）：`schoolbook_mul` 改为 `pqf_clmul_acc(c+i+j, a[i], b[j])`（vclmul/vclmulh 一次完成 64×64→128 GF(2)[x] 乘积并异或累加），内层运算量降 64×；Karatsuba 阈值由 16 降至 8 以减少递归。9 参数共用同一 `gf2x.c`（逐位一致），单胶水覆盖。
- PARAM_N 越大（512 级 n≈10⁵）环乘占比越高，收益越大（8.4×）。
- 差分：4 个代表参数（VN=161/241/1021/1661）× 60 次随机/稀疏输入 `vect_mul_1` 逐位一致。

汇编入口：[asm/gf2.S](../../../../vendor/ngcc-opt-rva23/kem-23/asm/gf2.S)。

配置声明的 ISA 要求：`v`、`zvbc`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Mito-1-128<br>Mito-1-256<br>Mito-1-512<br>Mito-1-E-128<br>Mito-1-E-256<br>Mito-1-E-512<br>Mito-2-E-128<br>Mito-2-E-256<br>Mito-2-E-512 | [gf2x_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-23/gf2x_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Mito-1-128 | 4.83× | 90 |
| Mito-1-256 | 5.74× | 90 |
| Mito-1-512 | 8.06× | 90 |
| Mito-1-E-128 | 4.74× | 90 |
| Mito-1-E-256 | 6.39× | 90 |
| Mito-1-E-512 | 7.49× | 90 |
| Mito-2-E-128 | 5.29× | 90 |
| Mito-2-E-256 | 6.66× | 90 |
| Mito-2-E-512 | 8.42× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
