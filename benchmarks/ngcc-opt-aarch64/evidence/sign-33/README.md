# VDOO: Vinegar-Diagonal-Oil-Oil（sign-33）优化说明

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-33/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

塔域 Boolean 电路并行计算两个半字节；矩阵分块共享查表装载，一次服务两到四个向量，密钥生成、签名与验签桥接复用表和行乘加。

汇编入口：[asm/binary_field.S](../../../../vendor/ngcc-opt-aarch64/sign-33/asm/binary_field.S)、[asm/matrix.S](../../../../vendor/ngcc-opt-aarch64/sign-33/asm/matrix.S)。

配置声明的 ISA 要求：`AdvSIMD`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| vdoo_128<br>vdoo_256<br>vdoo_512 | [parallel_matrix_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-33/parallel_matrix_asm.c)<br>[vdoo_keypair_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-33/vdoo_keypair_asm.c)<br>[vdoo_sign_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-33/vdoo_sign_asm.c)<br>[vdoo_verif_asm.c](../../../../vendor/ngcc-opt-aarch64/sign-33/vdoo_verif_asm.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
