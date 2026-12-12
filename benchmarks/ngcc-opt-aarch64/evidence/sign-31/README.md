# TSUOV（sign-31）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| TSUOV_128 | 1.09x | 90 |
| TSUOV_256 | 0.61x | 9 |
| TSUOV_512 | 0.92x | 9 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-31/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

三个安全等级的素域点积接入 dot4 汇编，一次累计四路乘积后约减，保留模 31 运算和原向量布局。TSUOV_256 与 TSUOV_512 进一步采用多列分块点积和 NEON 模 31 行更新，减少矩阵运算与 LU 消元中的重复加载、调用及逐元素约减。这两个参数的辅助哈希与随机数包装接入 SM3 标量及八路内核。

汇编入口：[asm/dot4.S](../../../../vendor/ngcc-opt-aarch64/sign-31/asm/dot4.S)、[asm/dot4_256.S](../../../../vendor/ngcc-opt-aarch64/sign-31/asm/dot4_256.S)、[asm/dot4_512.S](../../../../vendor/ngcc-opt-aarch64/sign-31/asm/dot4_512.S)。

配置声明的 ISA 要求：`FEAT_SHA3`、`FEAT_DotProd`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| TSUOV_128 | [glue/TSUOV_128/tsuov_core.c](../../../../vendor/ngcc-opt-aarch64/sign-31/glue/TSUOV_128/tsuov_core.c) |
| TSUOV_256 | [glue/TSUOV_256/tsuov_core.c](../../../../vendor/ngcc-opt-aarch64/sign-31/glue/TSUOV_256/tsuov_core.c)、同目录 `auxfunc.c`、`drng.c` |
| TSUOV_512 | [glue/TSUOV_512/tsuov_core.c](../../../../vendor/ngcc-opt-aarch64/sign-31/glue/TSUOV_512/tsuov_core.c)、同目录 `auxfunc.c`、`drng.c` |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。耗时单位为 µs；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。

## 本次采用结果与验证

| 参数 | 增量均值提升 | 增量中位数提升 | 每侧样本数 |
| --- | ---: | ---: | ---: |
| TSUOV_256 | 1.199× | 1.147× | 9 |
| TSUOV_512 | 1.261× | 1.228× | 9 |

提升倍数相对任务开始时冻结的 AArch64 采用实现；端到端为同一样本的 keygen、sign、verify 耗时之和。每侧 3 批 × 3 样本，批次交替先后顺序，消息长度 56 字节，API 单线程。逐操作统计已直接更新 CSV，均值与中位数提升均为墙钟时间统计。

定向比较覆盖 dot4 的长度边界和输入别名、SM3 与 XOF 的位长度边界、随机数输出及状态一致性。原生标量对照覆盖多列矩阵点积、模 31 行更新、原地操作与 LU 消元。发布构建另行比较上述定向输出，并核对完整 API 的确定性公共输出与实测模块一致。

缓存根目录：`<cache>/pqforge-arm-optimization/deep-batch-20261207/`。测量记录为 `tsuov/block-v2/confirmation9/TSUOV_256/receipt.json` 与 `TSUOV_512/receipt.json`；原生检查见 `native/tsuov.json`，发布构建与定向比较见 `tsuov/publish/build/sign-31.build.json`、`tsuov/publish/directed-diff.json`，源码绑定和 API 验证见 `publish-source-bindings.json`、`publish-verification.json`。

主内核 SHA-256：TSUOV_256 `419402ebdd8d94330dafc5b337e505f87f51ccdcb265f628f38625d5aac05d3a`；TSUOV_512 `3bbfbd27db3f8edb90afb723f1e778269f602517a47eaaa620b61b78edd9c891`。TSUOV_128 保留已发布的源码及覆盖配置。
