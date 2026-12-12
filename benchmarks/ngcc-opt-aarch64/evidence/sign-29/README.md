# Tins（sign-29）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Tins128 | 0.72x | 9 |
| Tins256 | 0.57x | 9 |
| Tins512 | 0.68x | 9 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-29/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

GF(2^12) 的乘法与向量缩放接入汇编，按 x^12+x^3+1 约减；NEON 一次处理多个 12 位元素，支持原地向量输出。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

本轮优化在叶节点承诺与多项式展开中组织四个独立输入，使四路压缩内核参与完整流程。[drng4.h](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/drng4.h) 批量初始化、生成并逐路更新 DRNG 状态；含排除节点的分组按原标量顺序处理其余节点。[leaf4.h](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/leaf4.h) 与 [commit4.h](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/commit4.h) 批量计算固定长度叶承诺。Tins256/512 的辅助哈希复用固定 HMAC 密钥的 ipad/opad 压缩状态，继续按原消息位长生成填充与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-29/asm/sm3.S)、[asm/gf12.S](../../../../vendor/ngcc-opt-aarch64/sign-29/asm/gf12.S)。

配置声明的 ISA 要求：`FEAT_PMULL`、`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Tins128 | [auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins128/auxfunc.c)、[drng.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins128/drng.c)、[ff_arith.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins128/ff_arith.c)、[bavc_commit.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins128/bavc_commit.c) |
| Tins256 | [auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins256/auxfunc.c)、[drng.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins256/drng.c)、[ff_arith.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins256/ff_arith.c)、[bavc_commit.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins256/bavc_commit.c) |
| Tins512 | [auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins512/auxfunc.c)、[drng.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins512/drng.c)、[ff_arith.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins512/ff_arith.c)、[bavc_commit.c](../../../../vendor/ngcc-opt-aarch64/sign-29/glue/Tins512/bavc_commit.c) |

## 性能数据

[性能 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数，各参数使用下述最终配对中的 9 个优化样本生成统计。CSV 耗时单位为 µs；cycle 为按假定 4.5 GHz 估算的周期数。

本次相对性能的分母为任务开始时冻结的已优化 AArch64 源码重新构建的模块。完整流程为 keygen、sign、verify 之和；每参数采集 3 批、每批 3 个样本，按 AB/BA 顺序配对，以墙钟均值和中位数同时达到 1.5 倍为准。全部 3 参数已完成冻结源码重建与串行配对并达标。采集使用单线程、`nice 19` 和 macOS 后台任务策略，未绑核；每批重新初始化确定性输入，9 次测量对应 3 组不同的公开输出校验值。

| 参数 | 完整流程均值提升 | 完整流程增量中位数提升 | N |
| --- | ---: | ---: | ---: |
| Tins128 | 2.3419x | 2.4329x | 9 |
| Tins256 | 2.1645x | 2.0751x | 9 |
| Tins512 | 2.4702x | 2.5498x | 9 |

缓存根为 `<cache>/pqforge-arm-optimization/relative-1p5-20261207/tins/final/`。`sign-29.build.json` 记录源码输入与模块摘要；`component-diff.json` 关联 3 个最终模块的定向差分；`parent-confirmation.json` 列出各参数最终配对收据。`pair-<参数>-3b/receipt.json` 关联原始样本、基线/优化模块及构建记录。独立核验检查这些摘要并重新计算均值与中位数。

定向差分覆盖四路 DRNG 的初始化、完整状态、非整字节生成与排除节点、叶承诺、固定 HMAC 前缀与 XOF 的边界位长。最终配对内置验证与公开输出对比通过，全部样本保留。验证口径与测量条件见[性能入口说明](../../README.md)。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
