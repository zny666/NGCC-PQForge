# QuantaSylva（hash-24）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-24/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- **G_along（ChaCha 风格 ARX 四分之一轮）**：16 个四元组并行。axis0 连续 16 字块（a=s[0..15]…），axis1 stride-4 字。w=64 用 e64 m4 + `vror.vi`；w=32 值为 uint64 低 32 位，用 e64 加载 + 移位旋转（vsll/vsrl/vor）+ 掩码。
- **apply_plane（字置换）**：`vrgather.vv`。e64 m8 在 VLEN=256 下 VLMAX=32，置换保持低/高 32 字半区，故分两个 32 字块 gather（高半区索引减 32）。
- E3/R3/F3 与 sponge/padding 逐字保留参考。
- 差分：3 参数 × 150 次（含非字节对齐位长）450 次逐位一致。
- **QSH-512 below_target**：w=32 移位旋转比 vror 指令多，收益有限（2.12×）。

汇编入口：[asm/qsh.S](../../../../vendor/ngcc-opt-rva23/hash-24/asm/qsh.S)。

配置声明的 ISA 要求：`v`、`zvbb`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| QSH-512<br>QSH-768<br>QSH-1024 | [qsh_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-24/qsh_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| QSH-1024 | 2.59× | 90 |
| QSH-512 | 2.12× | 90 |
| QSH-768 | 2.60× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
