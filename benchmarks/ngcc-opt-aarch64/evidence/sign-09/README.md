# DOVE（sign-09）优化说明

[English](README-en.md)

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-09/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

GF(256) 向量乘加与缩放使用两张 16 项寄存器表，分别处理字节的低、高半字节。16 字节主体、8 字节余块和不足 8 字节的尾部均走 NEON 查表；尾部通过局部缓冲读取实际长度。向量点积使用 ASIMD 字节多项式乘法，按原实现的 `0x11b` 多项式折叠高次项。矩阵乘法、高斯消元、列向量乘法和二次型接入这些原语。

公共源码为 [blas_neon.h](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/blas_neon.h)、[gf_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/gf_neon.c) 和 [matrix_dot.h](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/matrix_dot.h)。classic 接入 `matrix_classic.c` / `blas_classic.c`，pkc_skc 接入 `matrix_skc.c` / `blas_skc.c`；完整替换清单见配置。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-09/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出参数专属的哈希与随机数包装。公共矩阵与向量源码按上述两种编码形态接入，包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| dove_classic_128 | [glue/dove_classic_128/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_classic_128/auxfunc.c)<br>[glue/dove_classic_128/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_classic_128/drng.c) |
| dove_classic_256 | [glue/dove_classic_256/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_classic_256/auxfunc.c)<br>[glue/dove_classic_256/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_classic_256/drng.c) |
| dove_classic_512 | [glue/dove_classic_512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_classic_512/auxfunc.c)<br>[glue/dove_classic_512/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_classic_512/drng.c) |
| dove_pkc_skc_128 | [glue/dove_pkc_skc_128/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_pkc_skc_128/auxfunc.c)<br>[glue/dove_pkc_skc_128/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_pkc_skc_128/drng.c) |
| dove_pkc_skc_256 | [glue/dove_pkc_skc_256/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_pkc_skc_256/auxfunc.c)<br>[glue/dove_pkc_skc_256/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_pkc_skc_256/drng.c) |
| dove_pkc_skc_512 | [glue/dove_pkc_skc_512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_pkc_skc_512/auxfunc.c)<br>[glue/dove_pkc_skc_512/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-09/glue/dove_pkc_skc_512/drng.c) |

## 性能数据

以本轮开始时已采用的 AArch64 实现为基线，三批次交替配对、每批每侧三个样本，消息长度 56 字节；每个 API 操作单线程，端到端耗时为 keygen、sign、verify 之和。六项端到端 WALL 均值和中位数均超过 1.5 倍。

| 参数 | 每侧样本数 | 均值加速 | 中位数加速 |
| --- | ---: | ---: | ---: |
| dove_classic_128 | 9 | 2.9812× | 3.0898× |
| dove_classic_256 | 9 | 4.5743× | 4.4575× |
| dove_classic_512 | 9 | 7.2976× | 7.7711× |
| dove_pkc_skc_128 | 9 | 3.0299× | 3.0139× |
| dove_pkc_skc_256 | 9 | 4.4249× | 4.3450× |
| dove_pkc_skc_512 | 9 | 7.3450× | 7.3123× |

每个参数通过 449 组原生定向差分，包含 GF(256) 全部 65,536 个乘法组合、点积与矩阵向量乘法的不同长度。配对公开输出检查一致；父核验重新读取原始样本，并核对构建记录、模块哈希与完整源码依赖集合。

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
