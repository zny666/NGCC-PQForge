# SQIsign2D-push1/2（sign-26）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| SQIsign2D-lvl1 | 0.32x | 9 |
| SQIsign2D-lvl2 | 0.53x | 9 |
| SQIsign2D-lvl3 | 0.27x | 9 |
| SQIsign2D-lvl4 | 0.24x | 9 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-26/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-26/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

采用实现还包含 `glue/fp.c` 的四位公开指数窗口、
`glue/montgomery.c` 的稀疏 Montgomery 归约、逐等级私有字段与融合 C fp2
内核，以及 `glue/lll.c` 的精确平方复用。lvl1 另接入 `asm/mont4.S`
和可移植符号封装的 `asm/native_addsub4.S`。认证 LLL 源码 SHA-256 为
`4f7c18116d5f2cadf4bb569a24a43b9f0701169b4e59bca0a6dac75bd77503fc`，
保留原精度与有效递推。未采用区间 LLL、直接平方根或未验证整数融合。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出哈希与随机数包装。每个等级还接入同一 glue 子目录中的私有 `fp2.c`、`fused3_fp2.h` 与对应 `fp_<prime>.c`，以及前述公共算术文件。配置保存完整源码接入、包含路径与编译宏。

| 参数 | 接入源码 |
| --- | --- |
| SQIsign2D-lvl1 | [glue/SQIsign2D-lvl1/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-26/glue/SQIsign2D-lvl1/auxfunc.c)<br>[glue/SQIsign2D-lvl1/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-26/glue/SQIsign2D-lvl1/drng.c) |
| SQIsign2D-lvl2 | [glue/SQIsign2D-lvl2/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-26/glue/SQIsign2D-lvl2/auxfunc.c)<br>[glue/SQIsign2D-lvl2/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-26/glue/SQIsign2D-lvl2/drng.c) |
| SQIsign2D-lvl3 | [glue/SQIsign2D-lvl3/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-26/glue/SQIsign2D-lvl3/auxfunc.c)<br>[glue/SQIsign2D-lvl3/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-26/glue/SQIsign2D-lvl3/drng.c) |
| SQIsign2D-lvl4 | [glue/SQIsign2D-lvl4/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-26/glue/SQIsign2D-lvl4/auxfunc.c)<br>[glue/SQIsign2D-lvl4/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-26/glue/SQIsign2D-lvl4/drng.c) |

## 性能数据

[性能 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数，采用下述最终配对中的 9 个优化样本。耗时单位为 µs；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。

## 当前采用结果

下表为相对任务开始时冻结的已优化 AArch64 实现的最终完整流程墙钟收益。完整流程为 keygen、sign、verify 之和；采集采用单线程、`nice 19` 与 macOS 后台任务策略，未绑核。

| 参数 | 均值加速比 | 中位数加速比 | 配对样本 |
| --- | ---: | ---: | ---: |
| SQIsign2D-lvl1 | 1.503551x | 1.468096x | 每侧 9 |
| SQIsign2D-lvl2 | 1.148871x | 1.146057x | 每侧 9 |
| SQIsign2D-lvl3 | 1.256321x | 1.287523x | 每侧 9 |
| SQIsign2D-lvl4 | 1.326302x | 1.351933x | 每侧 9 |

清理后四个最终当前源码模块均重新构建成功。字段乘法/平方与 fp2
乘法/平方的精确差分通过，覆盖边界、别名与独立 fp2 整数数学核对；
lvl1 原生加减每操作 41,024 项独立数学校验通过。三批各三次配对的
内建公开输出验证全部通过；保留既有认证精确 LLL 证据。本轮未追加
完整 API/KAT/模型套件。

收据、源码快照、模块哈希、构建报告、输入闭包与真实最终统计见
`<cache>/pqforge-arm-optimization/relative-1p5-20261207/publication/sq26-27/selection.json`。
未采用尝试带哈希归档在同一缓存的 `unused-trials/`。收益使用全部最终样本；四个参数的均值和中位数均有提升，尚未同时达到 1.5 倍。
