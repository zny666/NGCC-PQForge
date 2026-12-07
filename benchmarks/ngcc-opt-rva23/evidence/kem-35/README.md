# Scloud+（kem-35）RVA23 优化说明

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-35/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- **AES 家族**：zvkned 硬件 AES-128 CTR（`_shared/aes/hw_ctr.S`，`vaesz.vs/vaesem.vs/vaesef.vs`，8 块/迭代）+ RVV uint16 矩阵内核。FIPS-197 探针 + 300 次随机 CTR 差分一致。早期"zvkned SIGILL"为 `vrgather vd==vs2` 重叠误诊，批准编码实际可用。**无 zvkned 主机回退**：`_shared/aes/aes_word.c` 字表版（曾确认 3.571–4.305×，完整归档保留）。
- **SM3 家族**：8 路软件压缩（counter 批处理）+ 共享硬件 SM3 DRNG。SM3-192 距 2.5× 差 0.24%（两板一致），改进方向：sa 内核双行批处理（mbar=12 时摊薄 C 行 load/store）。
- **SHAKE 家族**：字访问 load64/store64 + 字级 absorb/squeeze 特化（33,712 次差分一致）+ RVV 矩阵 + 硬件 SM3 DRNG，1.077–1.352×。Keccak-f1600 4 路 RVV 内核已实现并差分验证（`_shared/keccak/`），但实测 0.90×：K3 向量单元 1 op/cycle，而标量核跑 XKCP 达 ~3.75 IPC（-O3 无改善），状态并行向量化理论上限仅 ~1.2×；置换占 44.6% 耗时不可压缩，Amdahl 上限 ~1.8×，如实记录 below_target。
- K3 quirks（草案编码、vnsrl 编码 bug、vnclip 偶数寄存器/vtype 语义、march 厂商默认、向量吞吐）见 `docs/rva23-optimization.md`。

汇编入口：[asm/matrix.S](../../../../vendor/ngcc-opt-rva23/kem-35/asm/matrix.S)、[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-35/asm/sm3.S)、[asm/aes_hw.S](../../../../vendor/ngcc-opt-rva23/kem-35/asm/aes_hw.S)。

配置声明的 ISA 要求：`v`、`zvbb`、`zvkned`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Scloudplus-128-AES-packed10<br>Scloudplus-192-AES-packed10<br>Scloudplus-256-AES-packed10<br>Scloudplus-384-AES-packed10<br>Scloudplus-512-AES-packed10 | [aes_hw.c](../../../../vendor/ngcc-opt-rva23/kem-35/aes_hw.c)<br>[drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-35/drng_rvv.c)<br>[matrix_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-35/matrix_rvv.c) |
| Scloudplus-128-SHAKE-packed10<br>Scloudplus-192-SHAKE-packed10<br>Scloudplus-256-SHAKE-packed10<br>Scloudplus-384-SHAKE-packed10<br>Scloudplus-512-SHAKE-packed10 | [drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-35/drng_rvv.c)<br>[hash_shake_fast.c](../../../../vendor/ngcc-opt-rva23/kem-35/hash_shake_fast.c)<br>[matrix_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-35/matrix_rvv.c) |
| Scloudplus-128-SM3-packed10<br>Scloudplus-192-SM3-packed10<br>Scloudplus-256-SM3-packed10<br>Scloudplus-384-SM3-packed10<br>Scloudplus-512-SM3-packed10 | [drng_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-35/drng_rvv.c)<br>[matrix_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-35/matrix_rvv.c)<br>[sm3_xof_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-35/sm3_xof_rvv.c) |

## 性能数据

[最终性能表](../../COMPARISON.md)与[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Scloudplus-128-AES-packed10 | 13.13× | 90 |
| Scloudplus-128-SHAKE-packed10 | 1.35× | 90 |
| Scloudplus-128-SM3-packed10 | 2.99× | 90 |
| Scloudplus-192-AES-packed10 | 9.83× | 90 |
| Scloudplus-192-SHAKE-packed10 | 1.22× | 90 |
| Scloudplus-192-SM3-packed10 | 2.58× | 90 |
| Scloudplus-256-AES-packed10 | 9.90× | 90 |
| Scloudplus-256-SHAKE-packed10 | 1.14× | 90 |
| Scloudplus-256-SM3-packed10 | 2.81× | 90 |
| Scloudplus-384-AES-packed10 | 8.47× | 90 |
| Scloudplus-384-SHAKE-packed10 | 1.09× | 90 |
| Scloudplus-384-SM3-packed10 | 2.59× | 90 |
| Scloudplus-512-AES-packed10 | 8.27× | 90 |
| Scloudplus-512-SHAKE-packed10 | 1.07× | 90 |
| Scloudplus-512-SM3-packed10 | 2.66× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
