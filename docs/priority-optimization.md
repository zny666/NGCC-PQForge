# 优化结果与提交范围

本次按用户要求停止额外 API、ABI、KAT 验证；Chinith Karatsuba 与 TRINE 的最终源码确认构建及模块加载成功，候选实现的完整流程性能采集已完成。既有验证记录保留，本次发布不声明完整功能验证通过。慢参数正式统计每侧 9 次；TRINE-512-Balanced 使用前两轮每侧 6 次，第三轮中止记录保留但不纳入统计。逐参数样本数见 CSV。

主表直接覆盖对应参数的最终数据，每参数保留一套结果。局部组件收益与完整流程变化分别记录，各阶段收益不能相加。

| 算法 | 采用参数组数 | 完整流程均值耗时降低范围 |
| --- | ---: | ---: |
| NEV-AKE | 9 | 0.83%–8.92% |
| PolarLAC | 5 | -2.25%–1.86% |
| CreTAKE | 24 | -5.31%–5.28% |
| Chinith | 14 | -0.27%–75.09% |
| GreatWall | 8 | -0.16%–71.44% |
| TRINE | 6 | -0.76%–34.93% |
| QIMEN-PIKE | 2 | -0.003%–0.171% |
| QingLuan | 4 | 0.00%–3.54% |

## NEV-AKE

[优化说明与采用证据](../benchmarks/ngcc-opt-aarch64/evidence/kex-07/README.md)。正值表示耗时降低，负值表示回退。

| 参数 | 每侧正式样本数 | 完整流程均值变化 | 完整流程中位数变化 |
| --- | ---: | ---: | ---: |
| NEV_AKE_1024_1409 | 90 | 1.92% | -0.21% |
| NEV_AKE_1024_769 | 90 | 2.75% | 2.52% |
| NEV_AKE_1024_769_C | 90 | 0.83% | 0.29% |
| NEV_AKE_2048_1409 | 90 | 8.22% | 7.51% |
| NEV_AKE_2048_769 | 90 | 8.38% | 8.68% |
| NEV_AKE_2048_769_C | 90 | 5.94% | 6.12% |
| NEV_AKE_512_1409 | 90 | 8.92% | 11.93% |
| NEV_AKE_512_769 | 90 | 2.38% | -0.64% |
| NEV_AKE_512_769_C | 90 | 8.58% | 10.52% |

## PolarLAC

[优化说明与采用证据](../benchmarks/ngcc-opt-aarch64/evidence/kem-30/README.md)。正值表示耗时降低，负值表示回退。

| 参数 | 每侧正式样本数 | 完整流程均值变化 | 完整流程中位数变化 |
| --- | ---: | ---: | ---: |
| POLARLAC-128 | 90 | -2.25% | 0.47% |
| POLARLAC-256 | 90 | 0.12% | 0.67% |
| POLARLAC-512 | 90 | 1.86% | 1.91% |
| POLARLAC-512-Star | 90 | -1.26% | -2.72% |
| POLARLAC-Light | 90 | 0.98% | 1.47% |

## CreTAKE

[优化说明与采用证据](../benchmarks/ngcc-opt-aarch64/evidence/kex-03/README.md)。正值表示耗时降低，负值表示回退。

| 参数 | 每侧正式样本数 | 完整流程均值变化 | 完整流程中位数变化 |
| --- | ---: | ---: | ---: |
| CreTAKE-K2K-PLAC128 | 90 | 0.81% | -0.54% |
| CreTAKE-K2K-PLAC256 | 90 | -0.37% | 0.67% |
| CreTAKE-K2K-PLAC512 | 90 | 1.49% | 2.23% |
| CreTAKE-K2K-ZEN128 | 90 | 5.28% | 7.52% |
| CreTAKE-K2K-ZEN256 | 90 | 2.94% | 2.75% |
| CreTAKE-K2K-ZEN512 | 90 | 0.85% | 0.96% |
| CreTAKE-K2S-PLAC128-BiT128 | 90 | -0.11% | -0.61% |
| CreTAKE-K2S-PLAC256-BiT256 | 90 | 2.01% | 1.95% |
| CreTAKE-K2S-PLAC512-BiT512 | 90 | 1.73% | 0.59% |
| CreTAKE-K2S-ZEN128-BiT128 | 90 | 0.73% | 3.51% |
| CreTAKE-K2S-ZEN256-BiT256 | 90 | -5.31% | 0.80% |
| CreTAKE-K2S-ZEN512-BiT512 | 90 | 2.90% | 2.25% |
| CreTAKE-S2K-BiT128-PLAC128 | 90 | 0.03% | 3.55% |
| CreTAKE-S2K-BiT128-ZEN128 | 90 | 0.61% | 1.68% |
| CreTAKE-S2K-BiT256-PLAC256 | 90 | 1.79% | 1.36% |
| CreTAKE-S2K-BiT256-ZEN256 | 90 | 2.57% | 3.45% |
| CreTAKE-S2K-BiT512-PLAC512 | 90 | 3.55% | 3.21% |
| CreTAKE-S2K-BiT512-ZEN512 | 90 | 4.61% | 4.67% |
| CreTAKE-S2S-BiT128-ePLAC128 | 90 | 0.43% | 1.27% |
| CreTAKE-S2S-BiT128-eZEN128 | 90 | 1.09% | -0.70% |
| CreTAKE-S2S-BiT256-ePLAC256 | 90 | 3.66% | 3.84% |
| CreTAKE-S2S-BiT256-eZEN256 | 90 | 3.01% | 2.00% |
| CreTAKE-S2S-BiT512-ePLAC512 | 90 | 4.44% | 5.28% |
| CreTAKE-S2S-BiT512-eZEN512 | 90 | 2.96% | 3.32% |

## Chinith

[优化说明与采用证据](../benchmarks/ngcc-opt-aarch64/evidence/sign-05/README.md)。正值表示耗时降低，负值表示回退。

| 参数 | 每侧正式样本数 | 完整流程均值变化 | 完整流程中位数变化 |
| --- | ---: | ---: | ---: |
| sm4th_d3_128f_loose | 9 | 2.31% | 2.29% |
| sm4th_d3_128f_tight | 9 | 75.09% | 75.03% |
| sm4th_d3_128s_loose | 90 | 0.41% | 0.34% |
| sm4th_d3_128s_tight | 9 | 34.36% | 34.90% |
| sm4th_em_d2_128f_loose | 90 | 0.33% | 0.03% |
| sm4th_em_d2_128f_tight | 9 | 18.12% | 18.20% |
| sm4th_em_d2_128s_loose | 9 | -0.27% | -0.28% |
| sm4th_em_d2_128s_tight | 9 | 2.42% | 3.15% |
| ublockith_d3_256f | 9 | 7.71% | 8.06% |
| ublockith_d3_256s | 9 | 1.39% | 1.09% |
| ublockith_em_d3_256f | 9 | 6.63% | 6.69% |
| ublockith_em_d3_256s | 9 | 1.17% | 1.17% |
| vistrutith_d3_512f | 9 | 0.23% | 0.12% |
| vistrutith_d3_512s | 9 | -0.03% | -0.03% |

## GreatWall

[优化说明与采用证据](../benchmarks/ngcc-opt-aarch64/evidence/sign-13/README.md)。正值表示耗时降低，负值表示回退。

| 参数 | 每侧正式样本数 | 完整流程均值变化 | 完整流程中位数变化 |
| --- | ---: | ---: | ---: |
| GreatWall128f | 90 | -0.06% | -0.27% |
| GreatWall128s | 90 | 58.71% | 58.87% |
| GreatWall192f | 90 | 42.09% | 42.84% |
| GreatWall192s | 90 | 69.31% | 69.31% |
| GreatWall256f | 90 | 39.97% | 40.01% |
| GreatWall256s | 90 | 71.44% | 71.51% |
| GreatWall512f | 9 | -0.16% | -0.12% |
| GreatWall512s | 9 | 0.51% | 0.59% |

## TRINE

[优化说明与采用证据](../benchmarks/ngcc-opt-aarch64/evidence/sign-30/README.md)。正值表示耗时降低，负值表示回退。

| 参数 | 每侧正式样本数 | 完整流程均值变化 | 完整流程中位数变化 |
| --- | ---: | ---: | ---: |
| TRINE-128-Balanced | 9 | 19.91% | 20.02% |
| TRINE-128-ShortSig | 9 | 20.07% | 20.09% |
| TRINE-256-Balanced | 9 | -0.33% | -0.60% |
| TRINE-256-ShortSig | 9 | -0.76% | -0.38% |
| TRINE-512-Balanced | 6 | 34.93% | 34.89% |
| TRINE-512-ShortSig | 9 | 34.71% | 34.73% |

QIMEN-PIKE、QingLuan 已完成后续构建、元数据加载及性能采集。此前 RVA23、NEV、Chinith、PolarLAC 成果继续保留。

QIMEN-PIKE 与 QingLuan 本轮各参数每侧采集 90 次，分为 3 批、每批 30 次，每批每侧预热 1 次。构建后仅通过 open/info/close 读取元数据；按用户要求停止额外 API、ABI、KAT 与模型验证。候选完整流程已经完成性能采集，本轮发布不声明完整功能验证通过。

## QIMEN-PIKE

候选与当前实现配对测量；正值表示候选耗时降低，负值表示回退。组件收益与完整流程变化分别记录，采用结果按完整流程或稳定组件收益判断。采用后的最终数据直接覆盖主 CSV，[优化说明与采用证据](../benchmarks/ngcc-opt-aarch64/evidence/kem-31/README.md)。

| 参数 | 结果 | 每侧正式样本数 | 完整流程均值变化 | 完整流程中位数变化 | 采用组件均值降低 |
| --- | --- | ---: | ---: | ---: | --- |
| NGCC-2 | 采用 | 90 | 0.17% | 0.06% | pqf_pike_batch4: 2.31%；pqf_pike_batch16: 5.17%；pqf_pike_batch64: 12.24% |
| NGCC-3 | 采用 | 90 | -0.003% | -0.05% | pqf_pike_batch16: 3.59%；pqf_pike_batch64: 7.00% |

## QingLuan

候选与当前实现配对测量；正值表示候选耗时降低，负值表示回退。组件收益与完整流程变化分别记录，采用结果按完整流程或稳定组件收益判断。采用后的最终数据直接覆盖主 CSV，[优化说明与采用证据](../benchmarks/ngcc-opt-aarch64/evidence/sign-20/README.md)。

128 参数保留现有源码，主 CSV 使用现有实现本次的 90 次测量结果；下表展示待采用候选相对现有实现的变化。

| 参数 | 结果 | 每侧正式样本数 | 完整流程均值变化 | 完整流程中位数变化 | 采用组件均值降低 |
| --- | --- | ---: | ---: | ---: | --- |
| QingLuan-128 | 保留现有实现 | 90 | 0.26% | 0.57% | 无稳定提升 |
| QingLuan-256 | 采用 | 90 | 2.79% | 2.53% | pqf_qing_component_hash: 2.71%；pqf_qing_component_xof: 1.67% |
| QingLuan-384 | 采用 | 90 | 2.86% | 2.71% | pqf_qing_component_hash: 3.90%；pqf_qing_component_xof: 4.57% |
| QingLuan-512 | 采用 | 90 | 3.54% | 3.61% | pqf_qing_component_hash: 6.83% |
