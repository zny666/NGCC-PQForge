# CreTAKE（kex-03）优化说明

[English](README-en.md)

## 端到端结果

该候选有 25 个参数集，超过 Markdown 大表限制，逐参数数值见[最终 CSV](../../comparison.csv)。口径：相对同平台无优化参考基线，分量均值之和的精确比值。

均值提升中位数 1.47x，范围 1.24x--2.32x。

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/kex-03/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

协议内嵌 ZEN、PolarLAC 和 BiT 的正逆变换按各参数接入 NEON；保持各自模数、变换深度与整数代表元，32 位 BiT 的非规范输入沿用标量路径。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kex-03/asm/sm3.S)。

配置声明的 ISA 要求：`AdvSIMD`、`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；CSV 明细列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| CreTAKE-K2K-PLAC128 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/POLARLAC-128/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/POLARLAC-128/ntt_neon.c) |
| CreTAKE-K2K-ZEN128 | [ZEN_128_ntt.c](../../../../vendor/ngcc-opt-aarch64/kex-03/ZEN_128_ntt.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c) |
| CreTAKE-K2S-PLAC128-BiT128<br>CreTAKE-S2K-BiT128-PLAC128<br>CreTAKE-S2S-BiT128-ePLAC128 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/BiT-128/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/BiT-128/ntt_neon.c)<br>[retained/POLARLAC-128/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/POLARLAC-128/ntt_neon.c) |
| CreTAKE-K2S-ZEN128-BiT128<br>CreTAKE-S2K-BiT128-ZEN128<br>CreTAKE-S2S-BiT128-eZEN128 | [ZEN_128_ntt.c](../../../../vendor/ngcc-opt-aarch64/kex-03/ZEN_128_ntt.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/BiT-128/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/BiT-128/ntt_neon.c) |
| CreTAKE-K2K-PLAC256 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/POLARLAC-256/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/POLARLAC-256/ntt_neon.c) |
| CreTAKE-K2K-ZEN256 | [ZEN_256_ntt.c](../../../../vendor/ngcc-opt-aarch64/kex-03/ZEN_256_ntt.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c) |
| CreTAKE-K2S-PLAC256-BiT256<br>CreTAKE-S2K-BiT256-PLAC256<br>CreTAKE-S2S-BiT256-ePLAC256 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/BiT-256/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/BiT-256/ntt_neon.c)<br>[retained/POLARLAC-256/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/POLARLAC-256/ntt_neon.c) |
| CreTAKE-K2S-ZEN256-BiT256<br>CreTAKE-S2K-BiT256-ZEN256<br>CreTAKE-S2S-BiT256-eZEN256 | [ZEN_256_ntt.c](../../../../vendor/ngcc-opt-aarch64/kex-03/ZEN_256_ntt.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/BiT-256/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/BiT-256/ntt_neon.c) |
| CreTAKE-K2K-PLAC512 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/POLARLAC-512/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/POLARLAC-512/ntt_neon.c) |
| CreTAKE-K2K-PLAC512Star | [glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c) |
| CreTAKE-K2K-ZEN512 | [ZEN_512_ntt.c](../../../../vendor/ngcc-opt-aarch64/kex-03/ZEN_512_ntt.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c) |
| CreTAKE-K2S-PLAC512-BiT512<br>CreTAKE-S2K-BiT512-PLAC512<br>CreTAKE-S2S-BiT512-ePLAC512 | [glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/BiT-512/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/BiT-512/ntt_neon.c)<br>[retained/POLARLAC-512/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/POLARLAC-512/ntt_neon.c) |
| CreTAKE-K2S-ZEN512-BiT512<br>CreTAKE-S2K-BiT512-ZEN512<br>CreTAKE-S2S-BiT512-eZEN512 | [ZEN_512_ntt.c](../../../../vendor/ngcc-opt-aarch64/kex-03/ZEN_512_ntt.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-03/glue/drng.c)<br>[retained/BiT-512/ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-03/retained/BiT-512/ntt_neon.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

## 采用结果与验证范围

CSV 明细为采用评估时的同参数配对变化；正值表示耗时降低，负值表示回退。当前采用实现的绝对耗时以最终 CSV 为准，组件收益与完整流程变化分别记录。

[逐参数明细 CSV](../../details/kex-03-end-to-end.csv) — 24 行，保留原表数值与精度。

[逐参数明细 CSV](../../details/kex-03-components.csv) — 111 行，保留原表数值与精度。

完整作者 KAT、API/RNG、整数或组件模型、页边界、ABI、独立构建与实际主树编译依赖验证通过。采用评估按同进程、同种子交替测量，每侧 90 次（30 组种子各重复三轮）；预热数量保留在完整缓存记录中。

完整样本、源码摘要、模块摘要与验证材料保存在工作区外：

- `<external-evidence-cache>/round2-resume/cretake-deep-embedded-r270`
- `<external-evidence-cache>/round2-resume/cretake-deep-embedded-r270/full-publication-evidence-ddec691ad21f60966b2959f6cd3c3b69321bfab3e44476ff8b877b25ae3a5ad3.json`

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
