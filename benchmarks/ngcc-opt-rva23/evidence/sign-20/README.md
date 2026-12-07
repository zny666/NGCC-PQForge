# QingLuan（sign-20）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-20/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- QingLuan 为基于受限综合征解码（RSDP）的 MPC-in-the-head 签名。剖面（perf）显示 SM3 相关耗时约 56%：XOF squeeze、DRNG 与承诺/展开均反复调用 SM3 压缩。
- **硬件 SM3 落地**（`asm/sm3.S` → `_shared/sm3/hw_compress.S`，zvksh `vsm3me`/`vsm3c`）：将 `auxfunc.c`/`drng.c` 中的软件 `sm3_bit_compress` 体替换为 `pqf_sm3_hw_compress`，逐参数覆盖 4 个安全级别。域算术 `fq_mul` 参考已用常数 Barrett，无额外除法收益。
- 完整 KAT 通过（4 参数）。端到端实测 QingLuan-128/256/384/512 约 1.58/2.13/2.36/2.24×，均 below_target（及格 2.5×）：SM3 已硬件化后剩余为 MPC 限制校验与域矩阵乘，K3 向量宽度收益有限，如实记录。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-20/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| QingLuan-128 | [auxfunc_QingLuan-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-20/auxfunc_QingLuan-128_rvv.c)<br>[drng_QingLuan-128_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-20/drng_QingLuan-128_rvv.c) |
| QingLuan-256 | [auxfunc_QingLuan-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-20/auxfunc_QingLuan-256_rvv.c)<br>[drng_QingLuan-256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-20/drng_QingLuan-256_rvv.c) |
| QingLuan-384 | [auxfunc_QingLuan-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-20/auxfunc_QingLuan-384_rvv.c)<br>[drng_QingLuan-384_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-20/drng_QingLuan-384_rvv.c) |
| QingLuan-512 | [auxfunc_QingLuan-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-20/auxfunc_QingLuan-512_rvv.c)<br>[drng_QingLuan-512_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-20/drng_QingLuan-512_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| QingLuan-128 | 1.65× | 15 |
| QingLuan-256 | 2.16× | 15 |
| QingLuan-384 | 2.26× | 15 |
| QingLuan-512 | 2.33× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
