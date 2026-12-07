# Chinith（sign-05）优化说明

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-05/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

二元域乘法通过 PMULL 计算无进位 limb 乘积并按原域多项式约减；ublockith/vistrutith 的宽域采用 Karatsuba，短乘数保留专用路径；SM4 家族另有 GF(2^8) 求逆汇编。

汇编入口：[asm/inverse_sm4.S](../../../../vendor/ngcc-opt-aarch64/sign-05/asm/inverse_sm4.S)。

配置声明的 ISA 要求：`FEAT_PMULL`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| sm4th_em_d2_128f_loose | [glue/sm4th_em_d2_128f_loose/fields_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-05/glue/sm4th_em_d2_128f_loose/fields_pmull.c) |
| sm4th_d3_128f_loose | [glue/sm4th_d3_128f_loose/fields_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-05/glue/sm4th_d3_128f_loose/fields_pmull.c) |
| sm4th_d3_128f_tight | [glue/sm4th_d3_128f_tight/fields_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-05/glue/sm4th_d3_128f_tight/fields_pmull.c) |
| sm4th_d3_128s_loose | [glue/sm4th_d3_128s_loose/fields_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-05/glue/sm4th_d3_128s_loose/fields_pmull.c) |
| sm4th_d3_128s_tight | [glue/sm4th_d3_128s_tight/fields_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-05/glue/sm4th_d3_128s_tight/fields_pmull.c) |
| sm4th_em_d2_128f_tight | [glue/sm4th_em_d2_128f_tight/fields_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-05/glue/sm4th_em_d2_128f_tight/fields_pmull.c) |
| sm4th_em_d2_128s_loose | [glue/sm4th_em_d2_128s_loose/fields_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-05/glue/sm4th_em_d2_128s_loose/fields_pmull.c) |
| sm4th_em_d2_128s_tight | [glue/sm4th_em_d2_128s_tight/fields_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-05/glue/sm4th_em_d2_128s_tight/fields_pmull.c) |
| ublockith_d3_256f | [glue/ublockith_d3_256f/fields_karatsuba.c](../../../../vendor/ngcc-opt-aarch64/sign-05/glue/ublockith_d3_256f/fields_karatsuba.c) |
| ublockith_d3_256s | [glue/ublockith_d3_256s/fields_karatsuba.c](../../../../vendor/ngcc-opt-aarch64/sign-05/glue/ublockith_d3_256s/fields_karatsuba.c) |
| ublockith_em_d3_256f | [glue/ublockith_em_d3_256f/fields_karatsuba.c](../../../../vendor/ngcc-opt-aarch64/sign-05/glue/ublockith_em_d3_256f/fields_karatsuba.c) |
| ublockith_em_d3_256s | [glue/ublockith_em_d3_256s/fields_karatsuba.c](../../../../vendor/ngcc-opt-aarch64/sign-05/glue/ublockith_em_d3_256s/fields_karatsuba.c) |
| vistrutith_d3_512f | [glue/vistrutith_d3_512f/fields_karatsuba.c](../../../../vendor/ngcc-opt-aarch64/sign-05/glue/vistrutith_d3_512f/fields_karatsuba.c) |
| vistrutith_d3_512s | [glue/vistrutith_d3_512s/fields_karatsuba.c](../../../../vendor/ngcc-opt-aarch64/sign-05/glue/vistrutith_d3_512s/fields_karatsuba.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

## 采用结果与验证范围

下表为采用评估时的同参数配对变化；正值表示耗时降低，负值表示回退。当前采用实现的绝对耗时以最终 CSV 为准，组件收益与完整流程变化分别记录。

| 参数 | 每侧样本数 | 完整流程均值降低 | 完整流程中位数降低 | 采用依据 |
| --- | ---: | ---: | ---: | --- |
| sm4th_d3_128f_loose | 9 | 2.308% | 2.286% | 配对测量 |
| sm4th_d3_128f_tight | 9 | 75.090% | 75.030% | 配对测量 |
| sm4th_d3_128s_loose | 90 | 0.408% | 0.338% | 组件收益 |
| sm4th_d3_128s_tight | 9 | 34.355% | 34.901% | 配对测量 |
| sm4th_em_d2_128f_loose | 90 | 0.333% | 0.032% | 组件收益 |
| sm4th_em_d2_128f_tight | 9 | 18.123% | 18.198% | 配对测量 |
| sm4th_em_d2_128s_loose | 9 | -0.275% | -0.283% | 组件收益 |
| sm4th_em_d2_128s_tight | 9 | 2.416% | 3.145% | 配对测量 |
| ublockith_d3_256f | 9 | 7.715% | 8.063% | 配对测量 |
| ublockith_d3_256s | 9 | 1.388% | 1.086% | 配对测量 |
| ublockith_em_d3_256f | 9 | 6.628% | 6.695% | 配对测量 |
| ublockith_em_d3_256s | 9 | 1.172% | 1.168% | 配对测量 |
| vistrutith_d3_512f | 9 | 0.227% | 0.115% | 组件收益 |
| vistrutith_d3_512s | 9 | -0.035% | -0.029% | 组件收益 |

| 参数 | 组件 | 组件均值耗时降低 |
| --- | --- | ---: |
| sm4th_d3_128f_loose | `bf128_mul` | 88.345% |
| sm4th_d3_128f_loose | `bf128_mul_64` | 76.625% |
| sm4th_d3_128f_loose | `bf64_mul` | 89.820% |
| sm4th_d3_128f_tight | `bf160_mul` | 85.154% |
| sm4th_d3_128f_tight | `bf160_mul_64` | 64.810% |
| sm4th_d3_128f_tight | `bf64_mul` | 89.904% |
| sm4th_d3_128s_loose | `bf128_mul` | 88.426% |
| sm4th_d3_128s_loose | `bf128_mul_64` | 76.648% |
| sm4th_d3_128s_loose | `bf64_mul` | 90.045% |
| sm4th_d3_128s_tight | `bf160_mul` | 84.767% |
| sm4th_d3_128s_tight | `bf160_mul_64` | 64.760% |
| sm4th_d3_128s_tight | `bf64_mul` | 89.946% |
| sm4th_em_d2_128f_loose | `bf128_mul` | 88.352% |
| sm4th_em_d2_128f_loose | `bf128_mul_64` | 76.752% |
| sm4th_em_d2_128f_loose | `bf64_mul` | 90.059% |
| sm4th_em_d2_128f_tight | `bf160_mul` | 85.096% |
| sm4th_em_d2_128f_tight | `bf160_mul_64` | 64.799% |
| sm4th_em_d2_128f_tight | `bf64_mul` | 89.742% |
| sm4th_em_d2_128s_loose | `bf128_mul` | 88.213% |
| sm4th_em_d2_128s_loose | `bf128_mul_64` | 76.615% |
| sm4th_em_d2_128s_loose | `bf64_mul` | 89.868% |
| sm4th_em_d2_128s_tight | `bf160_mul` | 85.163% |
| sm4th_em_d2_128s_tight | `bf160_mul_64` | 65.064% |
| sm4th_em_d2_128s_tight | `bf64_mul` | 89.879% |
| ublockith_d3_256f | `bf256_mul` | 60.610% |
| ublockith_d3_256s | `bf256_mul` | 60.449% |
| ublockith_em_d3_256f | `bf256_mul` | 60.700% |
| ublockith_em_d3_256s | `bf256_mul` | 60.765% |
| vistrutith_d3_512f | `bf512_mul` | 53.620% |
| vistrutith_d3_512s | `bf512_mul` | 54.011% |

最终源码已完成构建与模块加载检查，候选完整流程性能采集已完成。按用户要求停止额外 API、ABI、KAT 与模型验证；既有记录按实际范围保留，本次采用不声明完整功能验证通过。 各参数每侧 9 或 90 次，具体数量见表；宽域 Karatsuba 的最终检查限于构建与加载。

完整样本、源码摘要、模块摘要与验证材料保存在工作区外：

- `/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/chinith-deep-karatsuba-r267`
- `/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/chinith-deep-karatsuba-r267/full-publication-evidence-c8ba8196355cb64f4f5861c4942ae85d10ddbbcc2e197769b70e02db86331272.json`

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
