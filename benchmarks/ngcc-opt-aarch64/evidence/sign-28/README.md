# SYDO（sign-28）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| sydo_160f | 0.94x | 9 |
| sydo_160s | 0.88x | 9 |
| sydo_256f | 1.06x | 9 |
| sydo_256s | 1.06x | 9 |
| sydo_512f | 0.76x | 9 |
| sydo_512s | 0.56x | 9 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-28/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

六个参数的普通域乘法、宽乘积与 Quicksilver 固定乘数累加接入 PMULL；64、128、192、256 位二元域及通用哈希内部乘法也使用硬件无进位乘积。固定乘数上下文保存最多 64 字节原始乘数，按提交实现的多项式与字节序完成约减。

AES 密钥展开使用 AESE 的 SubWord；AES 块直接使用 AESE/AESMC。Rijndael-192/256 通过寄存器表重排撤销 AESE 的四列移位，再应用原实现的六列或八列移位。512 位参数的 BLAKE2s 块密码以四个 NEON lane 并行计算列与对角 G 运算。显式清零使用带 memory clobber 的 volatile 汇编存储，保留清零写入。

公共源码为 [field_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/field_pmull.c)、[fields_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/fields_pmull.c)、[uhash_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/uhash_pmull.c)、[quicksilver_pmull.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/quicksilver_pmull.c)、[aes_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/aes_neon.c) 和 [compat_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/compat_neon.c)。512 位参数另接入 [primitives_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/primitives_neon.c)，完整依赖与替换清单见配置及构建记录。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-28/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_SHA3`、`FEAT_PMULL`、`FEAT_AES`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出参数专属的哈希与随机数包装。公共计算源码见上述链接，包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| sydo_160f | [glue/sydo_160f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_160f/auxfunc.c)<br>[glue/sydo_160f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_160f/drng.c) |
| sydo_160s | [glue/sydo_160s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_160s/auxfunc.c)<br>[glue/sydo_160s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_160s/drng.c) |
| sydo_256f | [glue/sydo_256f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_256f/auxfunc.c)<br>[glue/sydo_256f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_256f/drng.c) |
| sydo_256s | [glue/sydo_256s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_256s/auxfunc.c)<br>[glue/sydo_256s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_256s/drng.c) |
| sydo_512f | [glue/sydo_512f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_512f/auxfunc.c)<br>[glue/sydo_512f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_512f/drng.c) |
| sydo_512s | [glue/sydo_512s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_512s/auxfunc.c)<br>[glue/sydo_512s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-28/glue/sydo_512s/drng.c) |

## 性能数据

以本轮开始时已采用的 AArch64 实现为基线，三批次交替配对、每批每侧三个样本，消息长度 56 字节；每个 API 操作单线程，端到端耗时为 keygen、sign、verify 之和。六项端到端 WALL 均值和中位数均超过 1.5 倍。

| 参数 | 每侧样本数 | 均值加速 | 中位数加速 |
| --- | ---: | ---: | ---: |
| sydo_160f | 9 | 5.1683× | 5.2878× |
| sydo_160s | 9 | 5.5307× | 5.5018× |
| sydo_256f | 9 | 6.0246× | 6.0345× |
| sydo_256s | 9 | 6.5134× | 6.4338× |
| sydo_512f | 9 | 2.5575× | 2.5227× |
| sydo_512s | 9 | 1.6560× | 1.6373× |

160/256 位参数各通过 2,506 组原生定向差分，512 位参数各通过 2,634 组，覆盖密码块、密钥展开、普通与宽域乘法、通用哈希，以及 224 组清零长度/偏移边界。配对公开输出检查一致；父核验重新读取原始样本，并核对构建记录、模块哈希与完整源码依赖集合。

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
