# TRINE（sign-30）优化说明

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-30/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

模矩阵计算的内层循环展开为 NEON 四路约减和成组点积/线性组合；规范性检查与计算融合，先暂存结果，遇到非规范输入或不适用布局时回到原标量路径。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-30/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| TRINE-128-Balanced | [glue/TRINE-128-Balanced/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-128-Balanced/auxfunc.c)<br>[glue/TRINE-128-Balanced/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-128-Balanced/drng.c)<br>[glue/TRINE-128-Balanced/matrixmod_expanded.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-128-Balanced/matrixmod_expanded.c) |
| TRINE-256-Balanced | [glue/TRINE-256-Balanced/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-Balanced/auxfunc.c)<br>[glue/TRINE-256-Balanced/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-Balanced/drng.c)<br>[glue/TRINE-256-Balanced/matrixmod_expanded.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-Balanced/matrixmod_expanded.c) |
| TRINE-512-Balanced | [glue/TRINE-512-Balanced/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-512-Balanced/auxfunc.c)<br>[glue/TRINE-512-Balanced/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-512-Balanced/drng.c)<br>[glue/TRINE-512-Balanced/matrixmod_expanded.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-512-Balanced/matrixmod_expanded.c) |
| TRINE-128-ShortSig | [glue/TRINE-128-ShortSig/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-128-ShortSig/auxfunc.c)<br>[glue/TRINE-128-ShortSig/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-128-ShortSig/drng.c)<br>[glue/TRINE-128-ShortSig/matrixmod_expanded.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-128-ShortSig/matrixmod_expanded.c) |
| TRINE-256-ShortSig | [glue/TRINE-256-ShortSig/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-ShortSig/auxfunc.c)<br>[glue/TRINE-256-ShortSig/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-ShortSig/drng.c)<br>[glue/TRINE-256-ShortSig/matrixmod_expanded.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-ShortSig/matrixmod_expanded.c) |
| TRINE-512-ShortSig | [glue/TRINE-512-ShortSig/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-512-ShortSig/auxfunc.c)<br>[glue/TRINE-512-ShortSig/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-512-ShortSig/drng.c)<br>[glue/TRINE-512-ShortSig/matrixmod_expanded.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-512-ShortSig/matrixmod_expanded.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

## 采用结果与验证范围

下表为采用评估时的同参数配对变化；正值表示耗时降低，负值表示回退。当前采用实现的绝对耗时以最终 CSV 为准，组件收益与完整流程变化分别记录。

| 参数 | 每侧样本数 | 完整流程均值降低 | 完整流程中位数降低 | 采用依据 |
| --- | ---: | ---: | ---: | --- |
| TRINE-128-Balanced | 9 | 19.911% | 20.022% | 配对测量 |
| TRINE-128-ShortSig | 9 | 20.069% | 20.086% | 配对测量 |
| TRINE-256-Balanced | 9 | -0.335% | -0.600% | 组件收益 |
| TRINE-256-ShortSig | 9 | -0.762% | -0.379% | 组件收益 |
| TRINE-512-Balanced | 6 | 34.929% | 34.888% | 配对测量 |
| TRINE-512-ShortSig | 9 | 34.709% | 34.733% | 配对测量 |

| 参数 | 组件 | 组件均值耗时降低 |
| --- | --- | ---: |
| TRINE-128-Balanced | `pqf_trine_combination_component` | 29.704% |
| TRINE-128-Balanced | `pqf_trine_diag_component` | -22.752% |
| TRINE-128-Balanced | `pqf_trine_mul_component` | 54.881% |
| TRINE-128-Balanced | `pqf_trine_rect_component` | 82.284% |
| TRINE-128-Balanced | `pqf_trine_transpose_component` | 11.218% |
| TRINE-128-Balanced | `pqf_trine_vec_component` | -1.945% |
| TRINE-128-ShortSig | `pqf_trine_combination_component` | 29.865% |
| TRINE-128-ShortSig | `pqf_trine_diag_component` | -24.216% |
| TRINE-128-ShortSig | `pqf_trine_mul_component` | 54.702% |
| TRINE-128-ShortSig | `pqf_trine_rect_component` | 82.216% |
| TRINE-128-ShortSig | `pqf_trine_transpose_component` | 15.035% |
| TRINE-128-ShortSig | `pqf_trine_vec_component` | 0.615% |
| TRINE-256-Balanced | `pqf_trine_combination_component` | 2.284% |
| TRINE-256-Balanced | `pqf_trine_diag_component` | -40.521% |
| TRINE-256-Balanced | `pqf_trine_mul_component` | -0.258% |
| TRINE-256-Balanced | `pqf_trine_rect_component` | 80.697% |
| TRINE-256-Balanced | `pqf_trine_transpose_component` | 0.740% |
| TRINE-256-Balanced | `pqf_trine_vec_component` | -1.772% |
| TRINE-256-ShortSig | `pqf_trine_combination_component` | -3.010% |
| TRINE-256-ShortSig | `pqf_trine_diag_component` | -41.621% |
| TRINE-256-ShortSig | `pqf_trine_mul_component` | 0.083% |
| TRINE-256-ShortSig | `pqf_trine_rect_component` | 80.847% |
| TRINE-256-ShortSig | `pqf_trine_transpose_component` | 0.373% |
| TRINE-256-ShortSig | `pqf_trine_vec_component` | -1.774% |
| TRINE-512-Balanced | `pqf_trine_combination_component` | 34.402% |
| TRINE-512-Balanced | `pqf_trine_diag_component` | -42.205% |
| TRINE-512-Balanced | `pqf_trine_mul_component` | 60.309% |
| TRINE-512-Balanced | `pqf_trine_rect_component` | 76.826% |
| TRINE-512-Balanced | `pqf_trine_transpose_component` | 13.241% |
| TRINE-512-Balanced | `pqf_trine_vec_component` | 8.643% |
| TRINE-512-ShortSig | `pqf_trine_combination_component` | 34.090% |
| TRINE-512-ShortSig | `pqf_trine_diag_component` | -38.394% |
| TRINE-512-ShortSig | `pqf_trine_mul_component` | 61.856% |
| TRINE-512-ShortSig | `pqf_trine_rect_component` | 77.361% |
| TRINE-512-ShortSig | `pqf_trine_transpose_component` | 12.801% |
| TRINE-512-ShortSig | `pqf_trine_vec_component` | 8.507% |

最终源码已完成构建与模块加载检查，候选完整流程性能采集已完成。按用户要求停止额外 API、ABI、KAT 与模型验证；既有记录按实际范围保留，本次采用不声明完整功能验证通过。 TRINE-512-Balanced 每侧采用 6 次，其余每侧 9 次；Balanced 的中止批次未纳入统计。

完整样本、源码摘要、模块摘要与验证材料保存在工作区外：

- `/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/trine-deep-matrix-r272`
- `/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/trine-deep-matrix-r272/full-publication-evidence-08803cc0fb7b353716165060e6c33463c1c3ae5eb1ab083394c903a05c2af53e.json`

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
