# CEDRUSɑ（sign-04）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-04/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- CEDRUSɑ 为基于 WOTS 的哈希签名（8 参数 CEDRUSALPHA-160/256/384/512 各 f/s），与 CEDRUS+C（sign-03）同族。密钥生成/签名/验签海量 SM3（WOTS 链、域分离、DRNG）。
- **硬件 SM3**（`asm/sm3.S` → `_shared/sm3/hw_compress.S`，zvksh 草案编码）：复制 sign-03 配方，替换各参数 `auxfunc.c`/`drng.c` 的 `sm3_bit_compress` 体为 `pqf_sm3_hw_compress`。
- 完整 KAT 通过（8 参数）。正式 qualify 确认 8/8 target，SM3 硬件化主导收益。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-04/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| CEDRUSALPHA-160f | [auxfunc_CEDRUSALPHA-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/auxfunc_CEDRUSALPHA-160f_rvv.c)<br>[drng_CEDRUSALPHA-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/drng_CEDRUSALPHA-160f_rvv.c) |
| CEDRUSALPHA-160s | [auxfunc_CEDRUSALPHA-160s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/auxfunc_CEDRUSALPHA-160s_rvv.c)<br>[drng_CEDRUSALPHA-160s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/drng_CEDRUSALPHA-160s_rvv.c) |
| CEDRUSALPHA-256f | [auxfunc_CEDRUSALPHA-256f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/auxfunc_CEDRUSALPHA-256f_rvv.c)<br>[drng_CEDRUSALPHA-256f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/drng_CEDRUSALPHA-256f_rvv.c) |
| CEDRUSALPHA-256s | [auxfunc_CEDRUSALPHA-256s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/auxfunc_CEDRUSALPHA-256s_rvv.c)<br>[drng_CEDRUSALPHA-256s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/drng_CEDRUSALPHA-256s_rvv.c) |
| CEDRUSALPHA-384f | [auxfunc_CEDRUSALPHA-384f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/auxfunc_CEDRUSALPHA-384f_rvv.c)<br>[drng_CEDRUSALPHA-384f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/drng_CEDRUSALPHA-384f_rvv.c) |
| CEDRUSALPHA-384s | [auxfunc_CEDRUSALPHA-384s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/auxfunc_CEDRUSALPHA-384s_rvv.c)<br>[drng_CEDRUSALPHA-384s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/drng_CEDRUSALPHA-384s_rvv.c) |
| CEDRUSALPHA-512f | [auxfunc_CEDRUSALPHA-512f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/auxfunc_CEDRUSALPHA-512f_rvv.c)<br>[drng_CEDRUSALPHA-512f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/drng_CEDRUSALPHA-512f_rvv.c) |
| CEDRUSALPHA-512s | [auxfunc_CEDRUSALPHA-512s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/auxfunc_CEDRUSALPHA-512s_rvv.c)<br>[drng_CEDRUSALPHA-512s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-04/drng_CEDRUSALPHA-512s_rvv.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| CEDRUSALPHA-160f | 3.96× | 15 |
| CEDRUSALPHA-160s | 3.99× | 15 |
| CEDRUSALPHA-256f | 4.16× | 15 |
| CEDRUSALPHA-256s | 4.07× | 15 |
| CEDRUSALPHA-384f | 4.32× | 15 |
| CEDRUSALPHA-384s | 4.25× | 15 |
| CEDRUSALPHA-512f | 4.33× | 15 |
| CEDRUSALPHA-512s | 4.28× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
