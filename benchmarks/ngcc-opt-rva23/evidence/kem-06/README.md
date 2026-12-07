# BRA（kem-06）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-06/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- **GF(2^m) 域乘法**：参考位串行移位-XOR `rbc_elt_ur_mul`/`ur_sqr` → zvbc 硬件无进位乘 `pqf_clmul_acc`（`vclmul.vv`/`vclmulh.vv`，共享 `_shared/gf2/clmul.S`）。m=67/83/127（均 2 limb）。
- reduce 稀疏模数折叠、求逆调度（M-2 步，现运行于快速乘法）、nth_root、采样/序列化 ABI 逐字保留参考。
- 差分：3 域 × 500 次 × 5 运算（mul/ur_mul/sqr/inv/reduce）共 7500 次逐位一致。

汇编入口：[asm/gf2.S](../../../../vendor/ngcc-opt-rva23/kem-06/asm/gf2.S)。

配置声明的 ISA 要求：`v`、`zvbc`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| BRA-128<br>BRA-256<br>BRA-512 | [rbc_elt_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-06/rbc_elt_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| BRA-128 | 33.46× | 90 |
| BRA-256 | 42.66× | 90 |
| BRA-512 | 61.91× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
