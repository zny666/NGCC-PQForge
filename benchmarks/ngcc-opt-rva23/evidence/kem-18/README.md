# Loong（kem-18）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-18/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Loong 为模 Q=8191（2^13−1，梅森素数）格 KEM（N=12/16/20/24），环乘用 negacyclic 矩阵 + 竖式 poly_mul，哈希用 NGCC SM3。
- **向量化竖式环乘**（`asm/poly.S` `pqf_loong_mulacc`）：`vwmul.vx`（e16→e32 宽化符号乘）条带化累加 t[i+j] += a[i]·b[j]。
- **向量化梅森归约折叠**（`asm/fold.S` `pqf_loong_fold`）：negacyclic 折叠 c[i]=standard_mod(t[i]−t[i+N]) 的分支化梅森归约（|x|、两次 (a>>13)+(a&0x1FFF)、条件减 Q、符号修正）改为 e32 无分支向量（vmax 取绝对值、vmsgeu/vmsne 掩码、vrsub 符号修正、vnclip 窄化）。
- **硬件 SM3**（`asm/sm3.S`）：auxfunc/drng sm3_bit_compress 委托 K3 硬件 SM3。
- **组件剖面核实（pcprof）**：Loong128 优化前 SM3 占 **~38%**（pqf_sm3_hw_compress 21% + sm3_bit 17%）、矩阵/竖式 ~46%。**修正此前「SM3 占比相对低」的推断——SM3 实为显著占比（已硬件化）；剩余瓶颈为矩阵运算中的标量 standard_mod。** 向量化折叠归约后 Loong128 由 2.40× below_target 提升至 2.61× pass，全 4 参数达标。
- 差分：完整 KAT 通过（4 参数；修正了折叠内核 c 游标在 N>16 双 chunk 时的步进错误）。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-18/asm/sm3.S)、[asm/poly.S](../../../../vendor/ngcc-opt-rva23/kem-18/asm/poly.S)、[asm/fold.S](../../../../vendor/ngcc-opt-rva23/kem-18/asm/fold.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Loong128<br>Loong256<br>Loong384<br>Loong512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-18/auxfunc_rvv.c)<br>[drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-18/drng_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-18/poly_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Loong128 | 2.65× | 90 |
| Loong256 | 2.54× | 90 |
| Loong384 | 3.00× | 90 |
| Loong512 | 2.85× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
