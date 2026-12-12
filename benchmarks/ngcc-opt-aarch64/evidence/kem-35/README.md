# Scloud+（kem-35）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Scloudplus-128-AES-packed10 | 17.01x | 90 |
| Scloudplus-128-SHAKE-packed10 | 2.24x | 90 |
| Scloudplus-128-SM3-packed10 | 2.62x | 90 |
| Scloudplus-192-AES-packed10 | 14.09x | 90 |
| Scloudplus-192-SHAKE-packed10 | 2.18x | 90 |
| Scloudplus-192-SM3-packed10 | 2.71x | 90 |
| Scloudplus-256-AES-packed10 | 15.76x | 90 |
| Scloudplus-256-SHAKE-packed10 | 2.30x | 90 |
| Scloudplus-256-SM3-packed10 | 2.73x | 90 |
| Scloudplus-384-AES-packed10 | 15.26x | 90 |
| Scloudplus-384-SHAKE-packed10 | 2.26x | 90 |
| Scloudplus-384-SM3-packed10 | 2.73x | 90 |
| Scloudplus-512-AES-packed10 | 15.87x | 90 |
| Scloudplus-512-SHAKE-packed10 | 2.38x | 90 |
| Scloudplus-512-SM3-packed10 | 3.00x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/kem-35/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

矩阵乘法使用 NEON 4×8 分块与 SME 16×16 外积，成对输入转置后复用装载；SHAKE 吸收/挤出融合，AES 八块交错并保持轮密钥驻留；序列化使用 NEON，AES 参数只初始化必要行尾。

辅助哈希与随机数生成接入 AArch64 SM3 压缩内核。共享内核提供标量压缩及四路独立 NEON lane 压缩，使用 SHA3 Boolean 指令合并适用的异或；各参数通过原有包装组织输入、域分离与输出。

汇编入口：[asm/matrix.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/matrix.S)、[asm/aes.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/aes.S)、[asm/keccak.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/keccak.S)、[asm/sm3x4.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/sm3x4.S)、[asm/sm3.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/sm3.S)、[asm/keccak_sme.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/keccak_sme.S)、[asm/sm3_sme.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/sm3_sme.S)、[asm/matrix_sme.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/matrix_sme.S)。

配置声明的 ISA 要求：`AdvSIMD`、`FEAT_AES`、`FEAT_SHA3`、`FEAT_SME`、`FEAT_SME2`、`SME_I16I32`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Scloudplus-128-AES-packed10<br>Scloudplus-512-AES-packed10 | [aes_asm_support.c](../../../../vendor/ngcc-opt-aarch64/kem-35/aes_asm_support.c)<br>[hash_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-35/hash_asm.c)<br>[hash_sme.c](../../../../vendor/ngcc-opt-aarch64/kem-35/hash_sme.c)<br>[matrix_rowpad_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-35/matrix_rowpad_asm.c)<br>[neon/pack_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-35/neon/pack_neon.c)<br>[neon/sample_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-35/neon/sample_neon.c) |
| Scloudplus-128-SHAKE-packed10<br>Scloudplus-192-SHAKE-packed10<br>Scloudplus-256-SHAKE-packed10<br>Scloudplus-384-SHAKE-packed10<br>Scloudplus-512-SHAKE-packed10 | [asm/keccak_fused.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/keccak_fused.S)<br>[hash_fused.c](../../../../vendor/ngcc-opt-aarch64/kem-35/hash_fused.c)<br>[hash_sme.c](../../../../vendor/ngcc-opt-aarch64/kem-35/hash_sme.c)<br>[matrix_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c)<br>[neon/pack_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-35/neon/pack_neon.c)<br>[neon/sample_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-35/neon/sample_neon.c) |
| Scloudplus-128-SM3-packed10<br>Scloudplus-192-SM3-packed10<br>Scloudplus-256-SM3-packed10<br>Scloudplus-384-SM3-packed10<br>Scloudplus-512-SM3-packed10 | [matrix_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c)<br>[neon/pack_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-35/neon/pack_neon.c)<br>[neon/sample_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-35/neon/sample_neon.c)<br>[sm3_asm_support.c](../../../../vendor/ngcc-opt-aarch64/kem-35/sm3_asm_support.c)<br>[sm3_xof_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-35/sm3_xof_asm.c) |
| Scloudplus-192-AES-packed10<br>Scloudplus-256-AES-packed10<br>Scloudplus-384-AES-packed10 | [aes_asm_support.c](../../../../vendor/ngcc-opt-aarch64/kem-35/aes_asm_support.c)<br>[asm/keccak_fused.S](../../../../vendor/ngcc-opt-aarch64/kem-35/asm/keccak_fused.S)<br>[hash_fused.c](../../../../vendor/ngcc-opt-aarch64/kem-35/hash_fused.c)<br>[hash_sme.c](../../../../vendor/ngcc-opt-aarch64/kem-35/hash_sme.c)<br>[matrix_rowpad_asm.c](../../../../vendor/ngcc-opt-aarch64/kem-35/matrix_rowpad_asm.c)<br>[neon/pack_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-35/neon/pack_neon.c)<br>[neon/sample_neon.c](../../../../vendor/ngcc-opt-aarch64/kem-35/neon/sample_neon.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

## 采用结果与验证范围

下表为采用评估时的同参数配对变化；正值表示耗时降低，负值表示回退。当前采用实现的绝对耗时以最终 CSV 为准，组件收益与完整流程变化分别记录。

| 参数 | 每侧样本数 | 完整流程均值降低 | 完整流程中位数降低 | 采用依据 |
| --- | ---: | ---: | ---: | --- |
| Scloudplus-256-AES-packed10 | 90 | 2.978% | 4.909% | 配对测量 |
| Scloudplus-384-AES-packed10 | 90 | 3.045% | 3.151% | 配对测量 |
| Scloudplus-512-AES-packed10 | 90 | 6.040% | 6.024% | 配对测量 |

AES 行尾初始化的采用记录覆盖 256/384/512，每参数 90 次；此前 128/192 已接入。独立构建、完整作者 KAT、API 与 165 字节 RNG 状态回放、边界、ABI、编译依赖和实际主树验证通过。

完整样本、源码摘要、模块摘要与验证材料保存在工作区外：

- `<cache>/pqforge-arm-optimization/round2-resume/focus-scloud-rowpad-large-gates-r239`
- `<cache>/pqforge-arm-optimization/round2-resume/focus-scloud-rowpad-large-confirm-r238`

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
