# SQIsign2D2（sign-25）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| SQISign2Dsquare-Level1-eff_compressed | 0.28x | 9 |
| SQISign2Dsquare-Level1-eff_uncompressed | 1.00x | 90 |
| SQISign2Dsquare-Level1-sec_compressed | 0.25x | 9 |
| SQISign2Dsquare-Level1-sec_uncompressed | 1.02x | 90 |
| SQISign2Dsquare-Level2-eff_compressed | 0.20x | 9 |
| SQISign2Dsquare-Level2-eff_uncompressed | 0.98x | 90 |
| SQISign2Dsquare-Level2-sec_compressed | 1.00x | 90 |
| SQISign2Dsquare-Level2-sec_uncompressed | 0.99x | 90 |
| SQISign2Dsquare-Level3-eff_compressed | 0.24x | 9 |
| SQISign2Dsquare-Level3-eff_uncompressed | 0.98x | 90 |
| SQISign2Dsquare-Level3-sec_compressed | 0.99x | 90 |
| SQISign2Dsquare-Level3-sec_uncompressed | 0.98x | 90 |
| SQISign2Dsquare-Level5-eff_compressed | 0.29x | 9 |
| SQISign2Dsquare-Level5-eff_uncompressed | 0.99x | 90 |
| SQISign2Dsquare-Level5-sec_compressed | 1.03x | 90 |
| SQISign2Dsquare-Level5-sec_uncompressed | 1.00x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-25/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

辅助 SM3 接入 AArch64 内核；压缩参数另由 fp.c 桥接保留字段选择、交换、编码及 Montgomery 转换接口。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-25/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_SHA3`。

### 采用的字段机制

五个压缩参数采用下表中的独立实测实现，其余 11 个参数保持原有采用配置与源码。
五项实现均保留原有 SM3 接入，并使用参数私有字段替换及 [LLL 临时量复用](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/lll.c)；LLL 的整数运算、浮点精度与舍入规则保持不变。

| 参数（`SQISign2Dsquare-` 前缀） | 采用机制 |
| --- | --- |
| Level1-eff_compressed | [p255 Montgomery 汇编](../../../../vendor/ngcc-opt-aarch64/sign-25/asm/montgomery_p255.S)、四宽乘积扩域乘法与专用扩域平方；[无栈加减叶函数](../../../../vendor/ngcc-opt-aarch64/sign-25/asm/native_addsub_p255.S)先加载输入并作规范条件归约。 |
| Level1-sec_compressed | [p271 字段核](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_compressed/fp_p271.c)使用原生宽整数进位与稀疏 `p+1` Montgomery 归约，保留原扩域公式。 |
| Level2-eff_compressed | p320 稀疏 Montgomery 字段核与[三乘积扩域乘法](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_compressed/fused3_fp2.h)：计算 `ac`、`bd`、`(a+b)(c+d)`，保留和的进位并规范归约。 |
| Level3-eff_compressed | [p511 对称 Comba 平方](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_compressed/fp_p511.c)将交叉项计算一次后翻倍，保留第 129 位并结合稀疏归约。 |
| Level5-eff_compressed | [p1024 对称 Comba 平方](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_compressed/fp_p1024.c)，保留完整进位与规范输出。 |

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出公共哈希与编码接入文件，新增字段机制见上表。全部替换文件、包含路径与编译宏以配置为准。

| 参数 | 接入源码 |
| --- | --- |
| SQISign2Dsquare-Level1-eff_uncompressed | [glue/SQISign2Dsquare-Level1-eff_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-eff_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level1-eff_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-eff_uncompressed/drng.c) |
| SQISign2Dsquare-Level1-eff_compressed | [glue/SQISign2Dsquare-Level1-eff_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-eff_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level1-eff_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-eff_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level1-eff_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-eff_compressed/fp.c) |
| SQISign2Dsquare-Level1-sec_uncompressed | [glue/SQISign2Dsquare-Level1-sec_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level1-sec_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_uncompressed/drng.c) |
| SQISign2Dsquare-Level1-sec_compressed | [glue/SQISign2Dsquare-Level1-sec_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level1-sec_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level1-sec_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level1-sec_compressed/fp.c) |
| SQISign2Dsquare-Level2-eff_uncompressed | [glue/SQISign2Dsquare-Level2-eff_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level2-eff_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_uncompressed/drng.c) |
| SQISign2Dsquare-Level2-eff_compressed | [glue/SQISign2Dsquare-Level2-eff_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level2-eff_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level2-eff_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-eff_compressed/fp.c) |
| SQISign2Dsquare-Level2-sec_uncompressed | [glue/SQISign2Dsquare-Level2-sec_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-sec_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level2-sec_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-sec_uncompressed/drng.c) |
| SQISign2Dsquare-Level2-sec_compressed | [glue/SQISign2Dsquare-Level2-sec_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-sec_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level2-sec_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-sec_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level2-sec_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level2-sec_compressed/fp.c) |
| SQISign2Dsquare-Level3-eff_uncompressed | [glue/SQISign2Dsquare-Level3-eff_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level3-eff_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_uncompressed/drng.c)<br>[glue/SQISign2Dsquare-Level3-eff_uncompressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_uncompressed/fp.c) |
| SQISign2Dsquare-Level3-eff_compressed | [glue/SQISign2Dsquare-Level3-eff_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level3-eff_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level3-eff_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-eff_compressed/fp.c) |
| SQISign2Dsquare-Level3-sec_uncompressed | [glue/SQISign2Dsquare-Level3-sec_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level3-sec_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_uncompressed/drng.c)<br>[glue/SQISign2Dsquare-Level3-sec_uncompressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_uncompressed/fp.c) |
| SQISign2Dsquare-Level3-sec_compressed | [glue/SQISign2Dsquare-Level3-sec_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level3-sec_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level3-sec_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level3-sec_compressed/fp.c) |
| SQISign2Dsquare-Level5-eff_uncompressed | [glue/SQISign2Dsquare-Level5-eff_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level5-eff_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_uncompressed/drng.c)<br>[glue/SQISign2Dsquare-Level5-eff_uncompressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_uncompressed/fp.c) |
| SQISign2Dsquare-Level5-eff_compressed | [glue/SQISign2Dsquare-Level5-eff_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level5-eff_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level5-eff_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-eff_compressed/fp.c) |
| SQISign2Dsquare-Level5-sec_uncompressed | [glue/SQISign2Dsquare-Level5-sec_uncompressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_uncompressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level5-sec_uncompressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_uncompressed/drng.c)<br>[glue/SQISign2Dsquare-Level5-sec_uncompressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_uncompressed/fp.c) |
| SQISign2Dsquare-Level5-sec_compressed | [glue/SQISign2Dsquare-Level5-sec_compressed/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_compressed/auxfunc.c)<br>[glue/SQISign2Dsquare-Level5-sec_compressed/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_compressed/drng.c)<br>[glue/SQISign2Dsquare-Level5-sec_compressed/fp.c](../../../../vendor/ngcc-opt-aarch64/sign-25/glue/SQISign2Dsquare-Level5-sec_compressed/fp.c) |

## 性能数据

五个新增采用参数的完整 KeyGen+Sign+Verify 配对测量如下；分母为本轮开始时已优化的 AArch64 实现，每侧 3 批、每批 3 个样本，全部 9 个样本参与统计。测量为单线程、`nice 19` 与 macOS 后台任务策略，未硬绑核。

| 参数（`SQISign2Dsquare-` 前缀） | 均值加速比 | 中位数加速比 |
| --- | ---: | ---: |
| Level1-eff_compressed | 1.206× | 1.188× |
| Level1-sec_compressed | 1.036× | 1.076× |
| Level2-eff_compressed | 1.284× | 1.312× |
| Level3-eff_compressed | 1.153× | 1.168× |
| Level5-eff_compressed | 1.240× | 1.198× |

最终 16 个参数均构建通过。五个变更参数通过 9 项字段差分、独立基域数学公式、进位边界与左右/全部别名检查；p320 另通过独立扩域 Montgomery 边界差分。每项最终配对的公开输出一致。本轮验证范围为构建、针对性字段差分与完整流程配对，未新增完整 API/ABI、KAT 或模型套件。其余 11 个未改参数保留原性能数据。

[性能 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数，五个变更参数采用上述最终配对的 9 个优化样本。耗时单位为 µs；cycle 为按假定 4.5 GHz 估算的周期数。五个参数均有提升，尚未达到 1.5 倍。

验证口径与测量条件见[性能入口说明](../../README.md)。最终收据、构建报告、模块与源码摘要见 `<cache>/pqforge-arm-optimization/relative-1p5-20261207/publication/sq25/selection.json`；未采用尝试在同一缓存的 `unused-trials/` 带哈希归档。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
