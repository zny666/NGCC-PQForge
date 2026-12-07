# BAG-Piglet（kem-04）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-04/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- BAG-Piglet 为 Gabidulin 秩度量码基 KEM，域乘 over GF(2^m)（rbc_elt），哈希用 NGCC SM3。
- **zvbc 无进位乘域乘**（`asm/gf2.S → _shared/gf2/clmul.S`）：rbc_elt_mul 的比特串行乘 → clmul。
- **硬件 SM3**（`asm/sm3.S`）：auxfunc 的 sm3_bit_compress 委托 K3 硬件 SM3。
- **组件剖面核实（pcprof）**：bag_piglet_128 优化前 `sm3_bit_compress`（软件 SM3）占 **35.5%**、`rbc_elt_reduce` 占 **33.3%**、clmul_acc 仅 10.2%。**修正此前「端到端由其他运算主导」的含糊归因——实为软件 SM3 + 域归约主导。** 加入硬件 SM3 后 128 由 2.08× below_target 提升至 2.81× pass，全 4 参数达标。
- 剩余优化点：rbc_elt_reduce（迭代 gf2 折叠，~33%）尚未向量化，可进一步探索。
- 差分：完整 KAT 通过（4 参数）。

汇编入口：[asm/gf2.S](../../../../vendor/ngcc-opt-rva23/kem-04/asm/gf2.S)、[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-04/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvbc`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| bag_piglet_128<br>bag_piglet_256<br>bag_piglet_384<br>bag_piglet_512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-04/auxfunc_rvv.c)<br>[rbc_elt_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-04/rbc_elt_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| bag_piglet_128 | 2.82× | 90 |
| bag_piglet_256 | 3.28× | 90 |
| bag_piglet_384 | 3.21× | 90 |
| bag_piglet_512 | 4.06× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
