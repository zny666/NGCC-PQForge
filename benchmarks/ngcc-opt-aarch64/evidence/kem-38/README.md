# UVW Key Encapsulation Mechanism（kem-38）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| UVW-KEM-128 | 4.67x | 5 |
| UVW-KEM-256 | 4.34x | 5 |
| UVW-KEM-512 | 5.02x | 5 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-38/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

素域矩阵点积接入 32/64 位累加汇编，列表解码中的多项式求值接入 Horner 内核；不同安全等级按配置选择对应实现。

汇编入口：[asm/prime_field.S](../../../../vendor/ngcc-opt-aarch64/kem-38/asm/prime_field.S)、[asm/prime_matrix.S](../../../../vendor/ngcc-opt-aarch64/kem-38/asm/prime_matrix.S)、[asm/prime_poly.S](../../../../vendor/ngcc-opt-aarch64/kem-38/asm/prime_poly.S)。

配置声明的 ISA 要求：`AdvSIMD`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| UVW-KEM-128 | [gf_math_128_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/gf_math_128_asm.c)<br>[kem_instance_128_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/kem_instance_128_asm.c)<br>[list_decoding_128_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/list_decoding_128_asm.c) |
| UVW-KEM-256 | [gf_math_256_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/gf_math_256_asm.c)<br>[kem_instance_256_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/kem_instance_256_asm.c)<br>[list_decoding_256_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/list_decoding_256_asm.c) |
| UVW-KEM-512 | [gf_math_512_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/gf_math_512_asm.c)<br>[kem_instance_512_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/kem_instance_512_asm.c)<br>[list_decoding_512_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-38/list_decoding_512_asm.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
