# QIMEN-PIKE（kem-31）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| NGCC-1 | 1.03x | 30 |
| NGCC-2 | 0.98x | 90 |
| NGCC-3 | 0.17x | 90 |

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

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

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

- `<cache>/pqforge-arm-optimization/round2-resume/pike-deep-field-r273`
- `<cache>/pqforge-arm-optimization/round2-resume/pike-deep-field-r273/full-publication-evidence-f0958f153af2c3735b07be6cab357a4375bfa9975988ac024c82ac3eb9e69733.json`

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。


## 当前采用实现的进一步优化

保留提交实现的 13×59 / 26×60 位 Montgomery 表示及精确惰性输出。NGCC-3 的乘法使用两条独立进位链的 AArch64 汇编，缓存低 13 个输入字。平方继续使用原实现，内部幂链及编码转换调用同一乘法。

| 参数 | 增量均值提升 | 增量中位数提升 | 每侧样本数 |
| --- | ---: | ---: | ---: |
| NGCC-3 | 1.048× | 1.044× | 90 |

源码：[field_expanded_3.c](../../../../vendor/ngcc-opt-aarch64/kem-31/field_expanded_3.c) · [modarith_p1534.inc](../../../../vendor/ngcc-opt-aarch64/kem-31/modarith_p1534.inc) · [asm/mont3.S](../../../../vendor/ngcc-opt-aarch64/kem-31/asm/mont3.S)。

采用的乘法实现共通过 8,000 例 ASan/UBSan 与保护页对照，覆盖精确原始输出、输入原地覆盖和两输入相同；实际模块另核验随机域乘法及 Fp/Fp2/批量求逆探针。

倍数相对本轮开始时已发布的 AArch64 实现。Apple M4 Pro/macOS，单线程、未绑核；每侧三批交替顺序执行，正式测量串行，消息 56 字节。端到端为同一样本三项 API 耗时之和。µs 数据和按 4.5 GHz 估算的 cycle 已直接更新最终 CSV。

完整 API 配对对照 12 例通过，比较输出字节、长度、状态与 DRNG；1 组完整 KAT 通过。

篡改密文中 6 例在基线和优化模块均触发提交代码的 `point_ratio` 断言；以隔离子进程核验两侧同为 SIGABRT。该既有行为保持一致，未将其记为正常的错误码返回。

完整证据位于 `<cache>/pqforge-arm-optimization/qube-pike-trine`：`final/kem-31/<parameter>/receipt.json`、`optimized/kem-31/kem-31.build.json`、`baseline.json`、`api-diff.json`、`kat.json`。源码、模块、KAT 与原始样本均绑定 SHA-256。
