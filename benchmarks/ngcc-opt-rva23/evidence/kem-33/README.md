# QUBE（kem-33）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-33/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- QUBE 为码基 KEM（5 参数 qube-128/192/256/384/512）。perf：gf_carryless_mul（GF8 carry-less 乘）21% + sm3_bit_compress 20.5%。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 auxfunc/drng 的 sm3_bit_compress。
- **GF8 carry-less clmul**（`gf8_*.c`）：gf_carryless_mul 是完整 8×8→16 位 carry-less 乘（c[0..1]），参考用窗口化常数时间 ~30 op；改用标量 zbc `clmul` 一条指令（march 缺 zbc 故 `.insn r 0x33,0x1,0x5` 编码），全 65536 输入差分匹配。
- **gf2x 剩余热点强制内联**（`gf2x_inline.c`）：perf 优化版发现 xor_linear_word 32% + xor_shifted 30%（ring_mul_by_support 的循环移位异或，PARAM_N=41651 大环）为剩余主热点，参考逐字调用 xor_word_mod_xr→xor_linear_word 含分支与调用开销。对三个 static 函数加 `always_inline` 合并展开，qube-256 2.75×→3.17×。该循环移位异或含 mod x^N-1 回绕与尾掩码，scatter 不易 RVV 向量化，clmul schoolbook 对稀疏 support 乘不直接适用，故本轮取内联收益。
- 完整 KAT 通过（5 参数）。端到端约 2.4–3.2×（qube-128/192/256 pass，384/512 below_target）。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-33/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`、`zbc`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| qube-128 | [auxfunc_qube-128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/auxfunc_qube-128_rvv.c)<br>[drng_qube-128_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/drng_qube-128_rvv.c)<br>[gf8_qube-128.c](../../../../vendor/ngcc-opt-rva23/kem-33/gf8_qube-128.c) |
| qube-192 | [auxfunc_qube-192_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/auxfunc_qube-192_rvv.c)<br>[drng_qube-192_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/drng_qube-192_rvv.c)<br>[gf8_qube-192.c](../../../../vendor/ngcc-opt-rva23/kem-33/gf8_qube-192.c) |
| qube-256 | [auxfunc_qube-256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/auxfunc_qube-256_rvv.c)<br>[drng_qube-256_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/drng_qube-256_rvv.c)<br>[gf8_qube-256.c](../../../../vendor/ngcc-opt-rva23/kem-33/gf8_qube-256.c) |
| qube-384 | [auxfunc_qube-384_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/auxfunc_qube-384_rvv.c)<br>[drng_qube-384_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/drng_qube-384_rvv.c)<br>[gf8_qube-384.c](../../../../vendor/ngcc-opt-rva23/kem-33/gf8_qube-384.c) |
| qube-512 | [auxfunc_qube-512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/auxfunc_qube-512_rvv.c)<br>[drng_qube-512_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/drng_qube-512_rvv.c)<br>[gf8_qube-512.c](../../../../vendor/ngcc-opt-rva23/kem-33/gf8_qube-512.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。各参数另替换 [gf2x_inline.c](../../../../vendor/ngcc-opt-rva23/kem-33/gf2x_inline.c)（gf2x 强制内联）。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| qube-256 | 3.17× | 15 |
| qube-192 | 2.85× | 15 |
| qube-128 | 2.57× | 15 |
| qube-384 | 2.39× | 15 |
| qube-512 | 2.37× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
