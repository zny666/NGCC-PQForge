# NEV-AKE（kex-07）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| NEV_AKE_1024_1409 | 1.21x | 90 |
| NEV_AKE_1024_769 | 1.20x | 90 |
| NEV_AKE_1024_769_C | 1.36x | 90 |
| NEV_AKE_2048_1409 | 1.67x | 90 |
| NEV_AKE_2048_769 | 1.74x | 90 |
| NEV_AKE_2048_769_C | 1.83x | 90 |
| NEV_AKE_512_1409 | 1.30x | 90 |
| NEV_AKE_512_769 | 1.17x | 90 |
| NEV_AKE_512_769_C | 1.27x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/kex-07/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

九组参数的正逆 NTT 使用八路 NEON；从 NEV-AKE 自身源码接入四路精确 Karatsuba，保持 int32 回绕、int16 截断及协议消息和内部状态布局。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kex-07/asm/sm3.S)。

配置声明的 ISA 要求：`AdvSIMD`、`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| NEV_AKE_512_769_C | [NEV-AKE-C1-c_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-C1-c_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |
| NEV_AKE_1024_769_C | [NEV-AKE-C2-c_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-C2-c_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |
| NEV_AKE_2048_769_C | [NEV-AKE-C3-c_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-C3-c_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |
| NEV_AKE_512_1409 | [NEV-AKE-R1_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-R1_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |
| NEV_AKE_1024_1409 | [NEV-AKE-R2_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-R2_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |
| NEV_AKE_2048_1409 | [NEV-AKE-R3_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-R3_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |
| NEV_AKE_512_769 | [NEV-AKE-C1_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-C1_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |
| NEV_AKE_1024_769 | [NEV-AKE-C2_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-C2_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |
| NEV_AKE_2048_769 | [NEV-AKE-C3_poly.c](../../../../vendor/ngcc-opt-aarch64/kex-07/NEV-AKE-C3_poly.c)<br>[glue/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/auxfunc.c)<br>[glue/drng.c](../../../../vendor/ngcc-opt-aarch64/kex-07/glue/drng.c)<br>[ntt_neon.c](../../../../vendor/ngcc-opt-aarch64/kex-07/ntt_neon.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

## 采用结果与验证范围

下表为采用评估时的同参数配对变化；正值表示耗时降低，负值表示回退。当前采用实现的绝对耗时以最终 CSV 为准，组件收益与完整流程变化分别记录。

| 参数 | 每侧样本数 | 完整流程均值降低 | 完整流程中位数降低 | 采用依据 |
| --- | ---: | ---: | ---: | --- |
| NEV_AKE_1024_1409 | 90 | 1.921% | -0.214% | 组件收益 |
| NEV_AKE_1024_769 | 90 | 2.753% | 2.524% | 配对测量 |
| NEV_AKE_1024_769_C | 90 | 0.826% | 0.287% | 组件收益 |
| NEV_AKE_2048_1409 | 90 | 8.223% | 7.505% | 配对测量 |
| NEV_AKE_2048_769 | 90 | 8.383% | 8.680% | 配对测量 |
| NEV_AKE_2048_769_C | 90 | 5.944% | 6.121% | 配对测量 |
| NEV_AKE_512_1409 | 90 | 8.919% | 11.926% | 配对测量 |
| NEV_AKE_512_769 | 90 | 2.376% | -0.644% | 组件收益 |
| NEV_AKE_512_769_C | 90 | 8.583% | 10.524% | 配对测量 |

| 参数 | 组件 | 组件均值耗时降低 |
| --- | --- | ---: |
| NEV_AKE_1024_1409 | `poly_mont2_inverse` | 21.032% |
| NEV_AKE_1024_1409 | `poly_mont_mul` | 36.805% |
| NEV_AKE_1024_769 | `poly_mont2_inverse` | 14.689% |
| NEV_AKE_1024_769 | `poly_mont_mul` | 34.084% |
| NEV_AKE_1024_769_C | `poly_mont2_inverse` | 14.596% |
| NEV_AKE_1024_769_C | `poly_mont_mul` | 34.155% |
| NEV_AKE_2048_1409 | `poly_mont2_inverse` | 27.431% |
| NEV_AKE_2048_1409 | `poly_mont_mul` | 39.007% |
| NEV_AKE_2048_769 | `poly_mont2_inverse` | 22.237% |
| NEV_AKE_2048_769 | `poly_mont_mul` | 39.180% |
| NEV_AKE_2048_769_C | `poly_mont2_inverse` | 22.184% |
| NEV_AKE_2048_769_C | `poly_mont_mul` | 38.950% |
| NEV_AKE_512_1409 | `poly_mont2_inverse` | 12.558% |
| NEV_AKE_512_1409 | `poly_mont_mul` | 32.763% |
| NEV_AKE_512_769 | `poly_mont2_inverse` | 0.487% |
| NEV_AKE_512_769 | `poly_mont_mul` | 2.378% |
| NEV_AKE_512_769_C | `poly_mont2_inverse` | 1.186% |
| NEV_AKE_512_769_C | `poly_mont_mul` | 0.907% |

完整作者 KAT、API/RNG、整数或组件模型、页边界、ABI、独立构建与实际主树编译依赖验证通过。采用评估按同进程、同种子交替测量，每侧 90 次（30 组种子各重复三轮）；预热数量保留在完整缓存记录中。

完整样本、源码摘要、模块摘要与验证材料保存在工作区外：

- `<cache>/pqforge-arm-optimization/round2-resume/nev-ake-deep-poly-r259`

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
