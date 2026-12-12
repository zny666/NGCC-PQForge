# CreTAKE（kex-03）RVA23 优化说明

[English](README-en.md)

## 端到端结果

该候选有 25 个参数集，超过 Markdown 大表限制，逐参数数值见[最终 CSV](../../comparison.csv)。口径：相对同平台无优化参考基线，分量均值之和的精确比值。

均值提升中位数 2.04x，范围 1.67x--2.61x。

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-03/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- CreTAKE 是 KEM/签名组合协议壳，**25 个实例全部纳入**：K2K（KEM+KEM）、K2S（KEM+签名）、S2K、S2S，KEM 后端为 POLARLAC 或 ZEN，签名侧为 BiT。
- **硬件 SM3**（[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kex-03/asm/sm3.S)，zvksh 草案编码）：替换协议层 `auxfunc.c` 与 `drng.c` 的 `sm3_bit_compress`，只换函数体，其余逐字保留。
- perf 画像：`sm3_bit_compress` 占 38%，`mq_poly_ntt` 7.65%，SM3 硬件化是主要收益来源。

**一对胶水覆盖全部 25 个实例**：25 个实例目录下的 `auxfunc.c` 与 `drng.c` 在 CRLF 规范化后**逐字节相同**（各自 md5 只有一个值），且都满足共享内核契约（同 IV `0x7380166F`、同变体常量 `0x79cc4519`/`0x7a879d8a`、同大端装载、同 `dgst[i] ^= A..H` 链式、同签名）。因此用 [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/auxfunc_protocol_rvv.c) + [drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/drng_protocol_rvv.c) 经 `default.replace` 覆盖全部参数，取代此前 6 对彼此相同的逐实例副本。

Makefile 只编译协议目录的 `auxfunc.c`/`drng.c`（各 primitive 自带的同名副本不编译），故 `/auxfunc.c`、`/drng.c` 后缀在每个实例的源码清单中唯一匹配。含 BiT 的实例另有两份 `fips202.c`（PLAC 与 BiT 各一），本轮不动它们。

配置声明的 ISA 要求：`v`、`zvksh`。

## 覆盖范围更正

此前本目录写的是"采用 6 个 K2K 参数，其余 K2S/S2K/S2S 含 BiT 子协议 libc-bound 不纳入"。**实测推翻了这个判断**：19 个组合实例全部可测、KAT 全过，其中 `CreTAKE-K2S-PLAC512-BiT512` 与 `CreTAKE-S2K-BiT512-PLAC512` 达 `pass`。它们并非 libc-bound，SM3 同样占可观份额。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| 全部 25 个实例 | [auxfunc_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/auxfunc_protocol_rvv.c)<br>[drng_protocol_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-03/drng_protocol_rvv.c) |

## 验证

- 完整作者 KAT：**25/25 通过**。
- 配对 `--qualify --samples 5 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，每侧 15 个样本。
- 结果：2 个 `pass`、23 个 `below_target`。

## 性能数据

[最终 CSV](../../comparison.csv) 保存逐操作耗时与样本数（µs）。逐参数结果共 25 行，超过 Markdown 大表上限，已迁至 [details/kex-03-per-parameter.csv](../../details/kex-03-per-parameter.csv)。

**两个口径并列，不可混用**：

- `e2e_mean_speedup_sum_of_ops`：仓库 CSV 口径——逐样本把全部协议操作求和，再取两侧均值之比，与 `comparison.csv` 的 `end_to_end` 行一致。范围 1.672–2.465×。
- `complete_protocol_median_speedup`：测量工具口径——只取 `complete_protocol`，两侧**中位数**之比。**`status` 列由这个值判定**（≥2.5 `pass`、≥3.5 `target`）。范围 1.671–2.527×。

两者可以不同：例如 `CreTAKE-S2K-BiT512-PLAC512` 前者 2.465、后者 2.527，故判为 `pass`。

验证口径与测量条件见[性能入口说明](../../README.md)。本目录仅发布 README 与明细 CSV；原始样本与机器可读运行记录保存在工作区外缓存。
