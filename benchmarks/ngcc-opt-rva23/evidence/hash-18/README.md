# Megascon（hash-18）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-18/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Megascon 为 2048 位状态置换海绵哈希，State2048 = uint64 w[8][4]。每轮 chichi（chi 型非线性）+ bitperm（行置换）+ row_mix（循环 rotl 混合）+ add_constant。perf 剖面：`permute2048_scalar` 占 **94%**（self）。
- **chichi + bitperm 融合**（`asm/megascon.S` `pqf_megascon_chichi`）：chichi 为 `x^(~y&z)` 型布尔层，4 列相互独立 → e64 m1（vl=4）按列向量化，zvbb `vandn`（a&~b）+ `vxor` 组合；bitperm 是 BIT_PERM[8] 的**整行字置换**（非比特级），直接把 chichi 输出行 r 存到目标行 BIT_PERM[r]，省去独立 bitperm 遍。8 行输入常驻寄存器后再写出，保证读原始值。
- **row_mix 向量化**（`pqf_megascon_rowmix`）：每行 4 字循环混合 `x[k]=t[k]^rotl(t[k+1],A)^rotl(t[k+2],B)^rotl(t[k+3],C)^rotl(t[k],D)`，8 行旋转常量各异 → 按行作 lane（e64 m2，vl=8），zvbb `vror.vv` 以逐 lane 旋转量一次完成 8 行；4 列经跨步加载（stride 32）取入寄存器，预计算 (64-A)&63 等旋转量表。
- 仅 chichi 融合时 ~1.17×（row_mix 仍占 ~80%）；加入 row_mix 向量化后升至 ~2.9×（4/4 pass）。row_mix 是主要收益来源。
- 完整 KAT 通过（4 参数），chichi/row_mix 各 5000 组随机状态差分匹配参考。

汇编入口：[asm/megascon.S](../../../../vendor/ngcc-opt-rva23/hash-18/asm/megascon.S)。

配置声明的 ISA 要求：`v`、`zvbb`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| MEGASCON-384 | [megascon_384_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_384_rvv.c) |
| MEGASCON-512 | [megascon_512_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_512_rvv.c) |
| MEGASCON-768 | [megascon_768_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_768_rvv.c) |
| MEGASCON-1024 | [megascon_1024_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_1024_rvv.c) |
| MEGASCON-384-XOF-256<br>MEGASCON-384-XOF-1024<br>MEGASCON-384-XOF-2048 | [megascon_384_xof_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_384_xof_rvv.c) |
| MEGASCON-512-XOF-256<br>MEGASCON-512-XOF-1024<br>MEGASCON-512-XOF-2048 | [megascon_512_xof_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_512_xof_rvv.c) |

## 扩展覆盖：六个 XOF 参数

原先只覆盖 MEGASCON-384/512/768/1024。两个 XOF 源目录（`MEGASCON-384-XOF`、`MEGASCON-512-XOF`）各构建三个输出长度（256/1024/2048），共 6 个模块。

变换与已覆盖参数完全相同、且只有两处：加 `pqf_megascon_chichi`/`pqf_megascon_rowmix` 两个声明，把 `permute2048_scalar` 里的 `chichi_scalar`/`bitperm_scalar`/`row_mix_scalar` 三次标量调用换成这两个 asm 内核调用。XOF 文件与对应普通参数的首个实质代码差异在第 137 行（置换之后），故直接对 XOF 源文件施加同一变换即可，吸收/squeeze 尾部逐字保留：[megascon_384_xof_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_384_xof_rvv.c)、[megascon_512_xof_rvv.c](../../../../vendor/ngcc-opt-rva23/hash-18/megascon_512_xof_rvv.c)。

6 个 XOF 完整 KAT 通过，全部达 `pass`（2.77–3.09×）；连同 4 个普通参数共 **10/10 pass**（2.77–3.20×）。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| MEGASCON-1024 | 2.95x | 15 |
| MEGASCON-384 | 3.19x | 15 |
| MEGASCON-384-XOF-1024 | 2.83x | 15 |
| MEGASCON-384-XOF-2048 | 2.77x | 15 |
| MEGASCON-384-XOF-256 | 3.04x | 15 |
| MEGASCON-512 | 3.20x | 15 |
| MEGASCON-512-XOF-1024 | 2.85x | 15 |
| MEGASCON-512-XOF-2048 | 2.79x | 15 |
| MEGASCON-512-XOF-256 | 3.09x | 15 |
| MEGASCON-768 | 2.93x | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
