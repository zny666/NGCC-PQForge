# C Hash（hash-03）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-03/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- **整轮 nibble SPN 向量化**（e8）：SBOX 16 项 vrgather（384 nibble 分 3×128 块 m4）；9 次行混合 vxor（m2）+ 列常量；6 行×4 子轮 L/R 线性变换（T1=L^R rotl P1 vrgather，L^=T1，R=rotr1(R^T1)，m1）；轮常数注入。
- 参考为逐 nibble 标量 SPN（384 nibble × 28 轮），RVV e8 单指令处理 128–256 nibble，收益显著。
- 差分：2 参数 × 150 次（含非字节对齐位长）300 次逐位一致。

汇编入口：[asm/chash.S](../../../../vendor/ngcc-opt-rva23/hash-03/asm/chash.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| CHash_512<br>CHash_1024 | [chash_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-03/chash_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| CHash_1024 | 5.47× | 90 |
| CHash_512 | 5.49× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
