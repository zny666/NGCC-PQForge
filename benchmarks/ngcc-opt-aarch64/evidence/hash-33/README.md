# Thunder（hash-33）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Thunder-1024 | 1.89x | 90 |
| Thunder-512 | 1.82x | 90 |
| Thunder-768 | 2.85x | 90 |
| Thunder-XOF-256 | 10.07x | 90 |
| Thunder-XOF-384 | 7.66x | 90 |
| Thunder-XOF-512 | 8.87x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-33/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

将 PHO 步骤中的 lane 地址和旋转量固定在标量 AArch64 汇编中，成对装载与存储状态；桥接代码保持原吸收、填充和输出流程。

汇编入口：[asm/pho.S](../../../../vendor/ngcc-opt-aarch64/hash-33/asm/pho.S)。

配置声明的 ISA 要求：。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Thunder-512 | [glue/CryptHash_AlgorithmInstance.c](../../../../vendor/ngcc-opt-aarch64/hash-33/glue/CryptHash_AlgorithmInstance.c) |
| Thunder-768 | [glue/thunder768/CryptHash_AlgorithmInstance.c](../../../../vendor/ngcc-opt-aarch64/hash-33/glue/thunder768/CryptHash_AlgorithmInstance.c) |
| Thunder-1024 | [glue/thunder1024/CryptHash_AlgorithmInstance.c](../../../../vendor/ngcc-opt-aarch64/hash-33/glue/thunder1024/CryptHash_AlgorithmInstance.c) |
| Thunder-XOF-256 | [glue/Thunder-XOF-256/CryptHash_AlgorithmInstance.c](../../../../vendor/ngcc-opt-aarch64/hash-33/glue/Thunder-XOF-256/CryptHash_AlgorithmInstance.c) |
| Thunder-XOF-384 | [glue/Thunder-XOF-384/CryptHash_AlgorithmInstance.c](../../../../vendor/ngcc-opt-aarch64/hash-33/glue/Thunder-XOF-384/CryptHash_AlgorithmInstance.c) |
| Thunder-XOF-512 | [glue/Thunder-XOF-512/CryptHash_AlgorithmInstance.c](../../../../vendor/ngcc-opt-aarch64/hash-33/glue/Thunder-XOF-512/CryptHash_AlgorithmInstance.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
