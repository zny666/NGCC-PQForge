# CEDRUSɑ（sign-04）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| CEDRUSALPHA-160f | 1.80x | 90 |
| CEDRUSALPHA-160s | 1.81x | 90 |
| CEDRUSALPHA-256f | 1.64x | 90 |
| CEDRUSALPHA-256s | 1.72x | 90 |
| CEDRUSALPHA-384f | 2.67x | 90 |
| CEDRUSALPHA-384s | 2.55x | 90 |
| CEDRUSALPHA-512f | 3.05x | 90 |
| CEDRUSALPHA-512s | 3.10x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-04/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

将独立哈希链组织成四路 SM3 批次，结束的 lane 保持端点与哈希地址，仅合并活动 lane；剩余不足四路时按对应类型回退。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-04/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| CEDRUSALPHA-160f | [glue/CEDRUSALPHA-160f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-160f/auxfunc.c)<br>[glue/CEDRUSALPHA-160f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-160f/drng.c)<br>[private/160f/alpha160_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-04/private/160f/alpha160_batch.c) |
| CEDRUSALPHA-160s | [glue/CEDRUSALPHA-160s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-160s/auxfunc.c)<br>[glue/CEDRUSALPHA-160s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-160s/drng.c)<br>[private/160s/alpha160s_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-04/private/160s/alpha160s_batch.c) |
| CEDRUSALPHA-256f | [glue/CEDRUSALPHA-256f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-256f/auxfunc.c)<br>[glue/CEDRUSALPHA-256f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-256f/drng.c)<br>[private/256f/alpha256f_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-04/private/256f/alpha256f_batch.c) |
| CEDRUSALPHA-256s | [glue/CEDRUSALPHA-256s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-256s/auxfunc.c)<br>[glue/CEDRUSALPHA-256s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-256s/drng.c)<br>[private/256s/alpha256s_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-04/private/256s/alpha256s_batch.c) |
| CEDRUSALPHA-384f | [glue/CEDRUSALPHA-384f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-384f/auxfunc.c)<br>[glue/CEDRUSALPHA-384f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-384f/drng.c)<br>[private/384f/alpha384f_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-04/private/384f/alpha384f_batch.c) |
| CEDRUSALPHA-384s | [glue/CEDRUSALPHA-384s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-384s/auxfunc.c)<br>[glue/CEDRUSALPHA-384s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-384s/drng.c)<br>[private/384s/alpha384s_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-04/private/384s/alpha384s_batch.c) |
| CEDRUSALPHA-512f | [glue/CEDRUSALPHA-512f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-512f/auxfunc.c)<br>[glue/CEDRUSALPHA-512f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-512f/drng.c)<br>[private/512f/alpha512f_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-04/private/512f/alpha512f_batch.c) |
| CEDRUSALPHA-512s | [glue/CEDRUSALPHA-512s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-512s/auxfunc.c)<br>[glue/CEDRUSALPHA-512s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/CEDRUSALPHA-512s/drng.c)<br>[glue/alpha-batch-private/module_guard.c](../../../../vendor/ngcc-opt-aarch64/sign-04/glue/alpha-batch-private/module_guard.c)<br>[private/512s/alpha512s_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-04/private/512s/alpha512s_batch.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
