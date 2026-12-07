# GreatWall Signature Algorithm（sign-13）优化说明

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-13/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

AES 使用 AESE/AESMC；宽块 Rijndael 的 S-box 与列混合采用硬件 AES/NEON，保持 192/256 位 ShiftRows、轮密钥、中间状态及 512 位密钥扩展。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/sign-13/asm/sm3.S)。

配置声明的 ISA 要求：`FEAT_SHA3`、`FEAT_AES`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| GreatWall128f | [glue/GreatWall128f/aes_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall128f/aes_neon.c)<br>[glue/GreatWall128f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall128f/auxfunc.c)<br>[glue/GreatWall128f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall128f/drng.c) |
| GreatWall128s | [glue/GreatWall128s/aes_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall128s/aes_neon.c)<br>[glue/GreatWall128s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall128s/auxfunc.c)<br>[glue/GreatWall128s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall128s/drng.c) |
| GreatWall192f | [glue/GreatWall192f/aes_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall192f/aes_neon.c)<br>[glue/GreatWall192f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall192f/auxfunc.c)<br>[glue/GreatWall192f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall192f/drng.c) |
| GreatWall192s | [glue/GreatWall192s/aes_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall192s/aes_neon.c)<br>[glue/GreatWall192s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall192s/auxfunc.c)<br>[glue/GreatWall192s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall192s/drng.c) |
| GreatWall256f | [glue/GreatWall256f/aes_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall256f/aes_neon.c)<br>[glue/GreatWall256f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall256f/auxfunc.c)<br>[glue/GreatWall256f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall256f/drng.c) |
| GreatWall256s | [glue/GreatWall256s/aes_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall256s/aes_neon.c)<br>[glue/GreatWall256s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall256s/auxfunc.c)<br>[glue/GreatWall256s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall256s/drng.c) |
| GreatWall512f | [glue/GreatWall512f/aes_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall512f/aes_neon.c)<br>[glue/GreatWall512f/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall512f/auxfunc.c)<br>[glue/GreatWall512f/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall512f/drng.c) |
| GreatWall512s | [glue/GreatWall512s/aes_neon.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall512s/aes_neon.c)<br>[glue/GreatWall512s/auxfunc.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall512s/auxfunc.c)<br>[glue/GreatWall512s/drng.c](../../../../vendor/ngcc-opt-aarch64/sign-13/glue/GreatWall512s/drng.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

## 采用结果与验证范围

下表为采用评估时的同参数配对变化；正值表示耗时降低，负值表示回退。当前采用实现的绝对耗时以最终 CSV 为准，组件收益与完整流程变化分别记录。

| 参数 | 每侧样本数 | 完整流程均值降低 | 完整流程中位数降低 | 采用依据 |
| --- | ---: | ---: | ---: | --- |
| GreatWall128f | 90 | -0.062% | -0.274% | 组件收益 |
| GreatWall128s | 90 | 58.713% | 58.870% | 配对测量 |
| GreatWall192f | 90 | 42.089% | 42.843% | 配对测量 |
| GreatWall192s | 90 | 69.310% | 69.309% | 配对测量 |
| GreatWall256f | 90 | 39.965% | 40.013% | 配对测量 |
| GreatWall256s | 90 | 71.442% | 71.506% | 配对测量 |
| GreatWall512f | 9 | -0.155% | -0.118% | 组件收益 |
| GreatWall512s | 9 | 0.511% | 0.586% | 组件收益 |

| 参数 | 组件 | 组件均值耗时降低 |
| --- | --- | ---: |
| GreatWall128f | `pqf_gw_aes_component` | 0.600% |
| GreatWall128f | `pqf_gw_r192_component` | 5.392% |
| GreatWall128f | `pqf_gw_r256_component` | 25.198% |
| GreatWall128s | `pqf_gw_aes_component` | 64.448% |
| GreatWall128s | `pqf_gw_r192_component` | 5.073% |
| GreatWall128s | `pqf_gw_r256_component` | 26.121% |
| GreatWall192f | `pqf_gw_aes_component` | 64.866% |
| GreatWall192f | `pqf_gw_r192_component` | 5.485% |
| GreatWall192f | `pqf_gw_r256_component` | 26.401% |
| GreatWall192s | `pqf_gw_aes_component` | 64.100% |
| GreatWall192s | `pqf_gw_r192_component` | 5.172% |
| GreatWall192s | `pqf_gw_r256_component` | 26.659% |
| GreatWall256f | `pqf_gw_aes_component` | 65.028% |
| GreatWall256f | `pqf_gw_r192_component` | 4.103% |
| GreatWall256f | `pqf_gw_r256_component` | 26.949% |
| GreatWall256s | `pqf_gw_aes_component` | 64.659% |
| GreatWall256s | `pqf_gw_r192_component` | 5.377% |
| GreatWall256s | `pqf_gw_r256_component` | 26.100% |
| GreatWall512f | `pqf_gw_aes_component` | 67.458% |
| GreatWall512f | `pqf_gw_r192_component` | 5.510% |
| GreatWall512f | `pqf_gw_r256_component` | 25.866% |
| GreatWall512s | `pqf_gw_aes_component` | 68.255% |
| GreatWall512s | `pqf_gw_r192_component` | 4.801% |
| GreatWall512s | `pqf_gw_r256_component` | 26.709% |

完整作者 KAT、API/RNG、组件模型、页边界、ABI、独立构建与主树依赖验证通过。GreatWall512f/512s 每侧 9 次，其余每侧 90 次；慢参数每轮各取 3 个种子、预热 1 次，API 用例为 7 个。

完整样本、源码摘要、模块摘要与验证材料保存在工作区外：

- `/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/greatwall-deep-aes-r271`

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
