# Dragon Hash Family（hash-07）优化说明

[English](README-en.md)

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-07/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

将 16 轮 ARX 展开到叶子汇编，在多块吸收与挤出期间保持状态驻留寄存器；C 桥接直接完成尾部填充和任意位长 XOF 输出。

汇编入口：[asm/permutation.S](../../../../vendor/ngcc-opt-aarch64/hash-07/asm/permutation.S)。

配置声明的 ISA 要求：`AdvSIMD`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Dragon-512 | [glue/Dragon-512.c](../../../../vendor/ngcc-opt-aarch64/hash-07/glue/Dragon-512.c) |
| Dragon-768 | [glue/Dragon-768.c](../../../../vendor/ngcc-opt-aarch64/hash-07/glue/Dragon-768.c) |
| Dragon-1024 | [glue/Dragon-1024.c](../../../../vendor/ngcc-opt-aarch64/hash-07/glue/Dragon-1024.c) |
| Dragon-XOF-256 | [glue/Dragon-XOF-256.c](../../../../vendor/ngcc-opt-aarch64/hash-07/glue/Dragon-XOF-256.c) |
| Dragon-XOF-384 | [glue/Dragon-XOF-384.c](../../../../vendor/ngcc-opt-aarch64/hash-07/glue/Dragon-XOF-384.c) |
| Dragon-XOF-512 | [glue/Dragon-XOF-512.c](../../../../vendor/ngcc-opt-aarch64/hash-07/glue/Dragon-XOF-512.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
