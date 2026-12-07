# CEDRUS+C（sign-03）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-03/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- CEDRUS+C 为基于 WOTS 的哈希签名，8 个参数（160/256/384/512 各 f/s 变体）。密钥生成、签名、验签大量调用 SM3（WOTS 链、域分离、DRNG）。
- **硬件 SM3 落地**（`asm/sm3.S` → `_shared/sm3/hw_compress.S`，zvksh `vsm3me`/`vsm3c`）：将各参数 `auxfunc.c`/`drng.c` 的软件 `sm3_bit_compress` 体替换为 `pqf_sm3_hw_compress(dgst, msg, blocks)`，保留原有包装组织输入/域分离/输出。
- 完整 KAT 通过（8 参数）。端到端实测 160f/160s/256f/256s/384f/384s/512f/512s 约 3.99–4.51×（8/8 target ≥3.5×），SM3 硬件化主导收益。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-03/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| CEDRUSC-160f | [auxfunc_CEDRUSC-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/auxfunc_CEDRUSC-160f_rvv.c)<br>[drng_CEDRUSC-160f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/drng_CEDRUSC-160f_rvv.c) |
| CEDRUSC-160s | [auxfunc_CEDRUSC-160s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/auxfunc_CEDRUSC-160s_rvv.c)<br>[drng_CEDRUSC-160s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/drng_CEDRUSC-160s_rvv.c) |
| CEDRUSC-256f | [auxfunc_CEDRUSC-256f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/auxfunc_CEDRUSC-256f_rvv.c)<br>[drng_CEDRUSC-256f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/drng_CEDRUSC-256f_rvv.c) |
| CEDRUSC-256s | [auxfunc_CEDRUSC-256s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/auxfunc_CEDRUSC-256s_rvv.c)<br>[drng_CEDRUSC-256s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/drng_CEDRUSC-256s_rvv.c) |
| CEDRUSC-384f | [auxfunc_CEDRUSC-384f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/auxfunc_CEDRUSC-384f_rvv.c)<br>[drng_CEDRUSC-384f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/drng_CEDRUSC-384f_rvv.c) |
| CEDRUSC-384s | [auxfunc_CEDRUSC-384s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/auxfunc_CEDRUSC-384s_rvv.c)<br>[drng_CEDRUSC-384s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/drng_CEDRUSC-384s_rvv.c) |
| CEDRUSC-512f | [auxfunc_CEDRUSC-512f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/auxfunc_CEDRUSC-512f_rvv.c)<br>[drng_CEDRUSC-512f_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/drng_CEDRUSC-512f_rvv.c) |
| CEDRUSC-512s | [auxfunc_CEDRUSC-512s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/auxfunc_CEDRUSC-512s_rvv.c)<br>[drng_CEDRUSC-512s_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-03/drng_CEDRUSC-512s_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| CEDRUSC-160f | 4.15× | 15 |
| CEDRUSC-160s | 3.96× | 15 |
| CEDRUSC-256f | 4.38× | 15 |
| CEDRUSC-256s | 4.30× | 15 |
| CEDRUSC-384f | 4.41× | 15 |
| CEDRUSC-384s | 4.49× | 15 |
| CEDRUSC-512f | 4.33× | 15 |
| CEDRUSC-512s | 4.38× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
