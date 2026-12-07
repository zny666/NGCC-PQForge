# Mithril（kem-22）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-22/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Mithril 为 Ring-LWR KEM（RRLWR_N=128，u16 系数 mod 2^13），环乘用 Toom-4，基例为 32×32 Karatsuba（`karatsuba32_simple_u16`，~576 标量乘）；哈希用 NGCC SM3。
- **向量化 mul32**（`asm/poly32.S`）：以 RVV e16 m2 `vmul.vx`（32 lane）替代 Karatsuba 基例——每 i 一次 32 宽乘加（out[i..i+31] += a[i]·b），128 向量指令 vs ~576 标量乘 + 千余加法。Toom-4 折叠/插值保留 C（gcc 自动向量化点式 u16 循环）。
- **硬件 SM3**（`asm/sm3.S → _shared/sm3/hw_compress.S`）：auxfunc 的 sm3_bit_compress 委托 K3 硬件 SM3（NGCC 变体）。
- 差分：完整 KAT 通过；mul32 与参考 Karatsuba 基例数学等价（u16 回绕乘）。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-22/asm/sm3.S)、[asm/poly32.S](../../../../vendor/ngcc-opt-rva23/kem-22/asm/poly32.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Mithril-128<br>Mithril-256<br>Mithril-512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-22/auxfunc_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-22/poly_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Mithril-128 | 3.08× | 90 |
| Mithril-256 | 3.17× | 90 |
| Mithril-512 | 3.10× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
