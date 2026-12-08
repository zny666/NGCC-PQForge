# Origami（sign-18）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-18/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Origami 为基于 GF(16) 的 MPC 签名（4 参数）。perf 纠正：sm3_bit_compress 占 72.6%（DRNG/XOF/承诺），evaluate_public_map（GF16 公共映射）10.7%；AES-128 CTR/256 ECB 占比小。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 auxfunc/drng 的 sm3_bit_compress 体为 pqf_sm3_hw_compress。
- 完整 KAT 通过（4 参数）。SM3 硬件化主导收益（~3.5× 量级），GF16 公共映射为剩余可优化点。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-18/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Origami-128 | [auxfunc_Origami-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-18/auxfunc_Origami-128_rvv.c)<br>[drng_Origami-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-18/drng_Origami-128_rvv.c) |
| Origami-256 | [auxfunc_Origami-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-18/auxfunc_Origami-256_rvv.c)<br>[drng_Origami-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-18/drng_Origami-256_rvv.c) |
| Origami-384 | [auxfunc_Origami-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-18/auxfunc_Origami-384_rvv.c)<br>[drng_Origami-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-18/drng_Origami-384_rvv.c) |
| Origami-512 | [auxfunc_Origami-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-18/auxfunc_Origami-512_rvv.c)<br>[drng_Origami-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-18/drng_Origami-512_rvv.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Origami-128 | 2.49× | 15 |
| Origami-256 | 3.75× | 15 |
| Origami-384 | 2.54× | 15 |
| Origami-512 | 1.43× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
