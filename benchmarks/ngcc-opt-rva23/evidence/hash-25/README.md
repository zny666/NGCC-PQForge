# TaiChi（hash-25）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-25/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- TaiChi 为 1920 位状态置换哈希，`A[30]` uint64，12 轮，每轮 MRM（线性反馈）+ 5-bit S 盒 + K2  lane 置换 + AC。perf 剖面：`P1920` 占 **97%**（self）。
- **MRM 标量全展开（关键收益）**：MRM 反馈 `y[i]=y[n1]^ROTL64(y[n2],m)`（16 步，5 列独立）含表间接 load。曾试按列向量化（e64 vl=5），但 16 步串行依赖链延迟主导，仅 ~2.3×；改为**按字面常量下标全展开**的标量版本，编译器对 5 列独立链做 ILP 调度并消除间接访存，升至 ~2.9×。与 Duet l30 同一经验：展开常量下标优于延迟受限的窄向量。
- **S 盒向量化**（`asm/taichi.S` `pqf_taichi_sbox`）：6 组 5 字比特布尔 S 盒，按组作 lane（e64 m2，vl=6，跨步 stride 40），`vand`/`vxor`/`vxor.vi` 组合。
- **K2 置换全展开**：`next[(10*(n+1)%31)-1]=cur[n]` 改为 30 条字面下标搬移，消除运行时模运算。
- **RC 常量 hoist**：参考每次调用 `precompute_RC()`（120 步 LFSR）重算轮常量；改为一次性 `static const RC[120]` 常量表，消除每调用开销（~1.4×→2.3×）。
- 完整 KAT 通过（3 参数），S 盒/MRM 各 5000 组随机状态差分匹配参考。

汇编入口：[asm/taichi.S](../../../../vendor/ngcc-opt-rva23/hash-25/asm/taichi.S)。

配置声明的 ISA 要求：`v`、`zvbb`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。三参数 P1920 相同，共用同一替换策略。

| 参数 | 接入源码 |
| --- | --- |
| TaiChi-512 | [taichi_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-25/taichi_512_rvv.c) |
| TaiChi-768 | [taichi_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-25/taichi_768_rvv.c) |
| TaiChi-1024 | [taichi_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-25/taichi_1024_rvv.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| TaiChi-512 | 2.90x | 15 |
| TaiChi-768 | 3.24x | 15 |
| TaiChi-1024 | 3.17x | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
