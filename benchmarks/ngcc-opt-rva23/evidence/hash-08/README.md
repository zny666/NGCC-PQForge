# Duet（hash-08）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-08/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Duet 为 1920 位（512 参数为 960 位）状态置换海绵哈希，state = `uint64[6][5]`（512 为 `[3][5]`）。每轮 sb（比特切片 5-bit S 盒）+ l30/l15（30/15 字模 xor 线性层）+ l64（逐字 rotl 三重）+ AC。perf 剖面：`permutation1920` 占 **99%**（self）。
- **l30/l15 全展开（关键收益）**：参考线性层 `out[i]=in[i]^in[(i+3)%30]^…` 含运行时 `%30` 与双重间接 load（`in[I[i]]`），是主要瓶颈。改为**按字面常量下标全展开** 30/15 条语句，编译器得以寄存器分配与乱序调度 load，消除间接访存瓶颈——单项即由 ~2.2× 提升至 ~4.6×。曾试 vrgather m8（vl=30）向量化，实测反而更慢（K3 大 vl vrgather 昂贵），故采用展开标量。
- **sb 向量化**（`asm/duet.S` `pqf_duet_sb`）：比特切片 S 盒按列向量化（e64 m2，6 列 vl=6），`vand`/`vxor`/`vxor.vi`（取反）组合 ~51 布尔运算。**512 参数仅 3 列**，vl=3 跨步访存开销超过收益，实测向量化反而更慢，故 512 的 sb 保持标量。
- **l64 向量化**（`pqf_duet_l64`）：逐字 `rotl(i)^rotl(i+21)^rotl(i+43)`（i 为字序号），e64 m4 循环 + zvbb `vror.vv` 逐 lane 旋转量，预计算 (64-shift)&63 旋转量表。
- 完整 KAT 通过（3 参数），sb/l64/l30 各 5000 组随机状态差分匹配参考。

汇编入口：[asm/duet.S](../../../../vendor/ngcc-opt-rva23/hash-08/asm/duet.S)。

配置声明的 ISA 要求：`v`、`zvbb`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Duet-512 | [duet_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-08/duet_512_rvv.c) |
| Duet-768 | [duet_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-08/duet_768_rvv.c) |
| Duet-1024 | [duet_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-08/duet_1024_rvv.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Duet-512 | 3.64x | 15 |
| Duet-768 | 4.64x | 15 |
| Duet-1024 | 4.74x | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
