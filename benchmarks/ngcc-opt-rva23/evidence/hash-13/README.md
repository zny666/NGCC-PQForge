# JuziHash（hash-13）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-13/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Juzi 为 256 字节状态、24 轮 SPN 置换（每轮 add_rc → subbytes → MDS → byteperm）。
- **墙钟剖面（pcprof ITIMER_PROF，非运算计数）**：参考 `juzi_update_dm`（含内联 subbytes/byteperm/add_rc）占 **69.1%**、`juzi_ref_mds_group` 占 **29.2%**。
- **subbytes 向量化**（`asm/juzi.S` `pqf_juzi_subbytes`）：S-box 为 3 次依赖的 16 项 nibble 查表（r1=l0^S4[r0], r2=r0^S4[r1], r3=r1^S4[r2]）。用 e8 m4（128 字节/迭代，2 迭代覆盖 256 字节）+ 3 条 `vrgather.vv`（16 项表驻留 v8）并行处理全部字节，替代逐字节标量查表。
- **MDS 向量化**（`pqf_juzi_mds`）：GF(2^8) 循环矩阵 [2,3,1,1]，xtime=(x<<1)^((x>>7)?0x1b:0) 用 e8 m1（32 字节/块）`vsll/vsrl/vmsne+vxor.vx` 掩码归约，4 块并行 XOR 组合，2 组覆盖 256 字节。
- **byteperm 向量化**（`pqf_juzi_byteperm`）：3 种模式（round%3）的字节旋转预计算为 256 字节索引表（`.rodata`，已校验为合法置换），单条 `vrgather.vv`（e8 m8）完成整状态置换，替代带模运算的标量 rotate_left + memcpy。
- 仅 subbytes+MDS 时 2.45×/2.26×；加入 byteperm 后提升至 3.57×/3.55×（target）。
- 完整 KAT 通过（512/1024 两参数）。

汇编入口：[asm/juzi.S](../../../../vendor/ngcc-opt-rva23/hash-13/asm/juzi.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| JuziHash-512 | [juzi512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-13/juzi512_rvv.c) |
| JuziHash-1024 | [juzi1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-13/juzi1024_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| JuziHash-1024 | 3.96× | 90 |
| JuziHash-512 | 4.00× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
