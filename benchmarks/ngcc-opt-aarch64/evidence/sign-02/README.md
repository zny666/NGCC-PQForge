# BiT（sign-02）优化说明

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| BiT-128 | 1.07x | 90 |
| BiT-256 | 1.03x | 90 |
| BiT-512 | 1.03x | 90 |

本目录说明当前 AArch64 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-02/implementation.json) 定义；单线程性能在 Apple M4 Pro/macOS 上采集。

## 优化方法

128/256 使用八路 int16、512 使用四路 int32 的 NEON NTT；高字 Montgomery 乘法与短层向量化组合，最终缩放融合写回，保留延迟约减和窄化语义。

汇编入口：[asm/butterfly.S](../../../../vendor/ngcc-opt-aarch64/sign-02/asm/butterfly.S)、[asm/butterfly256.S](../../../../vendor/ngcc-opt-aarch64/sign-02/asm/butterfly256.S)、[asm/butterfly512.S](../../../../vendor/ngcc-opt-aarch64/sign-02/asm/butterfly512.S)。

配置声明的 ISA 要求：`AdvSIMD`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换和新增文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| BiT-128 | [BiT-128_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-02/BiT-128_ntt.c) |
| BiT-256 | [BiT-256_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-02/BiT-256_ntt.c) |
| BiT-512 | [BiT-512_ntt.c](../../../../vendor/ngcc-opt-aarch64/sign-02/BiT-512_ntt.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms；cycle 为按假定 4.5 GHz 估算的周期数。

## 采用结果与验证范围

下表为采用评估时的同参数配对变化；正值表示耗时降低，负值表示回退。当前采用实现的绝对耗时以最终 CSV 为准，组件收益与完整流程变化分别记录。

| 参数 | 每侧样本数 | 完整流程均值降低 | 完整流程中位数降低 | 采用依据 |
| --- | ---: | ---: | ---: | --- |
| BiT-128 | 90 | 8.433% | 8.242% | 配对测量 |
| BiT-256 | 90 | 5.680% | 5.323% | 配对测量 |
| BiT-512 | 90 | 5.454% | 7.087% | 配对测量 |

完整作者 KAT、API/RNG、整数或组件模型、页边界、ABI、独立构建与实际主树编译依赖验证通过。采用评估按同进程、同种子交替测量，每侧 90 次（30 组种子各重复三轮）；预热数量保留在完整缓存记录中。

完整样本、源码摘要、模块摘要与验证材料保存在工作区外：

- `<cache>/pqforge-arm-optimization/round2-resume/bit-deep-highword-ntt-r256`

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
