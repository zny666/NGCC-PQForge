# FlexTree（sign-11）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Flextree-160f | 0.71x | 9 |
| Flextree-160s | 0.86x | 9 |
| Flextree-256f | 0.80x | 9 |
| Flextree-256s | 0.79x | 9 |
| Flextree-384f | 1.15x | 9 |
| Flextree-384s | 1.27x | 9 |
| Flextree-512f | 1.39x | 9 |
| Flextree-512s | 1.25x | 9 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-11/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

辅助 SM3 的单路消息调度与轮计算交错以缩短等待，保留原辅助哈希和随机数接口。四路压缩预载轮常量并缩短轮计算的依赖链。

WOTS^C 叶节点将独立链分组计算，同时保留各链长度、签名截取位置和公钥排列。PORS 的深叶、短叶与各树层分组生成，保留参考实现已有的预计算组合数映射。固定长度 PRF、thash1、thash2 使用批量 SM3；64 字节公种子前缀在一次调用中复用，长输出保留原 XOF 计数器。小组合数仅在结果有界于 64 位的既有路径上，以移除二次幂因子后的模逆实现精确除法。

160f 的 WOTS 与 PORS 使用八路内核：预展开两组消息调度，交错计算两组四路状态。其余参数使用四路内核。WOTS 计数器搜索以四路计算、按原顺序选择首个成功值，并保留搜索上限。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-11/asm/sm3.S) 与 [asm/sm3x8.S](../../../../vendor/ngcc-opt-aarch64/sign-11/asm/sm3x8.S)。固定长度批量接口见 [batch.h](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/batch.h) 和 [batch8.h](../../../../vendor/ngcc-opt-aarch64/sign-11/glue/batch8.h)。

配置声明的 ISA 要求：`FEAT_SHA3`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出保留的辅助接口替换。所有参数还替换各自 `wotsx1.c`、`pors_fp.c` 和 `merkle.c`；完整映射、包含路径与编译宏见配置。参考源码保持只读。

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

[性能 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数，各参数使用下述最终配对中的 9 个优化样本生成统计。CSV 耗时单位为 µs；cycle 为按假定 4.5 GHz 估算的周期数。

本次相对性能的分母为任务开始时冻结的已优化 AArch64 源码重新构建的模块。完整流程为 keygen、sign、verify 之和；每参数采集 3 批、每批 3 个样本，按 AB/BA 顺序配对，以墙钟均值和中位数同时达到 1.5 倍为准。配对工具检查确定性输入对应的输出一致性，保留所有样本。

全部 8 参数已完成冻结源码重建与串行配对，每参数 9 个样本，墙钟均值与中位数均达到相对冻结采用实现的 1.5 倍目标。采集使用单线程、`nice 19` 和 macOS 后台任务策略，未绑核。各批次重新初始化确定性输入，因此 9 次测量对应 3 组不同的公开输出校验值。

| 参数 | 完整流程均值提升 | 完整流程增量中位数提升 | N |
| --- | ---: | ---: | ---: |
| Flextree-160s | 1.6392x | 1.6269x | 9 |
| Flextree-160f | 1.8855x | 1.8362x | 9 |
| Flextree-256s | 1.5895x | 1.6440x | 9 |
| Flextree-256f | 1.7020x | 1.7191x | 9 |
| Flextree-384s | 1.8256x | 1.8289x | 9 |
| Flextree-384f | 1.7686x | 1.7863x | 9 |
| Flextree-512s | 2.0415x | 2.0571x | 9 |
| Flextree-512f | 2.1811x | 2.2176x | 9 |

缓存根为 `<cache>/pqforge-arm-optimization/relative-1p5-20261207/flextree/final/`：`source/sign-11/` 为源码快照，`source-sha256.json` 为源码指纹，`sign-11.build.json` 记录构建输入与模块指纹，`parent-confirmation.json` 列出最终配对收据。各参数的 `pair-<参数>-3b/receipt.json` 关联原始样本、基线/优化模块及构建记录。独立核验重新计算均值与中位数，并检查源码、构建、模块、采样文件及采集器摘要。

八路压缩通过 1,000 组随机输入与四路内核的差分；精确组合数除法检查覆盖 `n=0..429271`、`j=1..63` 中结果不超过 64 位的递推步骤。本次验证范围为这些定向检查及最终配对的内置验证与公开输出对比。

验证口径与测量条件见[性能入口说明](../../README.md)。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
