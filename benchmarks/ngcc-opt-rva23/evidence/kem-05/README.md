# BIKE-MLThre（kem-05）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-05/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- BIKE 为 GF(2)[x]/(x^r−1) 上 QC-MDPC 码 KEM，r=12323/24659/40973。参考 gf2x 核心**逐位低效**：`xor_cyclic_shift` 对 R_BITS 逐位 get_bit/toggle_bit，`poly_from_bytes`/`ntl_split_polynomial` 亦逐位；`ntl_mod_mul` 稀疏乘对每个置位比特做一次 O(R_BITS) 逐位循环移位异或。
- **字级重构**（`ntl_rvv.c`，移植 aarch64 ntl_core 结构）：多项式打包为 uint64 字（ring_from_bytes memcpy+mask）；循环旋转 x^s·p mod (x^r+1)=(p<<s)^(p>>(r−s)) 字级计算；Euclid 求逆（ntl_mod_inv）用字级 poly_xor_shift + xor_ring_rotation（rotated_word 双窗口 funnel）。
- **RVV 稀疏乘内核**（`asm/bike.S` `pqf_bike_rot`）：ntl_mod_mul 预构建双周期循环缓冲 p2（一次），每个稀疏置位比特的旋转累加用 e64 m4 宽 funnel 移位（base=(r−shift)/64, off=(r−shift)%64 恒定）+ vxor，替代逐位 gather。
- 复杂度由 O(weight·R_BITS) 逐位降为 O(weight·R_WORDS) 字级（~64× 更少运算）且向量化。128/256/512 端到端 8.6–19× target。
- 完整 KAT 通过（3 参数）。

汇编入口：[asm/bike.S](../../../../vendor/ngcc-opt-rva23/kem-05/asm/bike.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| BIKE_v2_128<br>BIKE_v2_256<br>BIKE_v2_512 | [ntl_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-05/ntl_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| BIKE_v2_128 | 8.53× | 15 |
| BIKE_v2_256 | 17.69× | 15 |
| BIKE_v2_512 | 18.60× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
