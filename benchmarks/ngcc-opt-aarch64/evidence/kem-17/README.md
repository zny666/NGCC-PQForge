# Hybrid Equivalent Punctured and Quasi-Cyclic（kem-17）优化说明

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-17/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

编码矩阵的位读写直接访问 64 位字，将列索引计算移出逐行循环；SHAKE/SHA3 包装由 AArch64 对称核心实现，保留 XOF 状态刷新流程。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-17/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| hep-qc-1 | [glue/hep-qc-1/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-17/glue/hep-qc-1/auxfunc.c)<br>[glue/hep-qc-1/code.c](../../../../vendor/ngcc-opt-aarch64/kem-17/glue/hep-qc-1/code.c)<br>[glue/hep-qc-1/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-17/glue/hep-qc-1/drng.c)<br>[glue/hep-qc-1/symmetric.c](../../../../vendor/ngcc-opt-aarch64/kem-17/glue/hep-qc-1/symmetric.c) |
| hep-qc-3 | [glue/hep-qc-3/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-17/glue/hep-qc-3/auxfunc.c)<br>[glue/hep-qc-3/code.c](../../../../vendor/ngcc-opt-aarch64/kem-17/glue/hep-qc-3/code.c)<br>[glue/hep-qc-3/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-17/glue/hep-qc-3/drng.c)<br>[glue/hep-qc-3/symmetric.c](../../../../vendor/ngcc-opt-aarch64/kem-17/glue/hep-qc-3/symmetric.c) |
| hep-qc-5 | [glue/hep-qc-5/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-17/glue/hep-qc-5/auxfunc.c)<br>[glue/hep-qc-5/code.c](../../../../vendor/ngcc-opt-aarch64/kem-17/glue/hep-qc-5/code.c)<br>[glue/hep-qc-5/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-17/glue/hep-qc-5/drng.c)<br>[glue/hep-qc-5/symmetric.c](../../../../vendor/ngcc-opt-aarch64/kem-17/glue/hep-qc-5/symmetric.c) |
| hep-qc-7 | [glue/hep-qc-7/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/kem-17/glue/hep-qc-7/auxfunc.c)<br>[glue/hep-qc-7/code.c](../../../../vendor/ngcc-opt-aarch64/kem-17/glue/hep-qc-7/code.c)<br>[glue/hep-qc-7/drng.c](../../../../vendor/ngcc-opt-aarch64/kem-17/glue/hep-qc-7/drng.c)<br>[glue/hep-qc-7/symmetric.c](../../../../vendor/ngcc-opt-aarch64/kem-17/glue/hep-qc-7/symmetric.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
