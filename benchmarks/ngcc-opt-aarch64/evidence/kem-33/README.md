# QUBE（kem-33）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| qube-128 | 1.21x | 90 |
| qube-192 | 1.21x | 90 |
| qube-256 | 0.56x | 90 |
| qube-384 | 0.45x | 90 |
| qube-512 | 0.68x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-33/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-33/asm/sm3.S)。

配置声明的 ISA 要求：`AdvSIMD`、`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| qube-128<br>qube-192<br>qube-256<br>qube-384<br>qube-512 | [auxfunc_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-33/auxfunc_asm.c)<br>[drng_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-33/drng_asm.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。


## 当前采用实现的进一步优化

稀疏环乘法将环旋转拆成两段连续区间，以 NEON 64 位移位和异或累加；保留末字掩码与重复支持元素的异或语义。

| 参数 | 增量均值提升 | 增量中位数提升 | 每侧样本数 |
| --- | ---: | ---: | ---: |
| qube-512 | 2.054× | 2.112× | 90 |
| qube-384 | 1.794× | 1.799× | 90 |
| qube-256 | 1.745× | 1.644× | 90 |

源码：[gf2x_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-33/gf2x_neon.c)。

三参数各通过 70 例 ASan/UBSan 对照，覆盖零权重、重复支持、随机输入及 0/63/64/环尾边界。

倍数相对本轮开始时已发布的 AArch64 实现。Apple M4 Pro/macOS，单线程、未绑核；每侧三批交替顺序执行，正式测量串行，消息 56 字节。端到端为同一样本三项 API 耗时之和。µs 数据和按 4.5 GHz 估算的 cycle 已直接更新最终 CSV。

完整 API 配对对照 36 例通过，比较输出字节、长度、状态与 DRNG；3 组完整 KAT 通过。

完整证据位于 `<cache>/pqforge-arm-optimization/qube-pike-trine`：`final/kem-33/<parameter>/receipt.json`、`optimized/kem-33/kem-33.build.json`、`baseline.json`、`api-diff.json`、`kat.json`。源码、模块、KAT 与原始样本均绑定 SHA-256。
