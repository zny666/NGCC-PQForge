# MasterCube（hash-17）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-17/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- MasterCube 为 SIMON 型分组置换哈希，状态 mc_state = 96 个 uint16（左右半各 xy_slice[6][8] = 48 lane）。每轮含 CrossMixs、SwapRows、6×MAndRXs、MixColumns、ShiftRows、MixRows、AddConstant。
- **关键区分**：MAndRXs 是 **48 个独立 uint16 lane 的逐元素运算**（无串行依赖链），不同于比特切片 SWAR（uint64 位平面已 64 路并行）或串行 ARX。故 RVV e16 宽向量化有收益。
- **第一阶段（MAndRXs 内核）**：`asm/mcube.S` `pqf_mc_mandrxs` e16 m4（vl=48）+ zvbb `vror.vx` 三次 16 位旋转 + `vand`/`vxor`，单内核覆盖 48 lane。落地 3/3 pass（~2.55×）。
- **第二阶段（剩余热点复查，perf 确认仅 MAndRXs 占 14.65%，~83% 仍标量）**：把其余逐元素/移位子操作全部 RVV 化（`asm/mcube.S`）：
  - `pqf_mc_shiftrows`：左右半各 48 lane，预计算 vrgather 索引一次完成逐行循环移位（左行 i 左旋 i、右行 i 右旋 i）。
  - `pqf_mc_crossmixs`：pair64[6][4] 视为 6 个 e64m1（vl=4）块，`out[i]=x[i]^x[(i+1)%6]^x[(i+4)%6]`，12 vxor 替代标量逐列循环。
  - `pqf_mc_mixcolumns`：4 组三行逐元素 XOR（e16 vl=8）；**注意第一/二循环公式不同**（首组 r0'=r2^r4，次组 r0'=r0^r4），用 MIXCOL/MIXCOLB 两宏分别处理（差分测试捕获此差异）。
  - `pqf_mc_mixrows`：每行 `x[j]=tmp[(j-2)%8]^tmp[j]^tmp[(j+2)%8]`，预计算 ±2 vrgather 索引，48 lane 两半各 2 gather+2 vxor。
- **第三阶段（融合 6×MAndRXs）**：`pqf_mc_mandrxs6`/`_inv` 把每轮 6 次 MAndRXs 融合为单内核，左右半常驻 e16m4 寄存器（v8/v12），消除 6 次调用间的冗余 load/store；正/逆序各一内核。
- 逐步实测：2.55× → 子操作 RVV 化 4.7× → 融合 MAndRXs **5.2×（3/3 target）**。剩余 SwapRows（memcpy）/AddConstant 与跨子操作寄存器常驻为边际点。
- 完整 KAT 通过（3 参数），各内核 200–300 组随机状态差分匹配参考。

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

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| MasterCube-1024 | 5.28× | 90 |
| MasterCube-512 | 5.32× | 90 |
| MasterCube-768 | 5.32× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
