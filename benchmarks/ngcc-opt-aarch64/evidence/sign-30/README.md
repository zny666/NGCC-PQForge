# TRINE（sign-30）优化说明

[English](README-en.md)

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

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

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


## 当前采用实现的进一步优化

在既有 NEON 矩阵计算基础上，规范域乘积与至多 81 项点积采用 SQDMULH 倒数乘法和一次掩码减法约减，输入上界低于 2³¹，商最多少一。常数时间行操作使用 NEON 缩放、掩码加法与乘减；秩、逆矩阵和左右核向量实际使用的变时 RREF 接入同一行内核，保留原有主元搜索、交换次序与零因子分支。非规范输入沿用原标量语义。对角缩放同步减少约减步骤。

| 参数 | 端到端均值提升 | 中位数提升 | 每侧样本数 |
| --- | ---: | ---: | ---: |
| TRINE-256-Balanced | 1.056× | 1.050× | 9 |
| TRINE-256-ShortSig | 1.050× | 1.090× | 9 |

源码：[glue/TRINE-256-Balanced/matrixmod_expanded.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-Balanced/matrixmod_expanded.c) · [glue/TRINE-256-Balanced/matrixelim_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-Balanced/matrixelim_neon.c) · [glue/TRINE-256-ShortSig/matrixmod_expanded.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-ShortSig/matrixmod_expanded.c) · [glue/TRINE-256-ShortSig/matrixelim_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-30/glue/TRINE-256-ShortSig/matrixelim_neon.c)。

采用参数共通过 2,472 例算术对照及 3,576 例 ASan/UBSan 保护页检查，覆盖行长向量边界、零主元、奇异/秩亏矩阵、非规范输入及核向量/逆矩阵输出。倒数约减另通过全部规范域乘积与 2³¹ 以下全部商边界，共 18,863,620 个向量 lane 对照。

倍数相对本轮开始时已发布的 AArch64 实现。Apple M4 Pro/macOS，单线程、未绑核；每侧三批交替顺序执行，正式测量串行，消息 56 字节。端到端为同一样本三项 API 耗时之和。µs 数据和按 4.5 GHz 估算的 cycle 已直接更新最终 CSV。

完整 API 配对对照 24 例通过，比较输出字节、长度、状态与 DRNG；2 组完整 KAT 通过。

完整证据位于 `/Users/bytedance/Library/Caches/pqforge-arm-optimization/qube-pike-trine`：`final/sign-30/<parameter>/receipt.json`、`optimized/sign-30/sign-30.build.json`、`baseline.json`、`api-diff.json`、`kat.json`。源码、模块、KAT 与原始样本均绑定 SHA-256。


## 热点驱动的深入优化

行乘减采用 16 位 Montgomery 算术：q=4093、R=65536、R mod q=48、q⁻¹ mod R=50517。低位乘法与两次 SQDMULH 得到有符号 Montgomery 商；a−h 的范围为 [−2302,6138]，以两次掩码修正恢复规范域元素。因子转换使用固定常数取模，未引入秘密索引访存。原有主元、别名、标量尾部及非规范输入回退语义保持一致。

算术对照 2,472 例、ASan/UBSan 保护页对照 3,576 例通过；每参数另穷举全部因子和全部被乘元素，检查 a=0、a=q−1、混合 a 及 a=b 原地覆盖。行长补齐至 8 的倍数，全部元素均经过 NEON 路径，每参数共 67,190,688 个 lane 对照。实际观测 h∈[−2046,2291]、d∈[−2291,6138]。

| 参数 | 端到端均值提升 | 中位数提升 | 每侧样本数 |
| --- | ---: | ---: | ---: |
| TRINE-256-Balanced | 1.245× | 1.265× | 9 |
| TRINE-256-ShortSig | 1.194× | 1.197× | 9 |

完整 API 配对 24 例及 2 组完整 KAT 通过；输出字节、长度、状态和 DRNG 对齐。倍数相对本轮开始时的已采用 AArch64 实现。Apple M4 Pro/macOS，单线程、未绑核，每侧三批交替顺序，正式测量串行，消息 56 字节。端到端为同一样本三项 API 耗时之和。最终 CSV 已替换为采用数据，cycle 按 4.5 GHz 估算。

完整证据：`/Users/bytedance/Library/Caches/pqforge-arm-optimization/qube-pike-trine-deep` 中的 `baseline.json`、`final/sign-30/<parameter>/receipt.json`、`optimized/sign-30/sign-30.build.json`、`api-diff.json`、`kat.json` 与 `validation-bindings.json`，以 SHA-256 绑定源码、测试、模块、KAT 和原始样本。


## 固定因子倒数内核优化

固定因子行乘减采用 16 位舍入倒数：k=round(f×32768/4093)，SQRDMULH 估计商，低位乘法重构余数。近似误差小于 1/16，余数位于 [−2302,2302]，a−h 位于 [−2302,6394]。按组件实测选择掩码或无符号最小值修正；后者从 d−q、d、d+q 中选择规范余数。采用归一化候选时，同一倒数用于主元行乘法，以 min(h,h+q) 修正。固定常数计算不引入秘密索引访存；主元、别名、标量尾部及非规范回退语义保持一致。

全因子、全被乘元素 NEON lane 对照通过（TRINE-256-Balanced: 83,988,360 / TRINE-256-ShortSig: 83,988,360），覆盖 a=0、a=q−1、混合 a 及原地覆盖；归一化候选额外穷举全部因子与域元素组合。每参数另通过 1236 组矩阵算术对照及 1788 组 ASan/UBSan 保护页对照。实际观测 h∈[−2291,2291]、d∈[−2291,6383]。

| 参数 | 端到端均值提升 | 中位数提升 | 每侧样本数 |
| --- | ---: | ---: | ---: |
| TRINE-256-Balanced | 1.168× | 1.245× | 9 |
| TRINE-256-ShortSig | 1.238× | 1.244× | 9 |

完整 API 配对 24 例及 2 组完整 KAT 通过；输出字节、长度、状态和 DRNG 对齐。倍数相对本轮开始时的已采用 AArch64 实现。Apple M4 Pro/macOS，单线程、未绑核，每侧三批交替顺序，正式测量串行，消息 56 字节。端到端为同一样本三项 API 耗时之和。最终 CSV 已替换为采用数据，cycle 按 4.5 GHz 估算。

完整证据：`/Users/bytedance/Library/Caches/pqforge-arm-optimization/trine-reciprocal-final` 中的 `baseline.json`、`final/sign-30/<parameter>/receipt.json`、`optimized/sign-30/sign-30.build.json`、`api-diff.json`、`kat.json` 与 `validation-bindings.json`，以 SHA-256 绑定源码、测试、模块、KAT 和原始样本。
