# MasterCube（hash-17）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-17/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- MasterCube 为 SIMON 型分组置换哈希，状态 mc_state = 96 个 uint16（左右半各 xy_slice[6][8] = 48 lane）。
- **墙钟剖面（pcprof，193 个模块内采样）**：`MasterCube1024_plain`（内联 _core）占 **76.7%**、`_core_inverse` 17.1%、`ShiftRows` 5.2%。核心热点 MAndRXs：`state_r[i][j] = (ror16(x,alpha) & ror16(x,beta)) ^ ror16(x,gamma) ^ y`。
- **关键区分**：MAndRXs 是 **48 个独立 uint16 lane 的逐元素运算**（无串行依赖链），不同于比特切片 SWAR（uint64 位平面已 64 路并行）或串行 ARX。故 RVV e16 宽向量化有收益。
- **RVV 落地**（`asm/mcube.S` `pqf_mc_mandrxs`）：e16 m4（vl=48）+ zvbb `vror.vx` 三次 16 位旋转 + `vand`/`vxor` 组合，单内核覆盖全部 48 lane，替代 6×8 标量循环（每 lane 3 次 ror16 各需移位+或+掩码）。
- 此前结构普查把 MasterCube 归为"SIMON 型标量 SWAR POOR"，逐个剖面核实纠正：其 uint16 lane 逐元素结构实为 RVV 友好，落地后 3/3 pass。
- 完整 KAT 通过（3 参数）。

汇编入口：[asm/mcube.S](../../../../vendor/ngcc-opt-rva23/hash-17/asm/mcube.S)。

配置声明的 ISA 要求：`v`、`zvbb`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| MasterCube-512 | [mcube_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-17/mcube_512_rvv.c) |
| MasterCube-768 | [mcube_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-17/mcube_768_rvv.c) |
| MasterCube-1024 | [mcube_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-17/mcube_1024_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| MasterCube-1024 | 2.58× | 90 |
| MasterCube-512 | 2.55× | 90 |
| MasterCube-768 | 2.57× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
