# Thunder（hash-33）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-33/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Thunder 为 Keccak 型 1600 位置换哈希，state[25] uint64，12 轮，每轮 iota + pho + theta + pi + chi。perf 剖面：theta_step 50% + chi_step 29% + pi_step（优化后升至 43%）+ pho_step 12.5%。
- **theta 按列向量化**（`asm/thunder.S` `pqf_thunder_theta`）：与逐行归约的 Keccak 变体不同，Thunder 的 P/Q 是**列奇偶**（P[x]=⊕_y state[x+5y]），可按 5 列作 lane（e64 m2 vl=5）直接对 5 个行向量 vxor 得到，**无需标量归约**；Q 用 zvbb `vror.vi`（theta_rotc={41,50,6,10,27}）后 vxor。E/F 由 P/Q 的循环移位（vrgather idx1/idx3/idx4）+ `vror.vi` 组合，状态更新 `vror.vi`(F,(theta_rotc[y]+u)%64)。
- **chi 按列向量化**（`pqf_thunder_chi`）：5 列独立比特布尔 `t3^((~t1)&t2&(~t4))` 等，zvbb `vandn`（a&~b）两级 + `vxor`，单内核覆盖 5 列。
- **pho 向量化**（`pqf_thunder_pho`）：逐 lane 变旋转 `ROTR(state[i],pho_rotc[i])`，e64 m8（vl=25）+ `vror.vv` 逐 lane 旋转量表。
- **pi 全展开（关键收益）**：pi_step `tmp[i]=state[pi_piln[i]]` 含间接 load，优化 theta/chi 后升至 43%；改为 25 条**字面常量下标**搬移，消除间接访存瓶颈（与 Duet l30 同一经验）。
- 完整 KAT 通过（3 参数），theta/chi 各 5000 组随机状态差分匹配参考。

汇编入口：[asm/thunder.S](../../../../vendor/ngcc-opt-rva23/hash-33/asm/thunder.S)。

配置声明的 ISA 要求：`v`、`zvbb`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Thunder-512 | [thunder_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-33/thunder_512_rvv.c) |
| Thunder-768 | [thunder_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-33/thunder_768_rvv.c) |
| Thunder-1024 | [thunder_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-33/thunder_1024_rvv.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Thunder-512 | 3.33× | 15 |
| Thunder-768 | 3.36× | 15 |
| Thunder-1024 | 3.28× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。