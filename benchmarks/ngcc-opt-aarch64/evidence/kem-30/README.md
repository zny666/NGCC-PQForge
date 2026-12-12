# PolarLAC（kem-30）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| POLARLAC-128 | 1.83x | 90 |
| POLARLAC-256 | 1.99x | 90 |
| POLARLAC-512 | 2.82x | 90 |
| POLARLAC-512-Star | 2.55x | 90 |
| POLARLAC-Light | 1.72x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-30/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

按参数接入 NEON 正逆 NTT 和二次、四次或八系数基乘；256 使用四系数乘法，512/512-Star 使用向量点乘及 Polar min-sum 计算，辅助 SM3 的输入输出进行四路转置。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/whole.S](../../../../vendor/ngcc-opt-aarch64/kem-30/asm/whole.S)、[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-30/asm/sm3.S)。

配置声明的 ISA 要求：`AdvSIMD`、`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| POLARLAC-Light | [glue/auxfunc_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/auxfunc_neon.c)<br>[glue/drng_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/drng_neon.c)<br>[glue/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/ntt.c) |
| POLARLAC-128 | [glue/POLARLAC-128/auxfunc_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-128/auxfunc_neon.c)<br>[glue/POLARLAC-128/drng_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-128/drng_neon.c)<br>[glue/POLARLAC-128/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-128/ntt.c) |
| POLARLAC-256 | [asm/polarlac-256-whole.S](../../../../vendor/ngcc-opt-aarch64/kem-30/asm/polarlac-256-whole.S)<br>[glue/POLARLAC-256/auxfunc_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-256/auxfunc_neon.c)<br>[glue/POLARLAC-256/drng_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-256/drng_neon.c)<br>[glue/POLARLAC-256/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-256/ntt.c) |
| POLARLAC-512 | [asm/polarlac_ternary.S](../../../../vendor/ngcc-opt-aarch64/kem-30/asm/polarlac_ternary.S)<br>[glue/POLARLAC-512/auxfunc_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512/auxfunc_neon.c)<br>[glue/POLARLAC-512/drng_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512/drng_neon.c)<br>[glue/POLARLAC-512/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512/ntt.c)<br>[glue/POLARLAC-512/polar.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512/polar.c)<br>[glue/POLARLAC-512/poly_blocks.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512/poly_blocks.c)<br>[glue/POLARLAC-512/sample.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512/sample.c) |
| POLARLAC-512-Star | [asm/polarlac_star_ternary.S](../../../../vendor/ngcc-opt-aarch64/kem-30/asm/polarlac_star_ternary.S)<br>[glue/POLARLAC-512-Star/auxfunc_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512-Star/auxfunc_neon.c)<br>[glue/POLARLAC-512-Star/drng_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512-Star/drng_neon.c)<br>[glue/POLARLAC-512-Star/ntt.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512-Star/ntt.c)<br>[glue/POLARLAC-512-Star/polar.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512-Star/polar.c)<br>[glue/POLARLAC-512-Star/poly_crt_blocks.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512-Star/poly_crt_blocks.c)<br>[glue/POLARLAC-512-Star/sample.c](../../../../vendor/ngcc-opt-aarch64/kem-30/glue/POLARLAC-512-Star/sample.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

## 采用结果与验证范围

下表为采用评估时的同参数配对变化；正值表示耗时降低，负值表示回退。当前采用实现的绝对耗时以最终 CSV 为准，组件收益与完整流程变化分别记录。

| 参数 | 每侧样本数 | 完整流程均值降低 | 完整流程中位数降低 | 采用依据 |
| --- | ---: | ---: | ---: | --- |
| POLARLAC-128 | 90 | -2.248% | 0.465% | 组件收益 |
| POLARLAC-256 | 90 | 0.117% | 0.674% | 组件收益 |
| POLARLAC-512 | 90 | 1.858% | 1.908% | 配对测量 |
| POLARLAC-512-Star | 90 | -1.256% | -2.717% | 组件收益 |
| POLARLAC-Light | 90 | 0.975% | 1.469% | 组件收益 |

| 参数 | 组件 | 组件均值耗时降低 |
| --- | --- | ---: |
| POLARLAC-128 | `con_poly_mul_ntt` | 21.727% |
| POLARLAC-128 | `mq_poly_pointwise_mul` | 14.040% |
| POLARLAC-256 | `pseudoXOF` | 3.160% |
| POLARLAC-512 | `decode_polar` | 14.707% |
| POLARLAC-512-Star | `poly_compress` | 42.570% |
| POLARLAC-512-Star | `poly_decompress` | 33.425% |
| POLARLAC-Light | `pseudoXOF` | 4.074% |

当前参考与采用实现的生成结果、API/RNG、组件模型、页边界、ABI、独立构建与主树依赖验证通过；参考实现原有作者 KAT 不匹配仍存在，作者 KAT 命令返回 2。每侧 90 次，30 组种子各重复三轮，每侧预热 64 次。

完整样本、源码摘要、模块摘要与验证材料保存在工作区外：

- `<cache>/pqforge-arm-optimization/round2-resume/polarlac-deep-quadratic-r266`

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
