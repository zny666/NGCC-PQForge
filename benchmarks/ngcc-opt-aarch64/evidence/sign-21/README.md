# ReSolveD-ɑ（sign-21）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| ReSolveD-alpha-160f | 5.80x | 9 |
| ReSolveD-alpha-160s | 9.19x | 9 |
| ReSolveD-alpha-256f | 5.06x | 9 |
| ReSolveD-alpha-256s | 11.09x | 9 |
| ReSolveD-alpha-384f | 1.19x | 9 |
| ReSolveD-alpha-384s | 1.17x | 9 |
| ReSolveD-alpha-512f | 0.74x | 9 |
| ReSolveD-alpha-512s | 0.54x | 9 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-21/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

域乘法采用 PMULL 和原域约减，384 位域有专用内核；AES 加密接入 AESE/AESMC，PRG、TCCR 与通用哈希桥接共用这些底层算术。

八个参数共用 [enc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/enc.c)、[prg.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/prg.c) 和 [tccr.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/tccr.c)。密钥展开以连续 32 位字计算 AESE SubWord，再按原轮密钥布局存放；宽块 Rijndael 保留原行移位，MixColumns 使用等价 xtime 表达式。512 位参数接入 [fields.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/fields.c) 的 PMULL 算术，SHACAL-2 使用 SHA-256 轮指令，保留其无 feed-forward 的块密码定义。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-21/asm/sm3.S)。

[quicksilver.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/quicksilver.c) 为每四列认证值构建 16 项 XOR 子集表。证明与验证按公开矩阵的四个系数选择一项累加，证明中的噪声位同样按对应奇偶表累加；最后不足四列时只读取有效位。表在单次调用内构建并释放，索引仅依赖公开矩阵，保留原域元素与认证关系。

配置声明的 ISA 要求：`FEAT_SHA3`、`FEAT_AES`、`FEAT_PMULL`、`FEAT_SHA256`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出参数专属包装及部分域桥接。八个参数均接入上述 enc/prg/tccr 公共源码，512 位参数另接入 fields.c；完整替换清单、包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| ReSolveD-alpha-160f | [glue/ReSolveD-alpha-160f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-160f/auxfunc.c)<br>[glue/ReSolveD-alpha-160f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-160f/drng.c)<br>[glue/enc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/enc.c)<br>[glue/fields.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/fields.c)<br>[glue/prg.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/prg.c)<br>[glue/tccr.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/tccr.c) |
| ReSolveD-alpha-160s | [glue/ReSolveD-alpha-160s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-160s/auxfunc.c)<br>[glue/ReSolveD-alpha-160s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-160s/drng.c)<br>[glue/enc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/enc.c)<br>[glue/fields.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/fields.c)<br>[glue/prg.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/prg.c)<br>[glue/tccr.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/tccr.c) |
| ReSolveD-alpha-256f | [glue/ReSolveD-alpha-256f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-256f/auxfunc.c)<br>[glue/ReSolveD-alpha-256f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-256f/drng.c)<br>[glue/enc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/enc.c)<br>[glue/fields.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/fields.c)<br>[glue/prg.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/prg.c)<br>[glue/tccr.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/tccr.c) |
| ReSolveD-alpha-256s | [glue/ReSolveD-alpha-256s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-256s/auxfunc.c)<br>[glue/ReSolveD-alpha-256s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-256s/drng.c)<br>[glue/enc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/enc.c)<br>[glue/fields.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/fields.c)<br>[glue/prg.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/prg.c)<br>[glue/tccr.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/tccr.c) |
| ReSolveD-alpha-384f | [asm/gf384.S](../../../../vendor/ngcc-opt-aarch64/sign-21/asm/gf384.S)<br>[glue/ReSolveD-alpha-384f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-384f/auxfunc.c)<br>[glue/ReSolveD-alpha-384f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-384f/drng.c)<br>[glue/ReSolveD-alpha-384f/universal_hashing.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-384f/universal_hashing.c)<br>[glue/gf384/fields.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/gf384/fields.c) |
| ReSolveD-alpha-384s | [asm/gf384.S](../../../../vendor/ngcc-opt-aarch64/sign-21/asm/gf384.S)<br>[glue/ReSolveD-alpha-384s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-384s/auxfunc.c)<br>[glue/ReSolveD-alpha-384s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-384s/drng.c)<br>[glue/ReSolveD-alpha-384s/universal_hashing.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-384s/universal_hashing.c)<br>[glue/gf384/fields.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/gf384/fields.c) |
| ReSolveD-alpha-512f | [glue/ReSolveD-alpha-512f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-512f/auxfunc.c)<br>[glue/ReSolveD-alpha-512f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-512f/drng.c) |
| ReSolveD-alpha-512s | [glue/ReSolveD-alpha-512s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-512s/auxfunc.c)<br>[glue/ReSolveD-alpha-512s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-21/glue/ReSolveD-alpha-512s/drng.c) |

## 性能数据

以本轮开始时已采用的 AArch64 实现为基线，三批次交替配对、每批每侧三个样本，消息长度 56 字节；每个 API 操作单线程，端到端耗时为 keygen、sign、verify 之和。八项端到端 WALL 均值和中位数均超过 1.5 倍。

| 参数 | 每侧样本数 | 均值加速 | 中位数加速 |
| --- | ---: | ---: | ---: |
| ReSolveD-alpha-160f | 9 | 2.1004× | 2.2166× |
| ReSolveD-alpha-160s | 9 | 2.5161× | 2.3873× |
| ReSolveD-alpha-256f | 9 | 2.0273× | 2.1300× |
| ReSolveD-alpha-256s | 9 | 2.3622× | 2.4302× |
| ReSolveD-alpha-384f | 9 | 6.5348× | 6.5226× |
| ReSolveD-alpha-384s | 9 | 6.7875× | 6.9525× |
| ReSolveD-alpha-512f | 9 | 2.1723× | 2.1190× |
| ReSolveD-alpha-512s | 9 | 1.8730× | 1.9178× |

每个参数通过 512 组原生密码块定向差分，覆盖 AES-192、AES-256、Rijndael-256 与 SHACAL-2。实际矩阵助手通过 768 组原生差分，覆盖 160/256/384/512 位认证值、噪声位、认证键以及非字节对齐行和不足四列的尾部。配对公开输出检查一致；父核验重新读取原始样本，并核对构建记录、模块哈希与完整源码依赖集合。

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
