# AFS-TrEDM（hash-01）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| AFS-TrEDM-1024 | 3.42x | 90 |
| AFS-TrEDM-512 | 2.17x | 90 |
| AFS-TrEDM-768 | 3.02x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-01/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

将 GF(32) Cauchy MDS 的六个方向固定为 XOR 网络；32 位 ARX S-box 使用原生加法、异或和旋转，非线性层以 NEON 并行处理。

汇编入口：[asm/lmds.S](../../../../vendor/ngcc-opt-aarch64/hash-01/asm/lmds.S)、[asm/sbox.S](../../../../vendor/ngcc-opt-aarch64/hash-01/asm/sbox.S)、[asm/nonlinear.S](../../../../vendor/ngcc-opt-aarch64/hash-01/asm/nonlinear.S)。

配置声明的 ISA 要求：`AdvSIMD`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| AFS-TrEDM-512<br>AFS-TrEDM-768<br>AFS-TrEDM-1024 | [glue/lmds.c](../../../../vendor/ngcc-opt-aarch64/hash-01/glue/lmds.c)<br>[glue/permutation.c](../../../../vendor/ngcc-opt-aarch64/hash-01/glue/permutation.c)<br>[glue/sbox.c](../../../../vendor/ngcc-opt-aarch64/hash-01/glue/sbox.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
