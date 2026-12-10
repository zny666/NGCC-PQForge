# Lore（kem-19）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/kem-19/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Lore 为格基 KEM，提供 SHAKE 与 SM3 两种对称变体。DRNG 一律使用 SM3。
- **硬件 SM3 落地**（`asm/sm3.S`，zvksh）：替换各参数 `auxfunc.c`/`drng.c` 的 `sm3_bit_compress` 体为 `pqf_sm3_hw_compress`，覆盖 Lore-SHAKE-L1..L4 与 Lore-SM3-L1..L4 共 8 参数。
- 完整 KAT 通过（8 参数）。SM3 变体收益明显（Lore-SM3-L1 约 2.01×，L2/L3/L4 约 1.35–1.44×）；SHAKE 变体 SM3 仅占 DRNG 极小部分，约 1.0×。全部 below_target，如实记录。

汇编入口：[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/kem-19/asm/sm3.S)。

配置声明的 ISA 要求：`v`、`zvksh`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| Lore-SHAKE-L1 | [auxfunc_Lore-SHAKE-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L1_rvv.c)<br>[drng_Lore-SHAKE-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L1_rvv.c)<br>[fips202_lore_shake.c](../../../../vendor/ngcc-opt-rva23/kem-19/fips202_lore_shake.c) + [keccak19.c](../../../../vendor/ngcc-opt-rva23/kem-19/keccak19.c) |
| Lore-SHAKE-L2 | [auxfunc_Lore-SHAKE-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L2_rvv.c)<br>[drng_Lore-SHAKE-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L2_rvv.c)<br>[fips202_lore_shake.c](../../../../vendor/ngcc-opt-rva23/kem-19/fips202_lore_shake.c) + [keccak19.c](../../../../vendor/ngcc-opt-rva23/kem-19/keccak19.c) |
| Lore-SHAKE-L3 | [auxfunc_Lore-SHAKE-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L3_rvv.c)<br>[drng_Lore-SHAKE-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L3_rvv.c)<br>[fips202_lore_shake.c](../../../../vendor/ngcc-opt-rva23/kem-19/fips202_lore_shake.c) + [keccak19.c](../../../../vendor/ngcc-opt-rva23/kem-19/keccak19.c) |
| Lore-SHAKE-L4 | [auxfunc_Lore-SHAKE-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L4_rvv.c)<br>[drng_Lore-SHAKE-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L4_rvv.c)<br>[fips202_lore_shake.c](../../../../vendor/ngcc-opt-rva23/kem-19/fips202_lore_shake.c) + [keccak19.c](../../../../vendor/ngcc-opt-rva23/kem-19/keccak19.c) |
| Lore-SM3-L1 | [auxfunc_Lore-SM3-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L1_rvv.c)<br>[drng_Lore-SM3-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L1_rvv.c) |
| Lore-SM3-L2 | [auxfunc_Lore-SM3-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L2_rvv.c)<br>[drng_Lore-SM3-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L2_rvv.c) |
| Lore-SM3-L3 | [auxfunc_Lore-SM3-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L3_rvv.c)<br>[drng_Lore-SM3-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L3_rvv.c) |
| Lore-SM3-L4 | [auxfunc_Lore-SM3-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L4_rvv.c)<br>[drng_Lore-SM3-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L4_rvv.c) |

## 第二轮：Lore-SHAKE 的 Keccak-f1600 常量下标展开

第一轮只接了 SM3，对 **Lore-SHAKE 四个参数完全无效**（1.00–1.02×），因为它们走 SHAKE 而非 SM3。perf 画像显示 `keccak_permute` 占 Lore-SHAKE-L1 运行时的 **53.2%**。

根因不是算法而是编译：参考 `keccak_permute` 在最内层循环里计算 `(x+4)%5`、`(x+1)%5`、`(2*x+3*y)%5`，gcc -O2 不展开这些循环，于是每次取 lane 都要付一次乘-shift 取模。实测 **786 周期/轮**，而常量下标的标量实现约 48 周期/轮。

[gen_keccak19.py](../../../../vendor/ngcc-opt-rva23/kem-19/gen_keccak19.py) 生成 [keccak19.c](../../../../vendor/ngcc-opt-rva23/kem-19/keccak19.c)：把 24 轮全部展开，**每个下标、每个 rho 旋转量、每个轮常量都在生成期折叠**，发射为对 25 字状态的直线代码，gcc 得以寄存器驻留。置换语义仍是标准 Keccak-f1600（theta/rho/pi/chi/iota），RC 与 rho 表取自参考。

微基准：参考 18580 周期/置换 → 优化 1106 周期，**16.80×**（46 周期/轮）。差分 1026 例（1000 组随机 25 字状态、全零、25 个单比特状态）逐位一致。

[fips202_lore_shake.c](../../../../vendor/ngcc-opt-rva23/kem-19/fips202_lore_shake.c) 只把 `keccak_permute` 的函数体换成一次内核调用，吸收/squeeze/填充与全部调用方逐字保留；四个 SHAKE 参数共用同一份 `fips202.c`（md5 一致）。Lore-SM3 四个参数不含 `fips202.c`，不受影响。

**注意**：hash-15 的 `pqf_f1600` 不能复用——Litchi/Laurus 的置换是自定义的 Keccak 变体（先 iota、chi 用代数范式、theta 带 `theta[5][5]` 旋转表），与标准 Keccak-f1600 不同，差分直接不一致。`_shared/keccak/perm4.S` 是标准 Keccak 但为 4 路并行，已实测 0.80–0.90×（K3 向量吞吐 1 op/cycle 抵不过标量 3.75 IPC），故此处走常量下标标量路线。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Lore-SHAKE-L1 | 2.86× | 90 |
| Lore-SHAKE-L2 | 1.48× | 90 |
| Lore-SHAKE-L3 | 1.46× | 90 |
| Lore-SHAKE-L4 | 1.29× | 90 |
| Lore-SM3-L1 | 2.03× | 90 |
| Lore-SM3-L2 | 1.44× | 90 |
| Lore-SM3-L3 | 1.35× | 90 |
| Lore-SM3-L4 | 1.37× | 90 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
