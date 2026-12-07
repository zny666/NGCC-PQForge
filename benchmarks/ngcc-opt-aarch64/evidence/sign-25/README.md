# SQIsign2D2（sign-25）优化说明

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-25/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

辅助 SM3 接入 AArch64 内核；压缩参数另由 fp.c 桥接保留字段选择、交换、编码及 Montgomery 转换接口。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-25/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| SQISign2Dsquare-Level1-eff_uncompressed | [glue/SQISign2Dsquare-Level1-eff_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-eff_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level1-eff_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-eff_uncompressed/drng.c) |
| SQISign2Dsquare-Level1-eff_compressed | [glue/SQISign2Dsquare-Level1-eff_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-eff_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level1-eff_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-eff_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level1-eff_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-eff_compressed/fp.c) |
| SQISign2Dsquare-Level1-sec_uncompressed | [glue/SQISign2Dsquare-Level1-sec_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level1-sec_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_uncompressed/drng.c) |
| SQISign2Dsquare-Level1-sec_compressed | [glue/SQISign2Dsquare-Level1-sec_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level1-sec_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level1-sec_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_compressed/fp.c) |
| SQISign2Dsquare-Level2-eff_uncompressed | [glue/SQISign2Dsquare-Level2-eff_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level2-eff_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_uncompressed/drng.c) |
| SQISign2Dsquare-Level2-eff_compressed | [glue/SQISign2Dsquare-Level2-eff_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level2-eff_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level2-eff_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_compressed/fp.c) |
| SQISign2Dsquare-Level2-sec_uncompressed | [glue/SQISign2Dsquare-Level2-sec_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-sec_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level2-sec_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-sec_uncompressed/drng.c) |
| SQISign2Dsquare-Level2-sec_compressed | [glue/SQISign2Dsquare-Level2-sec_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-sec_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level2-sec_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-sec_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level2-sec_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-sec_compressed/fp.c) |
| SQISign2Dsquare-Level3-eff_uncompressed | [glue/SQISign2Dsquare-Level3-eff_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level3-eff_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_uncompressed/drng.c)<br>[glue/SQISign2Dsquare-Level3-eff_uncompressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_uncompressed/fp.c) |
| SQISign2Dsquare-Level3-eff_compressed | [glue/SQISign2Dsquare-Level3-eff_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level3-eff_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level3-eff_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_compressed/fp.c) |
| SQISign2Dsquare-Level3-sec_uncompressed | [glue/SQISign2Dsquare-Level3-sec_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level3-sec_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_uncompressed/drng.c)<br>[glue/SQISign2Dsquare-Level3-sec_uncompressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_uncompressed/fp.c) |
| SQISign2Dsquare-Level3-sec_compressed | [glue/SQISign2Dsquare-Level3-sec_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level3-sec_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level3-sec_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_compressed/fp.c) |
| SQISign2Dsquare-Level5-eff_uncompressed | [glue/SQISign2Dsquare-Level5-eff_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level5-eff_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_uncompressed/drng.c)<br>[glue/SQISign2Dsquare-Level5-eff_uncompressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_uncompressed/fp.c) |
| SQISign2Dsquare-Level5-eff_compressed | [glue/SQISign2Dsquare-Level5-eff_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level5-eff_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level5-eff_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_compressed/fp.c) |
| SQISign2Dsquare-Level5-sec_uncompressed | [glue/SQISign2Dsquare-Level5-sec_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level5-sec_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_uncompressed/drng.c)<br>[glue/SQISign2Dsquare-Level5-sec_uncompressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_uncompressed/fp.c) |
| SQISign2Dsquare-Level5-sec_compressed | [glue/SQISign2Dsquare-Level5-sec_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level5-sec_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level5-sec_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_compressed/fp.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
