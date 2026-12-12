# SQIsignTriangle（sign-27）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| SQIsignTriangle_lvl1 | 1.02x | 90 |
| SQIsignTriangle_lvl2 | 1.07x | 90 |
| SQIsignTriangle_lvl5 | 1.09x | 90 |
| SQIsignTriangle_lvl6 | 1.11x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-27/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-27/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| SQIsignTriangle_lvl1 | [glue/SQIsignTriangle_lvl1/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-27/glue/SQIsignTriangle_lvl1/auxfunc.c)<br>[glue/SQIsignTriangle_lvl1/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-27/glue/SQIsignTriangle_lvl1/drng.c) |
| SQIsignTriangle_lvl2 | [glue/SQIsignTriangle_lvl2/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-27/glue/SQIsignTriangle_lvl2/auxfunc.c)<br>[glue/SQIsignTriangle_lvl2/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-27/glue/SQIsignTriangle_lvl2/drng.c) |
| SQIsignTriangle_lvl5 | [glue/SQIsignTriangle_lvl5/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-27/glue/SQIsignTriangle_lvl5/auxfunc.c)<br>[glue/SQIsignTriangle_lvl5/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-27/glue/SQIsignTriangle_lvl5/drng.c) |
| SQIsignTriangle_lvl6 | [glue/SQIsignTriangle_lvl6/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-27/glue/SQIsignTriangle_lvl6/auxfunc.c)<br>[glue/SQIsignTriangle_lvl6/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-27/glue/SQIsignTriangle_lvl6/drng.c) |

## 性能数据

[性能 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。耗时单位为 µs；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。

## 当前采用结果

四个参数均保留精确冻结的已采用基线及其原 CSV 性能。内联经典 fp2
仅有单样本筛选证据，尚未证实稳健收益；字段汇编、融合 fp2 与谓词试验
也未采用。四个最终当前源码模块均重新构建成功。本轮未追加完整
API/KAT/模型套件。

选择记录、最终模块哈希、构建报告与输入闭包见
`<cache>/pqforge-arm-optimization/relative-1p5-20261207/publication/sq26-27/selection.json`。
未采用尝试带哈希归档在同一缓存的 `unused-trials/`。
