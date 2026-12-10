# DOVE（sign-09）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-09/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- DOVE 为 UOV 型多变量签名，核心是 GF(256)（AES 域 0x11b）矩阵运算。perf 剖面（dove_classic_128 参考）：**_gf256v_madd_u32 82.6%**（gf256mat_prod_ref 的乘累加）+ sm3_bit_compress 10.5%。
- **GF(256) 向量乘累加 RVV 化**（`asm/gf256.S` `pqf_gf256v_madd`/`pqf_gf256v_mul_scalar`）：参考 `gf256v_mul_u32` 是 4 字节 SWAR（uint32 内 8 次移位-约减）。改为 e8 m4（vl 至 128）宽向量，8 次 xtime 迭代用掩码法（`vand`/`vsra`/`vxor`，无 `vmul`）。**关键**：e8 `vsll` 按字节独立移位天然丢弃 bit7，省去参考 SWAR 必需的“清 MSB”步骤（跨字节移位才需要），缩短依赖链——单项使端到端由 ~2.49× 升至 ~2.7×。
- **宏路由**：参考 `blas.h` 以 `#define gf256v_madd _gf256v_madd_u32` 把调用直接绑定到 SWAR 内联（绕过 gf256.c 包装）。在 `blas_matrix_ref_rvv.c` 包含后 `#undef` 并重定义 `gf256v_madd`/`gf256v_mul_scalar` 宏指向 RVV 内核，覆盖 gf256mat_prod_ref/高斯消元的全部乘累加。
- **硬件 SM3**（`asm/sm3.S` 共享 zvksh 内核 + `auxfunc_rvv.c`/`drng_rvv.c`）：替换 sm3_bit_compress，约 10% 收益。
- 完整 KAT 通过（classic/pkc_skc 各参数），GF(256) 内核 3000 组随机行差分匹配参考。dove_classic_512/pkc_skc_512 源码已接入（同内核），基线 keygen ~53 s/样本，qualify 不现实，本轮未纳入测量。

汇编入口：[asm/gf256.S](../../../../vendor/ngcc-opt-rva23/sign-09/asm/gf256.S) · [asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-09/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。classic 与 pkc_skc 共用同一组替换文件。

| 参数 | 接入源码 |
| --- | --- |
| dove_classic_128<br>dove_classic_256<br>dove_classic_512<br>dove_pkc_skc_128<br>dove_pkc_skc_256<br>dove_pkc_skc_512 | [auxfunc_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-09/auxfunc_rvv.c)<br>[blas_matrix_ref_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-09/blas_matrix_ref_rvv.c)<br>[drng_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-09/drng_rvv.c)<br>[gf256_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-09/gf256_rvv.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| dove_classic_128 | 2.71× | 15 |
| dove_classic_256 | 5.15× | 15 |
| dove_classic_512 | 6.10× | 15 |
| dove_pkc_skc_128 | 2.77× | 15 |
| dove_pkc_skc_256 | 5.19× | 15 |
| dove_pkc_skc_512 | 6.13× | 15 |
验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。

## 覆盖扩展

本轮把配置早已声明、但从未发布的 `dove_classic_512` 与 `dove_pkc_skc_512` 纳入测量与发布（+2 模块）。两者收益最高：**6.10× / 6.13×，均为 `target`**；完整 KAT 6/6 通过。至此 DOVE 的 6 个参数全部发布，端到端 2.71–6.13×。
