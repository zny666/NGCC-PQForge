# Tins（sign-29）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-29/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Tins 签名 perf 剖面（Tins128 参考）：**sm3_bit_compress 占 ~77%**（DRNG 随机数生成 + 哈希），ff12b_cond_add 8.68%。
- **SM3 硬件化**（`asm/sm3.S` 共享 `pqf_sm3_hw_compress`，zvksh 草稿编码）：把 sm3_bit_compress 桥接硬件 SM3（blocks≥1 守卫）。
- **关键纠正（perf 复查优化版）**：首版仅替换 `auxfunc.c` 的 sm3_bit_compress，实测仅 1.20×；perf 优化版发现 **sm3_bit_compress 仍占 71%（标量）**——热点 SM3 在 **`drng.c`**（DRNG）而非 auxfunc.c（auxfunc 仅 3%）。补替换 `drng.c` 后 **1.20× → 2.79×**。教训：同名 sm3_bit_compress 可能在 auxfunc.c 与 drng.c 各有一份，须 perf 优化版确认实际热点所在文件，不能只替换一处。
- 完整 KAT 通过（Tins128/256/512）。**Tins512 已补齐（+1 模块）**：历轮以「单样本耗时过长」延后（参考流程 27.38 s，30×3 双侧约 62 min），本轮用 `--qualify --samples 3 --batches 1 --workers 1 --cpu 2` 测得 **2.94×（pass）**，KAT 通过。源码与 128/256 共用同一份 auxfunc/drng 替换，未新增代码；**不是基线 sha 不匹配**。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-29/asm/sm3.S)。配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| Tins128<br>Tins256<br>Tins512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-29/auxfunc_rvv.c) · [drng_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-29/drng_rvv.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。

逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Tins256 | 2.92× | 15 |
| Tins128 | 2.79× | 15 |
| Tins512 | 2.94× | 3 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
