# C-Multi-UR-AG（kem-10）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-10/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- **GF(2^m) 域乘法**：参考位串行 `rbc_elt_ur_mul`（每次重建 64 项移位表，79/127/181 轮）→ zvbc 硬件无进位乘 `pqf_clmul_acc`（共享 `_shared/gf2/clmul.S`）。m=79/127/181（limb 2/2/3）。
- q-多项式运算（qpoly）与矩阵（rbc_mat）建立在域乘法之上，随域乘法加速自动获益，无需单独优化。
- reduce/求逆调度/nth_root/采样/序列化 ABI 逐字保留参考。
- 差分：3 域 × 500 次 × 5 运算共 7500 次逐位一致。

汇编入口：[asm/gf2.S](../../../../vendor/ngcc-opt-rva23/kem-10/asm/gf2.S)。

配置声明的 ISA 要求：`v`、`zvbc`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| CMultiURAG-128<br>CMultiURAG-256<br>CMultiURAG-512 | [rbc_elt_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-10/rbc_elt_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| CMultiURAG-128 | 38.50× | 90 |
| CMultiURAG-256 | 55.43× | 90 |
| CMultiURAG-512 | 21.17× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
