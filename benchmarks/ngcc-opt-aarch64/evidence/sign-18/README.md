# Origami（sign-18）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Origami-128 | 1.42x | 9 |
| Origami-256 | 0.48x | 9 |
| Origami-384 | 0.97x | 9 |
| Origami-512 | 1.01x | 9 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-18/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

AES-128 CTR 使用 AESE/AESMC 四路并行，保留零 IV 和末尾 32 位大端计数器；AES-256 ECB 及两种密钥展开也接入硬件指令。实现位于 [aes_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/aes_neon.c)。

GF(16) 加减直接使用 XOR。系数流在重填时通过 NEON zip 按原低、高半字节顺序展开，整段读取用于公开映射与签名线性系统。残差位置沿原模索引递增，整段没有残差时一次跳过；GF(16) 点积按 `x^4+x+1` 约减字节多项式乘积。公开变量乘积在每个 zone 内复用，签名构造保留原排列到矩阵列的映射。公共入口为 [gf_fast.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/gf_fast.c)，核心实现为 [origami_core.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/origami_core.c)。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-18/asm/sm3.S)。

公开仿射系数流按每条方程实际消耗的 GF(16) 元素数限制最后一次 XOF 输出，保留原 4096 字节分块边界、块计数器与输入。短块按原低、高半字节顺序展开，非 16 字节整长的尾部先逐字节处理。

签名时将当前 zone 首次生成、完成残差替换的系数缓存，在同一签名的后续重试中复用。系数只依赖当前密钥与 zone；各次重试仍重新计算线性系统和解。缓存最多 16 MiB，zone 结束即释放；超出上限或分配失败时按原流式路径生成。

配置声明的 ISA 要求：`FEAT_SHA3`、`FEAT_AES`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出参数专属的哈希与随机数包装。四个参数共用上述 AES 与 GF(16) 核心，通过对应头文件选择原参数常量；完整替换清单、包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Origami-128 | [glue/Origami-128/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/Origami-128/auxfunc.c)<br>[glue/Origami-128/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/Origami-128/drng.c) |
| Origami-256 | [glue/Origami-256/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/Origami-256/auxfunc.c)<br>[glue/Origami-256/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/Origami-256/drng.c) |
| Origami-384 | [glue/Origami-384/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/Origami-384/auxfunc.c)<br>[glue/Origami-384/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/Origami-384/drng.c) |
| Origami-512 | [glue/Origami-512/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/Origami-512/auxfunc.c)<br>[glue/Origami-512/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-18/glue/Origami-512/drng.c) |

## 性能数据

以本轮开始时已采用的 AArch64 实现为基线，三批次交替配对、每批每侧三个样本，消息长度 56 字节；每个 API 操作单线程，端到端耗时为 keygen、sign、verify 之和。四项端到端 WALL 均值和中位数均超过 1.5 倍。

| 参数 | 每侧样本数 | 均值加速 | 中位数加速 |
| --- | ---: | ---: | ---: |
| Origami-128 | 9 | 2.6032× | 2.5123× |
| Origami-256 | 9 | 3.1196× | 3.3747× |
| Origami-384 | 9 | 1.7759× | 1.7724× |
| Origami-512 | 9 | 1.7544× | 1.8004× |

每个参数通过 224 组 AES 原生定向差分及 105 组 XOF 短输出前缀检查。实际 GF(16) 向量助手通过 1,356 组差分，系数流通过 54 组边界检查；Origami-256 的缓存与重新生成签名系统通过 28 组对照，覆盖全部 zone 和变化输入。配对公开输出检查一致；父核验重新读取原始样本，并核对构建记录、模块哈希与完整源码依赖集合。

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
