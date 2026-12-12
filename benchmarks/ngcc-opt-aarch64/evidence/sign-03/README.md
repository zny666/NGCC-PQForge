# CEDRUS+C（sign-03）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| CEDRUSC-160f | 1.74x | 90 |
| CEDRUSC-160s | 1.64x | 90 |
| CEDRUSC-256f | 1.73x | 90 |
| CEDRUSC-256s | 1.62x | 90 |
| CEDRUSC-384f | 3.58x | 90 |
| CEDRUSC-384s | 2.48x | 90 |
| CEDRUSC-512f | 3.36x | 90 |
| CEDRUSC-512s | 2.90x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-03/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

WOTS 等独立哈希链合并成四路 SM3 批次；已完成 lane 保留端点和末次地址，仅压缩仍活动的 lane，部分批次使用类型对应的回退路径。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-03/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| CEDRUSC-160f | [glue/CEDRUSC-160f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-160f/auxfunc.c)<br>[glue/CEDRUSC-160f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-160f/drng.c)<br>[private/160f/cedrusc_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/160f/cedrusc_batch.c) |
| CEDRUSC-160s | [glue/CEDRUSC-160s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-160s/auxfunc.c)<br>[glue/CEDRUSC-160s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-160s/drng.c)<br>[private/160s/cedrusc_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/160s/cedrusc_batch.c) |
| CEDRUSC-256f | [glue/CEDRUSC-256f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-256f/auxfunc.c)<br>[glue/CEDRUSC-256f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-256f/drng.c)<br>[private/256f/cedrusc_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/256f/cedrusc_batch.c) |
| CEDRUSC-256s | [glue/CEDRUSC-256s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-256s/auxfunc.c)<br>[glue/CEDRUSC-256s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-256s/drng.c)<br>[private/256s/cedrusc_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/256s/cedrusc_batch.c) |
| CEDRUSC-384f | [glue/CEDRUSC-384f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-384f/auxfunc.c)<br>[glue/CEDRUSC-384f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-384f/drng.c)<br>[private/384f/cedrusc_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/384f/cedrusc_batch.c) |
| CEDRUSC-384s | [glue/CEDRUSC-384s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-384s/auxfunc.c)<br>[glue/CEDRUSC-384s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-384s/drng.c)<br>[private/384s/cedrusc_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/384s/cedrusc_batch.c) |
| CEDRUSC-512f | [glue/CEDRUSC-512f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-512f/auxfunc.c)<br>[glue/CEDRUSC-512f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-512f/drng.c)<br>[private/512f/cedrusc_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/512f/cedrusc_batch.c) |
| CEDRUSC-512s | [glue/CEDRUSC-512s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-512s/auxfunc.c)<br>[glue/CEDRUSC-512s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-03/glue/CEDRUSC-512s/drng.c)<br>[private/512s/cedrusc_batch.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/512s/cedrusc_batch.c)<br>[private/512s/fors_candidate.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/512s/fors_candidate.c)<br>[private/512s/xof_candidate.c](../../../../vendor/ngcc-opt-aarch64/sign-03/private/512s/xof_candidate.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
