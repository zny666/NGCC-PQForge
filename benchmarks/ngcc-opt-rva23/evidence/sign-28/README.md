# sydo（sign-28）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-28/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- sydo 为基于 AES 的签名。perf：aes_encrypt_words（T-table AES）占 51%，含 AES-128/192/256（128-bit 块）与 Rijndael-192/256（192/256-bit 块）两路。
- **zvkned 硬件 AES**（`asm/aes.S`，复用 sign-21 验证的 vaesz/vaesem/vaesef）：aes_encrypt 在 block_words==4（128-bit 块）时走 pqf_aes_enc_block（round_keys 标准字节序、stride=sizeof(aes_round_key_t)），Rijndael（block_words 6/8）保留 T-table。
- 完整 KAT 通过（6 参数）。AES-128 部分硬件化（aes_encrypt_words 51%→33%），但剩余 33% 为 Rijndael-192/256（zvkned 仅 128-bit 块，T-table 大表 gather 在 K3 慢），端到端约 1.2–1.6× below_target，如实记录。

汇编入口：[asm/aes.S](../../../../vendor/ngcc-opt-rva23/sign-28/asm/aes.S)。

配置声明的 ISA 要求：`v`、`zvkned`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| sydo_160f | [aes_sydo_160f.c](../../../../vendor/ngcc-opt-rva23/sign-28/aes_sydo_160f.c) |
| sydo_160s | [aes_sydo_160s.c](../../../../vendor/ngcc-opt-rva23/sign-28/aes_sydo_160s.c) |
| sydo_256f | [aes_sydo_256f.c](../../../../vendor/ngcc-opt-rva23/sign-28/aes_sydo_256f.c) |
| sydo_256s | [aes_sydo_256s.c](../../../../vendor/ngcc-opt-rva23/sign-28/aes_sydo_256s.c) |
| sydo_512f | [aes_sydo_512f.c](../../../../vendor/ngcc-opt-rva23/sign-28/aes_sydo_512f.c) |
| sydo_512s | [aes_sydo_512s.c](../../../../vendor/ngcc-opt-rva23/sign-28/aes_sydo_512s.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| sydo_160f | 1.57× | 15 |
| sydo_160s | 1.21× | 15 |
| sydo_256f | 1.53× | 15 |
| sydo_256s | 1.19× | 15 |
| sydo_512f | 0.99× | 15 |
| sydo_512s | 1.02× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
