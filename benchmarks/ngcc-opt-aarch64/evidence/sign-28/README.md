# SYDO（sign-28）优化说明

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-28/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

sydo_160f 的 GF(2^160) 乘法以 PMULL 替代逐位乘积，使用提交实现的域约减；其他参数按配置接入辅助哈希。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-28/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_SHA3`、`FEAT_PMULL`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| sydo_160f | [glue/sydo_160f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_160f/auxfunc.c)<br>[glue/sydo_160f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_160f/drng.c)<br>[glue/sydo_160f/field.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_160f/field.c) |
| sydo_160s | [glue/sydo_160s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_160s/auxfunc.c)<br>[glue/sydo_160s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_160s/drng.c) |
| sydo_256f | [glue/sydo_256f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_256f/auxfunc.c)<br>[glue/sydo_256f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_256f/drng.c) |
| sydo_256s | [glue/sydo_256s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_256s/auxfunc.c)<br>[glue/sydo_256s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_256s/drng.c) |
| sydo_512f | [glue/sydo_512f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_512f/auxfunc.c)<br>[glue/sydo_512f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_512f/drng.c) |
| sydo_512s | [glue/sydo_512s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_512s/auxfunc.c)<br>[glue/sydo_512s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_512s/drng.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
