# FLIT（kem-15）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-15/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- FLIT 为格基 KEM（Kyber 式 Montgomery NTT，Q=769/3329），decaps 含 F₂[x] 截断/环多项式求逆与乘法解码。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 `auxfunc.c`/`drng.c` 的 `sm3_bit_compress`。
- **RVV NTT**（`ntt_*_rvv.c`）：将 `ntt`/`invntt_tomont` 的蝶形内循环用 RVV e16 宽化 Montgomery（`vwmul`/`vmul`/`vnsra`）与 Barrett freeze 向量化，保留 zetas 表与 Karatsuba basemul。
- **zvbc clmul 解码**（`asm/gf2.S` → `_shared/gf2/clmul.S`，`decode_*_rvv.c`）：`f1u64_mul_ring`/`f1u64_mul_trunc` 的逐位 shift-XOR GF(2) 乘改为字级 `pqf_clmul_acc` 无进位乘累加（schoolbook），环折叠不变。
- 完整 KAT 通过（3 参数）。端到端 FLIT128/256/512 约 1.84/1.54/1.43×，below_target：K3 向量 ~1 op/cycle 对短 lane Montgomery 蝶形收益有限，算法级（SM3 硬件、clmul 解码）收益已落地，如实记录。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-15/asm/sm3.S)、[asm/gf2.S](../../../../vendor/ngcc-opt-rva23/kem-15/asm/gf2.S)。

配置声明的 ISA 要求：`v`、`zvksh`、`zvbc`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| FLIT128_REF | [auxfunc_FLIT128_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/auxfunc_FLIT128_REF_rvv.c)<br>[decode_FLIT128_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/decode_FLIT128_REF_rvv.c)<br>[drng_FLIT128_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/drng_FLIT128_REF_rvv.c)<br>[ntt_FLIT128_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/ntt_FLIT128_REF_rvv.c) |
| FLIT256_REF | [auxfunc_FLIT256_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/auxfunc_FLIT256_REF_rvv.c)<br>[decode_FLIT256_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/decode_FLIT256_REF_rvv.c)<br>[drng_FLIT256_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/drng_FLIT256_REF_rvv.c)<br>[ntt_FLIT256_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/ntt_FLIT256_REF_rvv.c) |
| FLIT512_REF | [auxfunc_FLIT512_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/auxfunc_FLIT512_REF_rvv.c)<br>[decode_FLIT512_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/decode_FLIT512_REF_rvv.c)<br>[drng_FLIT512_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/drng_FLIT512_REF_rvv.c)<br>[ntt_FLIT512_REF_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-15/ntt_FLIT512_REF_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| FLIT128_REF | 1.82× | 15 |
| FLIT256_REF | 1.50× | 15 |
| FLIT512_REF | 1.40× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
