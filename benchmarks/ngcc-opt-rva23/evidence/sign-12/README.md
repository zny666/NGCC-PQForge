# Galas（sign-12）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-12/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Galas 为 GF(2^n) 上签名方案，核心为域乘 gf_mul（参考逐比特 shift-and-XOR）+ 宽积归约 gf_reduce_wide（参考逐比特折叠）。
- **域乘 zvbc clmul**（`gf2n_rvv.c` + `asm/gf2.S` → `_shared/gf2/clmul.S` `pqf_clmul_acc`）：逐比特串行乘（64× 运算）替换为 `vclmul/vclmulh` 无进位乘累加，schoolbook 按字展开。
- **归约折叠 clmul 化**：域乘 clmul 化后剖面显示 `gf_reduce_wide`（逐比特）成为 **76%** 瓶颈。Galas 不可约多项式低次（n=128:0x87, 160:0x2d, 256:0x425, 384:0x18041, 512:0x125），p_low 次数 ≤16，折叠 2 次即收敛；用 clmul_acc 计算 hi×p_low 替代逐比特归约。
- F 变体（域乘/归约占比高）收益最大（512F 6.86× target）；S 变体其他组件占比相对更高，端到端 1.7–2.1×（below_target，诚实归档）。
- 差分：gf2n 域乘/归约对随机输入逐位一致；完整 KAT 通过（8 参数）。

汇编入口：[asm/gf2.S](../../../../vendor/ngcc-opt-rva23/sign-12/asm/gf2.S)。

配置声明的 ISA 要求：`v`、`zvbc`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Galas-160F<br>Galas-160S<br>Galas-256F<br>Galas-256S<br>Galas-384F<br>Galas-384S<br>Galas-512F<br>Galas-512S | [gf2n_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-12/gf2n_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Galas-160F | 3.97× | 15 |
| Galas-160S | 1.95× | 15 |
| Galas-256F | 5.13× | 15 |
| Galas-256S | 1.69× | 15 |
| Galas-384F | 5.81× | 15 |
| Galas-384S | 2.13× | 15 |
| Galas-512F | 6.85× | 15 |
| Galas-512S | 2.50× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
