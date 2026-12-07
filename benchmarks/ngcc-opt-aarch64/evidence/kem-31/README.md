# QIMEN-PIKE（kem-31）优化说明

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-31/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

Fp 与 Fp2 算术在同一编译单元内融合，直接内联底层 modmul/modsqr，减少包装调用。NGCC-2/3 的批量求逆先计算范数 a²+b²，在 Fp 中做前缀积与一次求逆，再反向恢复各 Fp2 元素。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-31/asm/sm3.S)。

配置声明的 ISA 要求：`AdvSIMD`、`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| NGCC-1 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-31/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-31/drng_asm.c)<br>[field_fused.c](../../../../vendor/ngcc-opt-aarch64/kem-31/field_fused.c)<br>[fp2_fused.c](../../../../vendor/ngcc-opt-aarch64/kem-31/fp2_fused.c)<br>[pike_hash_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-31/pike_hash_asm.c) |
| NGCC-2 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-31/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-31/drng_asm.c)<br>[field_expanded_2.c](../../../../vendor/ngcc-opt-aarch64/kem-31/field_expanded_2.c)<br>[fp2_fused.c](../../../../vendor/ngcc-opt-aarch64/kem-31/fp2_fused.c) |
| NGCC-3 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-31/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-31/drng_asm.c)<br>[field_expanded_3.c](../../../../vendor/ngcc-opt-aarch64/kem-31/field_expanded_3.c)<br>[fp2_fused.c](../../../../vendor/ngcc-opt-aarch64/kem-31/fp2_fused.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

## 采用结果与验证范围

下表为采用评估时的同参数配对变化；正值表示耗时降低，负值表示回退。当前采用实现的绝对耗时以最终 CSV 为准，组件收益与完整流程变化分别记录。

| 参数 | 每侧样本数 | 完整流程均值降低 | 完整流程中位数降低 | 采用依据 |
| --- | ---: | ---: | ---: | --- |
| NGCC-2 | 90 | 0.171% | 0.062% | 组件收益 |
| NGCC-3 | 90 | -0.003% | -0.053% | 组件收益 |

| 参数 | 组件 | 组件均值耗时降低 |
| --- | --- | ---: |
| NGCC-2 | `pqf_pike_batch16` | 5.167% |
| NGCC-2 | `pqf_pike_batch4` | 2.308% |
| NGCC-2 | `pqf_pike_batch64` | 12.243% |
| NGCC-2 | `pqf_pike_field_mul` | 2.268% |
| NGCC-2 | `pqf_pike_field_sqr` | -0.127% |
| NGCC-2 | `pqf_pike_fp2_inv` | -0.084% |
| NGCC-2 | `pqf_pike_fp2_mul` | -1.900% |
| NGCC-2 | `pqf_pike_fp2_sqr` | 1.014% |
| NGCC-3 | `pqf_pike_batch16` | 3.586% |
| NGCC-3 | `pqf_pike_batch4` | 1.051% |
| NGCC-3 | `pqf_pike_batch64` | 7.003% |
| NGCC-3 | `pqf_pike_field_mul` | 0.403% |
| NGCC-3 | `pqf_pike_field_sqr` | 3.251% |
| NGCC-3 | `pqf_pike_fp2_inv` | -0.192% |
| NGCC-3 | `pqf_pike_fp2_mul` | -0.516% |
| NGCC-3 | `pqf_pike_fp2_sqr` | -1.607% |

最终源码已完成构建与模块加载检查，候选完整流程性能采集已完成。按用户要求停止额外 API、ABI、KAT 与模型验证；既有记录按实际范围保留，本次采用不声明完整功能验证通过。 各参数每侧 90 次，3 批各 30 次，每批每侧预热 1 次；加载检查只调用 open/info/close。

完整样本、源码摘要、模块摘要与验证材料保存在工作区外：

- `/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/pike-deep-field-r273`
- `/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/pike-deep-field-r273/full-publication-evidence-f0958f153af2c3735b07be6cab357a4375bfa9975988ac024c82ac3eb9e69733.json`

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
