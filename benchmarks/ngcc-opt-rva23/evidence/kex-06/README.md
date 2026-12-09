# MAMBA-NIKE（kex-06）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-06/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- 参考 poly_convolution 用 **int64 递归 Toom-Cook-4** 算全整数积再折叠 mod x^n+1。因 q=2^13 整除 2^16，改为 **uint16 模 2^16 单层 Toom-Cook**（移植 aarch64 nike_mul 算法）：七点评估 {inf,2,1,-1,1/2,-1/2,0}（1/2 缩放 8 倍）→ 七个 64×64 schoolbook 块卷积（mod 2^16）→ 插值（Toom 除法用奇模逆元 3^-1=43691、9^-1=36409、15^-1=61167，/2、/4 用借位修正）→ 折叠 mod q。
- **RVV 落地**（`asm/nike.S`，由验证正确的 uint16 C 内核经 gcc -O3 全 march 生成）：`pqf_nike_eval7`（七点评估移位加）、`pqf_nike_conv64_acc`（64×64 schoolbook 模 2^16 累加，e16 vmul.vx）、`pqf_nike_interp7`（插值，e16+宽化 e32 模逆元乘+窄化）。poly_rvv.c 复用 aarch64 平台中立胶水。
- 关键正确性点：out 累加须用**计算后的高半 s0..s6**（非原始输入 h0..h6）；插值精度 mod 2^16 中间量高 3 位可有误差，但折叠 mod q=2^13 正确（差分 mod 2^13 逐位一致，mod 2^16 比较会误报）。
- uint16（16 lane）替代 int64（1 lane）+ 更廉价运算，5/5 参数 4.47–7.29× target。

汇编入口：[asm/nike.S](../../../../vendor/ngcc-opt-rva23/kex-06/asm/nike.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| MAMBA-NIKE-128<br>MAMBA-NIKE-192<br>MAMBA-NIKE-256<br>MAMBA-NIKE-384<br>MAMBA-NIKE-512 | [poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-06/poly_rvv.c) |

## ⚠ 已发布数据不可复现（HEAD 缺陷，待修）

**当前提交的 overlay 无法链接**：`poly_rvv.c` 声明并调用 `pqf_nike_interp7`，但 `asm/nike.S` 只定义了 `pqf_nike_eval7`、`pqf_nike_conv64_acc`、`pqf_nike_conv64`、`pqf_nike_conv32`，**全仓库没有 `pqf_nike_interp7` 的定义**。以 harness 同款流程构建报 `undefined reference to pqf_nike_interp7`。

该缺陷自引入 commit `0ba276643` 起即存在（`git log -S` 确认该符号从未被定义过），因此本目录表格中的 4.5–7.3× 与 CSV 中 kex-06 的 5 行**无法从当前提交源码复现**。

修复需要补回 7 点 Toom-Cook 插值核（求值点为 `inf, 2, 1, -1, 1/2, -1/2, 0`，其中 `1/2` 点按 8 倍缩放），且需在 mod 2^16 下处理 `/12` 等非可逆除法——`poly_rvv.c` 的注释说明其依赖"仅一层 Toom、结果模 q = 2^13"的精确性论证。在补回并重新通过 KAT 与配对确认之前，**不应把本候选的数据视为已验证**。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| MAMBA-NIKE-128 | 2.13× | 15 |
| MAMBA-NIKE-192 | 2.96× | 15 |
| MAMBA-NIKE-256 | 2.90× | 15 |
| MAMBA-NIKE-384 | 2.23× | 15 |
| MAMBA-NIKE-512 | 2.31× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
