# Sigurd（sign-24）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Sigurd-128 | 1.06x | 90 |
| Sigurd-256 | 1.14x | 90 |
| Sigurd-512 | 0.41x | 9 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-24/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

Sigurd-512 的多项式卷积使用 NEON carryless multiply，先累计未约减的 GF(2^16) 乘积，再统一执行有限域约减；Reed–Solomon 编码及公共状态构造接入向量化运算，减少签名路径中的重复约减与标量循环。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-24/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Sigurd-128 | [glue/Sigurd-128/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-24/glue/Sigurd-128/auxfunc.c)<br>[glue/Sigurd-128/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-24/glue/Sigurd-128/drng.c) |
| Sigurd-256 | [glue/Sigurd-256/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-24/glue/Sigurd-256/auxfunc.c)<br>[glue/Sigurd-256/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-24/glue/Sigurd-256/drng.c) |
| Sigurd-512 | [glue/Sigurd-512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-24/glue/Sigurd-512/auxfunc.c)<br>[glue/Sigurd-512/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-24/glue/Sigurd-512/drng.c)<br>[glue/Sigurd-512/sig_core.c](../../../../vendor/ngcc-opt-aarch64/sign-24/glue/Sigurd-512/sig_core.c)<br>[glue/Sigurd-512/rsencode.c](../../../../vendor/ngcc-opt-aarch64/sign-24/glue/Sigurd-512/rsencode.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。耗时单位为 µs；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。

## 本次采用结果与验证

| 参数 | 增量均值提升 | 增量中位数提升 | 每侧样本数 |
| --- | ---: | ---: | ---: |
| Sigurd-512 | 1.073× | 1.053× | 9 |

提升倍数相对任务开始时冻结的 AArch64 采用实现；端到端为同一样本的 keygen、sign、verify 耗时之和。每侧 3 批 × 3 样本，批次交替先后顺序，消息长度 56 字节，API 单线程。逐操作统计已直接更新 CSV，均值与中位数提升均为墙钟时间统计。

原生检查包含 256 组延迟约减卷积与标量乘法对照。定向比较覆盖 35 组 Reed–Solomon lane/长度组合及 3 组公共状态构造，分别比较输出字节。发布构建重做定向比较，并核对完整 API 的确定性公共输出与实测模块一致。

缓存根目录：`<cache>/pqforge-arm-optimization/deep-batch-20261207/`。测量记录为 `sigurd/deferred-v1/confirmation9/Sigurd-512/receipt.json`，原生检查见 `native/sigurd.json`，发布构建与定向比较见 `sigurd/publish/build/sign-24.build.json`、`sigurd/publish/directed-diff.json`，源码绑定和 API 验证见 `publish-source-bindings.json`、`publish-verification.json`。Sigurd-128 与 Sigurd-256 保留已发布的源码及覆盖配置。
