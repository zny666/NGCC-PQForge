# VDOO（sign-33）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-33/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- VDOO 为多元二次签名，热点 _gf256v_madd_u32（GF(256)=GF(16)[X]/(X²+X+xy) 塔域 u32 SWAR 矩阵乘加，占 keygen 79%）。
- **RVV e32m4 宽位运算**（`rvv_*_vdoo_256.c`，`#undef gf256v_madd` 重定义）：把 GF4/GF16/GF256 塔域的掩码/移位/AND/XOR 向量化（32 u32=128 GF256 元素/迭代）；指针非 4 字节对齐时回退标量（K3 无 Zicclsm）。
- 完整 KAT 通过。实测仅 **vdoo_256 keygen 1.43×/E2E 1.42×** 正收益（below_target）；vdoo_128 0.98×、vdoo_512 0.97× 中性偏负（size_batch 对齐回退 + K3 向量 ~1 op/cycle 对已 4 路 SWAR 收益有限），故**只采用 vdoo_256**，128/512 回退参考。sign/verify 不含该 madd，不变。

汇编入口：[asm/gf256.S](../../../../vendor/ngcc-opt-rva23/sign-33/asm/gf256.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| vdoo_256 | [rvv_blas_comm_vdoo_256.c](../../../../vendor/ngcc-opt-rva23/sign-33/rvv_blas_comm_vdoo_256.c)<br>[rvv_parallel_matrix_op_vdoo_256.c](../../../../vendor/ngcc-opt-rva23/sign-33/rvv_parallel_matrix_op_vdoo_256.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| vdoo_256 | 1.42× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
