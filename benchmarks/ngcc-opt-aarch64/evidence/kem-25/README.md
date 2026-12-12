# NEV（kem-25）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| NEV_1024_1409_ICCS | 1.57x | 90 |
| NEV_1024_3329_ICCS | 1.61x | 90 |
| NEV_1024_769_C_ICCS | 1.46x | 90 |
| NEV_1024_769_ICCS | 1.32x | 90 |
| NEV_2048_1409_ICCS | 1.33x | 90 |
| NEV_2048_3329_ICCS | 1.69x | 90 |
| NEV_2048_769_C_ICCS | 1.49x | 90 |
| NEV_2048_769_ICCS | 1.35x | 90 |
| NEV_512_1409_ICCS | 1.63x | 90 |
| NEV_512_3329_ICCS | 1.60x | 90 |
| NEV_512_769_C_ICCS | 0.91x | 90 |
| NEV_512_769_ICCS | 1.38x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-25/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

正逆 NTT 使用八路 NEON；按参数选择四路精确 Karatsuba，向量化三次多项式乘法及双倍乘法，保留 int32 回绕、Montgomery 返回 int16 和度三 Barrett 截断。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-25/asm/sm3.S)。

配置声明的 ISA 要求：`AdvSIMD`、`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| NEV_512_769_C_ICCS<br>NEV_1024_769_C_ICCS<br>NEV_512_3329_ICCS<br>NEV_2048_3329_ICCS<br>NEV_1024_769_ICCS | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-25/ntt_neon.c) |
| NEV_2048_769_C_ICCS | [NEV-C3-c_poly.c](../../../../vendor/ngcc-opt-aarch64/kem-25/NEV-C3-c_poly.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-25/ntt_neon.c) |
| NEV_512_1409_ICCS | [NEV-R1_poly.c](../../../../vendor/ngcc-opt-aarch64/kem-25/NEV-R1_poly.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-25/ntt_neon.c) |
| NEV_1024_1409_ICCS | [NEV-R2_poly.c](../../../../vendor/ngcc-opt-aarch64/kem-25/NEV-R2_poly.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-25/ntt_neon.c) |
| NEV_2048_1409_ICCS | [NEV-R3_poly.c](../../../../vendor/ngcc-opt-aarch64/kem-25/NEV-R3_poly.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-25/ntt_neon.c) |
| NEV_1024_3329_ICCS | [NEV-D2_poly.c](../../../../vendor/ngcc-opt-aarch64/kem-25/NEV-D2_poly.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-25/ntt_neon.c) |
| NEV_512_769_ICCS | [NEV-C1_poly.c](../../../../vendor/ngcc-opt-aarch64/kem-25/NEV-C1_poly.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-25/ntt_neon.c) |
| NEV_2048_769_ICCS | [NEV-C3_poly.c](../../../../vendor/ngcc-opt-aarch64/kem-25/NEV-C3_poly.c)<br>[auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-25/drng_asm.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-25/ntt_neon.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

## 采用结果与验证范围

下表为采用评估时的同参数配对变化；正值表示耗时降低，负值表示回退。当前采用实现的绝对耗时以最终 CSV 为准，组件收益与完整流程变化分别记录。

| 参数 | 每侧样本数 | 完整流程均值降低 | 完整流程中位数降低 | 采用依据 |
| --- | ---: | ---: | ---: | --- |
| NEV_1024_1409_ICCS | 90 | 4.287% | 5.425% | 配对测量 |
| NEV_1024_3329_ICCS | 90 | 6.627% | 8.539% | 配对测量 |
| NEV_2048_1409_ICCS | 90 | 7.835% | 9.064% | 配对测量 |
| NEV_2048_769_C_ICCS | 90 | 2.918% | 5.276% | 配对测量 |
| NEV_2048_769_ICCS | 90 | 4.843% | 5.196% | 配对测量 |
| NEV_512_1409_ICCS | 90 | 3.730% | 3.456% | 配对测量 |
| NEV_512_769_ICCS | 90 | 3.708% | 7.308% | 配对测量 |

完整作者 KAT、API/RNG、整数或组件模型、页边界、ABI、独立构建与实际主树编译依赖验证通过。采用评估按同进程、同种子交替测量，每侧 90 次（30 组种子各重复三轮）；预热数量保留在完整缓存记录中。

完整样本、源码摘要、模块摘要与验证材料保存在工作区外：

- `<cache>/pqforge-arm-optimization/round2-resume/nev-deep-karatsuba-r257`

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
