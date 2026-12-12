# Aigis-Sig+（sign-01）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Aigis-sig1 | 1.72x | 90 |
| Aigis-sig2 | 1.48x | 90 |
| Aigis-sig3 | 2.06x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-01/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

NTT 与点乘使用精确有符号 2^32 Montgomery 向量运算；Sig2/Sig3 接入四路 SM3 数据转置，Sig3 稀疏累加按四个向量一组展开，并保留跨槽进位和重叠输入顺序；SHAKE 使用寄存器驻留 Keccak。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/arithmetic.S](../../../../vendor/ngcc-opt-aarch64/sign-01/asm/arithmetic.S)、[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-01/asm/sm3.S)、[asm/keccak.S](../../../../vendor/ngcc-opt-aarch64/sign-01/asm/keccak.S)、[asm/sparse.S](../../../../vendor/ngcc-opt-aarch64/sign-01/asm/sparse.S)、[asm/sampler.S](../../../../vendor/ngcc-opt-aarch64/sign-01/asm/sampler.S)。

配置声明的 ISA 要求：`AdvSIMD`、`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Aigis-sig1 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/drng_asm.c)<br>[fips202_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/fips202_asm.c)<br>[ntt_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/ntt_asm.c)<br>[poly_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/poly_asm.c)<br>[pspm_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/pspm_asm.c) |
| Aigis-sig2<br>Aigis-sig3 | [auxfunc_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-01/auxfunc_neon.c)<br>[drng_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-01/drng_neon.c)<br>[fips202_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/fips202_asm.c)<br>[ntt_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/ntt_asm.c)<br>[poly_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/poly_asm.c)<br>[pspm_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-01/pspm_asm.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

## 采用结果与验证范围

下表为采用评估时的同参数配对变化；正值表示耗时降低，负值表示回退。当前采用实现的绝对耗时以最终 CSV 为准，组件收益与完整流程变化分别记录。

| 参数 | 每侧样本数 | 完整流程均值降低 | 完整流程中位数降低 | 采用依据 |
| --- | ---: | ---: | ---: | --- |
| Aigis-sig3 | 90 | 4.209% | 3.606% | 配对测量 |

| 参数 | 组件 | 组件均值耗时降低 |
| --- | --- | ---: |
| Aigis-sig3 | `pqf_aigis_add32-512` | 35.398% |
| Aigis-sig3 | `pqf_aigis_add64-128` | 32.994% |
| Aigis-sig3 | `pqf_aigis_add64-64` | 28.559% |

完整作者 KAT、API/RNG、整数或组件模型、页边界、ABI、独立构建与实际主树编译依赖验证通过。采用评估按同进程、同种子交替测量，每侧 90 次（30 组种子各重复三轮）；预热数量保留在完整缓存记录中。

完整样本、源码摘要、模块摘要与验证材料保存在工作区外：

- `<cache>/pqforge-arm-optimization/round2-resume/aigis-deep-sparse-final-r250`

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
