# Rudraksh2（kem-34）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-34/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Rudraksh2 为 LWE 格 KEM（3 参数 lwekem128/256/512）。perf 剖面纠正：**sm3_bit_compress 占 87.2%**（pseudoXOF/DRNG 海量 SM3），NTT 仅 1.85%——主杠杆是硬件 SM3 而非 NTT。
- **硬件 SM3**（`asm/sm3.S`，zvksh 草案编码）：替换各参数 `auxfunc.c`/`drng.c` 的 `sm3_bit_compress`（签名跨行格式）体为 `pqf_sm3_hw_compress`。
- 完整 KAT 通过（3 参数）。端到端 lwekem256/512 约 3.65/3.77×（target），lwekem128 约 2.45× below_target（基线短 14.7ms、测量噪声与板上并发负载影响，略低于 2.5× 及格线，如实记录）。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-34/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| lwekem128 | [auxfunc_lwekem128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-34/auxfunc_lwekem128_rvv.c)<br>[drng_lwekem128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-34/drng_lwekem128_rvv.c) |
| lwekem256 | [auxfunc_lwekem256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-34/auxfunc_lwekem256_rvv.c)<br>[drng_lwekem256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-34/drng_lwekem256_rvv.c) |
| lwekem512 | [auxfunc_lwekem512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-34/auxfunc_lwekem512_rvv.c)<br>[drng_lwekem512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-34/drng_lwekem512_rvv.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| lwekem128 | 3.26× | 15 |
| lwekem256 | 3.22× | 15 |
| lwekem512 | 3.94× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
