# FlexTree（sign-11）优化说明

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-11/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

辅助 SM3 的单路消息调度与轮计算交错以缩短等待；四路压缩采用共享 NEON lane 结构，接入原辅助哈希和随机数接口。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-11/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Flextree-160s | [glue/Flextree-160s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-160s/auxfunc.c)<br>[glue/Flextree-160s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-160s/drng.c) |
| Flextree-160f | [glue/Flextree-160f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-160f/auxfunc.c)<br>[glue/Flextree-160f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-160f/drng.c) |
| Flextree-256s | [glue/Flextree-256s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-256s/auxfunc.c)<br>[glue/Flextree-256s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-256s/drng.c) |
| Flextree-256f | [glue/Flextree-256f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-256f/auxfunc.c)<br>[glue/Flextree-256f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-256f/drng.c) |
| Flextree-384s | [glue/Flextree-384s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-384s/auxfunc.c)<br>[glue/Flextree-384s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-384s/drng.c) |
| Flextree-384f | [glue/Flextree-384f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-384f/auxfunc.c)<br>[glue/Flextree-384f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-384f/drng.c) |
| Flextree-512s | [glue/Flextree-512s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-512s/auxfunc.c)<br>[glue/Flextree-512s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-512s/drng.c) |
| Flextree-512f | [glue/Flextree-512f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-512f/auxfunc.c)<br>[glue/Flextree-512f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/Flextree-512f/drng.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
