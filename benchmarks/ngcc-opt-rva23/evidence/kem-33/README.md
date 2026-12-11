# QUBE（kem-33）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-33/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- QUBE 为码基 KEM（5 参数 qube-128/192/256/384/512）。perf：gf_carryless_mul（GF8 carry-less 乘）21% + sm3_bit_compress 20.5%。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 auxfunc/drng 的 sm3_bit_compress。
- **GF8 carry-less clmul**（`gf8_*.c`）：gf_carryless_mul 是完整 8×8→16 位 carry-less 乘（c[0..1]），参考用窗口化常数时间 ~30 op；改用标量 zbc `clmul` 一条指令（march 缺 zbc 故 `.insn r 0x33,0x1,0x5` 编码），全 65536 输入差分匹配。
- **gf2x 剩余热点 RVV 化**（`gf2x_rvv.c` + `pqf_gf2x_rvv.c`）：perf 优化版发现 always_inline 后剩余 ring_mul_by_support 56.84%（循环移位异或 mod x^N-1，N=13109–135851 非字对齐）。RVV 内核 pqf_xor_shifted 用「线性移位 + 折叠」：cyclic_shift(dense,shift) = (dense<<shift) ^ ((dense<<shift)>>N)，先把 dense<<shift 向量写入临时缓冲，再向量折叠 mod x^N-1（tmp[j] ^ tmp[j+N/64]>>N%64 | tmp[j+N/64+1]<<(64-N%64)），e64m8 处理。全 N（13109/41651/135851）300 组随机差分匹配标量。qube-256 3.17→3.68×，384/512 由 below_target 升 pass。
- 完整 KAT 通过（5 参数）。端到端 2.76–3.68×（qube-256 target，余 4 个 pass）。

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

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。各参数另替换 [gf2x_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/gf2x_rvv.c) 并加入 [pqf_gf2x_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-33/pqf_gf2x_rvv.c)（gf2x 循环移位异或 RVV 化）。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| qube-256 | 3.68× | 15 |
| qube-192 | 3.23× | 15 |
| qube-512 | 2.78× | 15 |
| qube-128 | 2.78× | 15 |
| qube-384 | 2.76× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
