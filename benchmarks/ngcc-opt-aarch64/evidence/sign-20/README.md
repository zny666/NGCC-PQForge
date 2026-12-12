# Qing Luan（sign-20）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| QingLuan-128 | 1.51x | 90 |
| QingLuan-256 | 1.98x | 90 |
| QingLuan-384 | 2.30x | 90 |
| QingLuan-512 | 3.06x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-20/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

字节素域点积使用 NEON 乘加和模约减；256/384/512 的 hash/XOF 用 LD4 等向量转置组织四路 SM3 输入、状态和摘要，128 保留已有 hash_adapter。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-20/asm/sm3.S)、[asm/fq_dot.S](../../../../vendor/ngcc-opt-aarch64/sign-20/asm/fq_dot.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| QingLuan-128 | [glue/QingLuan-128/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/QingLuan-128/auxfunc.c)<br>[glue/QingLuan-128/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/QingLuan-128/drng.c)<br>[glue/fq_arith.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/fq_arith.c)<br>[glue/hash_adapter.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/hash_adapter.c) |
| QingLuan-256 | [glue/QingLuan-256/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/QingLuan-256/auxfunc.c)<br>[glue/QingLuan-256/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/QingLuan-256/drng.c)<br>[glue/fq_arith.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/fq_arith.c)<br>[glue/hash_transposed.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/hash_transposed.c) |
| QingLuan-384 | [glue/QingLuan-384/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/QingLuan-384/auxfunc.c)<br>[glue/QingLuan-384/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/QingLuan-384/drng.c)<br>[glue/fq_arith.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/fq_arith.c)<br>[glue/hash_transposed.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/hash_transposed.c) |
| QingLuan-512 | [glue/QingLuan-512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/QingLuan-512/auxfunc.c)<br>[glue/QingLuan-512/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/QingLuan-512/drng.c)<br>[glue/fq_arith.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/fq_arith.c)<br>[glue/hash_transposed.c](../../../../vendor/ngcc-opt-aarch64/sign-20/glue/hash_transposed.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

## 采用结果与验证范围

下表为采用评估时的同参数配对变化；正值表示耗时降低，负值表示回退。当前采用实现的绝对耗时以最终 CSV 为准，组件收益与完整流程变化分别记录。

| 参数 | 每侧样本数 | 完整流程均值降低 | 完整流程中位数降低 | 采用依据 |
| --- | ---: | ---: | ---: | --- |
| QingLuan-128 | 90 | 0.264% | 0.573% | 保留现有实现 |
| QingLuan-256 | 90 | 2.795% | 2.529% | 配对测量 |
| QingLuan-384 | 90 | 2.856% | 2.714% | 配对测量 |
| QingLuan-512 | 90 | 3.541% | 3.606% | 配对测量 |

| 参数 | 组件 | 组件均值耗时降低 |
| --- | --- | ---: |
| QingLuan-128 | `pqf_qing_component_hash` | -0.825% |
| QingLuan-128 | `pqf_qing_component_xof` | 1.404% |
| QingLuan-256 | `pqf_qing_component_hash` | 2.712% |
| QingLuan-256 | `pqf_qing_component_xof` | 1.670% |
| QingLuan-384 | `pqf_qing_component_hash` | 3.899% |
| QingLuan-384 | `pqf_qing_component_xof` | 4.567% |
| QingLuan-512 | `pqf_qing_component_hash` | 6.833% |
| QingLuan-512 | `pqf_qing_component_xof` | 1.648% |

最终源码已完成构建与模块加载检查，候选完整流程性能采集已完成。按用户要求停止额外 API、ABI、KAT 与模型验证；既有记录按实际范围保留，本次采用不声明完整功能验证通过。各参数每侧 90 次，3 批各 30 次，每批每侧预热 1 次；加载检查只调用 open/info/close。

QingLuan-128 保留现有实现，最终 CSV 使用该实现的测量；表中的配对变化描述待采用候选，组件未取得稳定提升。

完整样本、源码摘要、模块摘要与验证材料保存在工作区外：

- `<cache>/pqforge-arm-optimization/round2-resume/qing-deep-hash-r274`
- `<cache>/pqforge-arm-optimization/round2-resume/qing-deep-hash-r274/full-publication-evidence-cac8a166464ddb93b3cab487dd176d34cd7276c6f51045b39d805a637e754294.json`

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
