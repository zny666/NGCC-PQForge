# MAMBA-NIKE（kex-06）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-06/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- 参考 `poly_convolution` 用 **int64 递归 Toom-Cook-4** 算全整数积再折叠 mod x^n+1。因 q=2^13 整除 2^16，改为 **uint16 模 2^16 单层 Toom-Cook**（移植 aarch64 nike_mul 算法）：七点评估 {inf,2,1,-1,1/2,-1/2,0}（1/2 点缩放 8 倍）→ 七个点积由重叠的 64×64 schoolbook 块累加而成（mod 2^16 精确）→ 插值 → 折叠 mod q。
- **RVV 落地**（`asm/nike.S`）：`pqf_nike_eval7`（七点评估，纯移位加，e16 m1）、`pqf_nike_conv64_acc`（64×64 schoolbook 模 2^16 累加，e16 m4 `vmul.vx`+`vadd.vv`）、`pqf_nike_interp7`（插值，e16 m2，对 2k 个积下标逐点求解并累加到 `out[i+j*k]`，相邻 j 的区间互相重叠）。`poly_rvv.c` 复用 aarch64 平台中立胶水。
- **Toom 除法**：`/12` = `>>2` 后乘 3^-1=43691，`/18` = `>>1` 后乘 9^-1=36409，`/15` = 直接乘 15^-1=61167。e16 `vmul.vx` 本身就只保留低 16 位，**无需宽化到 e32 再窄化**。
- **位预算**：每做一次 `/2` 就损失 1 个已知位，因此经过 `/12`、`/18`、`/15` 后各系数仍模 2^13 正确——正好是最终 `& (q-1)` 所需。中间量**不需要任何掩码**：≥13 位的部分永远不会再进入右移。
- uint16（16 lane）替代 int64（1 lane）+ 更廉价运算，5/5 参数端到端 6.45–10.24×，全部 `target`。

汇编入口：[asm/nike.S](../../../../vendor/ngcc-opt-rva23/kex-06/asm/nike.S)。

配置声明的 ISA 要求：`v`。

## 补全 aarch64 移植：接入两份 SM3

aarch64 的 kex-06 overlay 替换 `auxfunc.c`、`drng.c`、`poly.c`、`nike.c` 四份源码，而 rva23 侧此前只替换了 `poly.c`。本候选在 `auxfunc.c` 与 `drng.c` 里各有一份契约与共享内核完全相同的 `sm3_bit_compress`，且被真实 API（`KEX_AlgorithmInstance.c`）调用，故本轮把两份一并接到 [`_shared/sm3/hw_compress.S`](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S)（zvksh 草案编码），只替换压缩函数体，其余逐字保留。

增量（相对补回插值核后的版本）：MAMBA-NIKE-128 1.027×、192 1.032×、256 1.038×、384 1.011×、512 1.002×。完整 KAT 5/5 通过，配对 `--qualify` 5/5 `target`。SM3 只占本协议耗时的一小部分，主体仍是 Toom 卷积。

**已测量并排除**：`pqf_nike_conv64_acc` 的链拆分（把 b 拆成 2 条 m2 / 4 条 m1 互不重叠链以隐藏 load-to-use 延迟）实测 0.94× / 0.85×，m4 展开 8 次也只有 1.02×。该内核是吞吐受限而非延迟受限，0.321 周期/MAC 已接近 m4 每拍 4 beat 的下界。

## 正确性验证

- [tests/interp7_model.py](../../../../vendor/ngcc-opt-rva23/kex-06/tests/interp7_model.py)：插值代数的可执行规格（mod 2^16 模型），与精确整数 schoolbook 卷积折叠到 Z_8192[x]/(x^n+1) 逐位比对，n=256/512/1024，含满 16 位输入。
- [tests/verify_conv.c](../../../../vendor/ngcc-opt-rva23/kex-06/tests/verify_conv.c) + [tests/run_verify.sh](../../../../vendor/ngcc-opt-rva23/kex-06/tests/run_verify.sh)：板上差分测试，5 个参数各 57 例（全零、全 8191、全 1、冲激、交替、40 例 q 域随机、12 例满 16 位随机），同时对照参考 Toom-4 与独立 schoolbook，全部 `ALL OK`。
- 完整作者 KAT：5/5 `PASS`；配对 AB/BA `--qualify`（cpu2，3 批 × 5 样本）5/5 `target`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| MAMBA-NIKE-128<br>MAMBA-NIKE-192<br>MAMBA-NIKE-256<br>MAMBA-NIKE-384<br>MAMBA-NIKE-512 | [poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-06/poly_rvv.c) |

## 已修复的可复现性缺陷

首次提交的 overlay（commit `0ba276643`）**无法链接**：`poly_rvv.c` 声明并调用 `pqf_nike_interp7`，但全仓库没有该符号的定义（`git log --all -S` 确认从未被定义过），以 harness 同款流程构建报 `undefined reference to pqf_nike_interp7`。因此原先发布的 2.13–2.96× 端到端数据无法从提交源码复现，本目录曾就此挂出警示。

现已按 `pqf_nike_eval7` 实际使用的求值点顺序补回 `pqf_nike_interp7`，完成上述差分验证与完整 KAT，并重新做配对 `--qualify` 测量。补回后的内核**既可复现又明显快于原先不可复现的版本**（端到端 6.45–10.24× 对 2.13–2.96×），CSV 中 kex-06 的 35 行已相应替换，警示撤销。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。

逐参数端到端均值收益（相对同平台参考基线；KEX 端到端按仓库口径取各协议操作逐样本之和，即 `complete_protocol`+`init_a`+`init_b`+`pass_1`+`derive_a`+`derive_b`；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| MAMBA-NIKE-128 | 8.73× | 15 |
| MAMBA-NIKE-192 | 10.24× | 15 |
| MAMBA-NIKE-256 | 8.44× | 15 |
| MAMBA-NIKE-384 | 6.45× | 15 |
| MAMBA-NIKE-512 | 6.79× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。