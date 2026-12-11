# NEV_AKE（kex-07）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kex-07/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- NEV_AKE 为格基认证密钥交换（9 参数，512/1024/2048 × 1409/769/769_C）。perf：sm3_bit_compress 21%。
- **硬件 SM3**（`asm/sm3.S`，zvksh）：替换 auxfunc/drng 的 sm3_bit_compress。
- 完整 KAT 通过（9 参数，complete_protocol 计时）。SM3 硬件化主导，剩余 NTT/多项式。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kex-07/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 第二轮：多项式 Karatsuba 基例向量化

只接硬件 SM3 时收益有限（端到端 1.56–1.90×）。perf 显示替换后 `mont_mul4` 27.3%、`mont_square4` 8.5%、`mont_double_mul4` 2.9%、`ntt` 17.6%、`invntt` 5.6%——多项式层合计约 62%。

`mont_mul4`/`mont_double_mul4`/`mont_square4` 各自对 NTT_DIM 个**互相独立**的 4 系数 Karatsuba 乘积做循环，而系数平面 j 在该循环下标上连续（`a[j*NTT_DIM+i]`），因此实例可直接用单位步长加载向量化，无需转置。

[gen_poly07.py](../../../../vendor/ngcc-opt-rva23/kex-07/gen_poly07.py) 生成 [poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c)，只替换这三个函数体，其余（Toom-Cook 组合、插值、采样、序列化）逐字保留参考。`poly.c`/`ntt.c`/`reduce.h` 在 9 个变体间逐字节相同，`PARAM_Q`/`NTT_DIM` 取自工作区自身的 params.h。

算术保持 SEW=16。参考的 `t[]` 是 int32，但每个值都可证明落在 int16 内：`ntt()` 输出经 barrett 归约，故 |a| ≤ (q-1)/2 且 q ≤ 1409，最大中间量 `t5-t9-t12` ≤ 9q = 12681；乘积由高低半积对形成而不落地。Montgomery 用 `lo=low16(x*y)`、`hi=high16(x*y)`、`m=low16(lo*QINV)`，结果 `hi - high16(m*q) - (lo <u low16(m*q))`，与参考的 `(x*y - m*q)>>16` 及 int16 截断逐位一致，9 条向量指令、内部不切换 SEW。

结果：端到端 1.80–3.06×（此前 1.56–1.90×），4/9 参数 pass，其余如实记为 below_target。

### 已定位但尚未移植

新画像：`ntt` 27.8% + `invntt` 8.2% = 36%，硬件 SM3 19.1% + `sm3_bit` 5.2%，`poly_tobytes` 5.5%，`poly_mont2_inverse` 4.8%。NTT 在 ntt.c 里按 PARAM_Q（641/769/1409/3329）分成四套 `#if` 变体，步长 32/16/8 适合块内连续向量化，步长 4/2/1 需跨块（段加载或跨步加载）才能填满向量组。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| NEV_AKE_1024_1409 | [auxfunc_NEV_AKE_1024_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_1024_1409_rvv.c)<br>[drng_NEV_AKE_1024_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_1024_1409_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| NEV_AKE_1024_769 | [auxfunc_NEV_AKE_1024_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_1024_769_rvv.c)<br>[drng_NEV_AKE_1024_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_1024_769_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| NEV_AKE_1024_769_C | [auxfunc_NEV_AKE_1024_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_1024_769_C_rvv.c)<br>[drng_NEV_AKE_1024_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_1024_769_C_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| NEV_AKE_2048_1409 | [auxfunc_NEV_AKE_2048_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_2048_1409_rvv.c)<br>[drng_NEV_AKE_2048_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_2048_1409_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| NEV_AKE_2048_769 | [auxfunc_NEV_AKE_2048_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_2048_769_rvv.c)<br>[drng_NEV_AKE_2048_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_2048_769_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| NEV_AKE_2048_769_C | [auxfunc_NEV_AKE_2048_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_2048_769_C_rvv.c)<br>[drng_NEV_AKE_2048_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_2048_769_C_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| NEV_AKE_512_1409 | [auxfunc_NEV_AKE_512_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_512_1409_rvv.c)<br>[drng_NEV_AKE_512_1409_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_512_1409_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| NEV_AKE_512_769 | [auxfunc_NEV_AKE_512_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_512_769_rvv.c)<br>[drng_NEV_AKE_512_769_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_512_769_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |
| NEV_AKE_512_769_C | [auxfunc_NEV_AKE_512_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/auxfunc_NEV_AKE_512_769_C_rvv.c)<br>[drng_NEV_AKE_512_769_C_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/drng_NEV_AKE_512_769_C_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kex-07/poly_rvv.c) |

## 性能数据

[最终性能表](../../comparison.csv)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| NEV_AKE_1024_1409 | 2.50× | 90 |
| NEV_AKE_1024_769 | 2.05× | 90 |
| NEV_AKE_1024_769_C | 1.99× | 90 |
| NEV_AKE_2048_1409 | 3.06× | 90 |
| NEV_AKE_2048_769 | 2.65× | 90 |
| NEV_AKE_2048_769_C | 2.56× | 90 |
| NEV_AKE_512_1409 | 2.35× | 90 |
| NEV_AKE_512_769 | 1.88× | 90 |
| NEV_AKE_512_769_C | 1.80× | 90 |

逐参数 complete_protocol 均值收益（相对同平台参考基线）：

| 参数 | complete_protocol 均值提升 | N |
| --- | ---: | ---: |
| NEV_AKE_1024_1409 | 1.66× | 15 |
| NEV_AKE_1024_769 | 1.61× | 15 |
| NEV_AKE_1024_769_C | 1.55× | 15 |
| NEV_AKE_2048_1409 | 1.86× | 15 |
| NEV_AKE_2048_769 | 1.90× | 15 |
| NEV_AKE_2048_769_C | 1.83× | 15 |
| NEV_AKE_512_1409 | 1.85× | 15 |
| NEV_AKE_512_769 | 1.69× | 15 |
| NEV_AKE_512_769_C | 1.59× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
