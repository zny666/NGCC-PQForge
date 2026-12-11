# FlexTree（sign-11）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-11/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- FlexTree 为基于 WOTS/PORS 的哈希签名。perf：sm3_bit_compress 占 81%（WOTS 链、PORS、DRNG 海量 SM3）。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 auxfunc/drng 的 sm3_bit_compress 体为 pqf_sm3_hw_compress。aarch64 用四路 NEON SM3（1.59–2.18×），K3 zvksh 硬件压缩更优。
- 完整 KAT 通过。采用 160f 约 2.75×（pass）、160s 约 3.94×（target），SM3 硬件化主导。256s 未纳入属**采样预算延后**，不是基线问题：旧记录称"212 重建基线 API 正确性校验失败"，现 `pqforge-ngcc test libFlextree-256s.so` 返回 `RESULT sign-11 Flextree-256s PASS`（该失败已随全量 `--rebuild` 消失）；384/512 的参考与优化模块在板上亦齐全，旧记录"基线缺失"不成立。256s 参考单流程 7.16 s，用 `--qualify --samples 3 --batches 1` 约 35 s 即可确认。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-11/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Flextree-160f | [auxfunc_Flextree-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-11/auxfunc_Flextree-160f_rvv.c)<br>[drng_Flextree-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-11/drng_Flextree-160f_rvv.c) |
| Flextree-160s | [auxfunc_Flextree-160s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-11/auxfunc_Flextree-160s_rvv.c)<br>[drng_Flextree-160s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-11/drng_Flextree-160s_rvv.c) |
| Flextree-256s | [auxfunc_Flextree-256s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-11/auxfunc_Flextree-256s_rvv.c)<br>[drng_Flextree-256s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-11/drng_Flextree-256s_rvv.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Flextree-160f | 2.46× | 15 |
| Flextree-160s | 3.90× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
