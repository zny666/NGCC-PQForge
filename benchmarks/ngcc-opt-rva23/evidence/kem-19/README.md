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
| Lore-SHAKE-L1 | [auxfunc_Lore-SHAKE-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L1_rvv.c)<br>[basemul_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/basemul_rvv.c)<br>[drng_Lore-SHAKE-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L1_rvv.c)<br>[fips202_lore_shake.c](../../../../vendor/ngcc-opt-rva23/kem-19/fips202_lore_shake.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/poly_rvv.c)<br>[toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c)<br>[keccak19.c](../../../../vendor/ngcc-opt-rva23/kem-19/keccak19.c) |
| Lore-SHAKE-L2 | [auxfunc_Lore-SHAKE-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L2_rvv.c)<br>[basemul_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/basemul_rvv.c)<br>[drng_Lore-SHAKE-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L2_rvv.c)<br>[fips202_lore_shake.c](../../../../vendor/ngcc-opt-rva23/kem-19/fips202_lore_shake.c)<br>[toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c)<br>[keccak19.c](../../../../vendor/ngcc-opt-rva23/kem-19/keccak19.c) |
| Lore-SHAKE-L3 | [auxfunc_Lore-SHAKE-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L3_rvv.c)<br>[basemul_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/basemul_rvv.c)<br>[drng_Lore-SHAKE-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L3_rvv.c)<br>[fips202_lore_shake.c](../../../../vendor/ngcc-opt-rva23/kem-19/fips202_lore_shake.c)<br>[toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c)<br>[keccak19.c](../../../../vendor/ngcc-opt-rva23/kem-19/keccak19.c) |
| Lore-SHAKE-L4 | [auxfunc_Lore-SHAKE-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SHAKE-L4_rvv.c)<br>[drng_Lore-SHAKE-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SHAKE-L4_rvv.c)<br>[fips202_lore_shake.c](../../../../vendor/ngcc-opt-rva23/kem-19/fips202_lore_shake.c)<br>[toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c)<br>[keccak19.c](../../../../vendor/ngcc-opt-rva23/kem-19/keccak19.c) |
| Lore-SM3-L1 | [auxfunc_Lore-SM3-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L1_rvv.c)<br>[basemul_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/basemul_rvv.c)<br>[drng_Lore-SM3-L1_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L1_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/poly_rvv.c)<br>[toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c) |
| Lore-SM3-L2 | [auxfunc_Lore-SM3-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L2_rvv.c)<br>[basemul_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/basemul_rvv.c)<br>[drng_Lore-SM3-L2_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L2_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/poly_rvv.c)<br>[toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c) |
| Lore-SM3-L3 | [auxfunc_Lore-SM3-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L3_rvv.c)<br>[basemul_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/basemul_rvv.c)<br>[drng_Lore-SM3-L3_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L3_rvv.c)<br>[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/poly_rvv.c)<br>[toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c) |
| Lore-SM3-L4 | [auxfunc_Lore-SM3-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/auxfunc_Lore-SM3-L4_rvv.c)<br>[drng_Lore-SM3-L4_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/drng_Lore-SM3-L4_rvv.c)<br>[toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c) |

## 第二轮：Lore-SHAKE 的 Keccak-f1600 常量下标展开

第一轮只接了 SM3，对 **Lore-SHAKE 四个参数完全无效**（1.00–1.02×），因为它们走 SHAKE 而非 SM3。perf 画像显示 `keccak_permute` 占 Lore-SHAKE-L1 运行时的 **53.2%**。

根因不是算法而是编译：参考 `keccak_permute` 在最内层循环里计算 `(x+4)%5`、`(x+1)%5`、`(2*x+3*y)%5`，gcc -O2 不展开这些循环，于是每次取 lane 都要付一次乘-shift 取模。实测 **786 周期/轮**，而常量下标的标量实现约 48 周期/轮。

[gen_keccak19.py](../../../../vendor/ngcc-opt-rva23/kem-19/gen_keccak19.py) 生成 [keccak19.c](../../../../vendor/ngcc-opt-rva23/kem-19/keccak19.c)：把 24 轮全部展开，**每个下标、每个 rho 旋转量、每个轮常量都在生成期折叠**，发射为对 25 字状态的直线代码，gcc 得以寄存器驻留。置换语义仍是标准 Keccak-f1600（theta/rho/pi/chi/iota），RC 与 rho 表取自参考。

微基准：参考 18580 周期/置换 → 优化 1106 周期，**16.80×**（46 周期/轮）。差分 1026 例（1000 组随机 25 字状态、全零、25 个单比特状态）逐位一致。

[fips202_lore_shake.c](../../../../vendor/ngcc-opt-rva23/kem-19/fips202_lore_shake.c) 只把 `keccak_permute` 的函数体换成一次内核调用，吸收/squeeze/填充与全部调用方逐字保留；四个 SHAKE 参数共用同一份 `fips202.c`（md5 一致）。Lore-SM3 四个参数不含 `fips202.c`，不受影响。

**注意**：hash-15 的 `pqf_f1600` 不能复用——Litchi/Laurus 的置换是自定义的 Keccak 变体（先 iota、chi 用代数范式、theta 带 `theta[5][5]` 旋转表），与标准 Keccak-f1600 不同，差分直接不一致。`_shared/keccak/perm4.S` 是标准 Keccak 但为 4 路并行，已实测 0.80–0.90×（K3 向量吞吐 1 op/cycle 抵不过标量 3.75 IPC），故此处走常量下标标量路线。

## 第三轮：Toom-Cook 基例 karatsuba_simple 向量化

接完 SM3 与 Keccak 后，perf 显示 Lore-SHAKE-L3 的 **79.65% 落在 `karatsuba_simple`**——Toom-Cook 4 路的基例乘法。它是 9 个 int16 乘累加，内层 j 循环覆盖 `KARATSUBA_N/4 = LORE_N/16 = 32` 个连续元素，恰好是 VLEN=256 下一个 e16m2 组。

`OVERFLOWING_MUL(X,Y)` 就是 `(int16_t)((int32_t)X*Y)`，即回绕 16 位乘法，`vmul.vx` 逐位一致；累加器的加法同样是 int16 回绕。[gen_toomcook.py](../../../../vendor/ngcc-opt-rva23/kem-19/gen_toomcook.py) 生成 [toomcook_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/toomcook_rvv.c)，**只替换这一个内层循环**：a 侧的和（acc1+acc2、acc1+acc3 等）在 j 上不变，提到循环外；b 侧四个分段与五个派生和用向量加载/相加；9 个乘累加各是一次 load + vmul.vx + vadd + store。

其余部分——评估点、7 次子乘法、含 int64 移位的插值、`poly_mul_acc` 的归约——逐字保留参考。`toomcook.c` 在 8 个参数间逐字节相同，一份胶水覆盖全部。

相对上一轮采用实现的增量：SHAKE-L2 3.38×、L3 3.55×、L4 3.37×，SM3-L2 2.71×、L3 2.96×、L4 2.73×；两个 L1 基本不变（0.99×，其流程由 Keccak/SM3 主导，karatsuba 占比小）。端到端 6/8 参数达标（target），SHAKE-L1 为 pass，SM3-L1 如实记为 below_target。

### 已定位但尚未移植的剩余点

L3 新画像：`karatsuba_simple` 26.1%（其余为四个修正循环与 memset）、`basemul4` 22.8%、Keccak 9.4% + squeeze 7.0%、`ntt` 6.5%。Lore 的 `montgomery_reduce` 是 q=257 / QINV=-255，可用与 kem-11 相同的 9 指令高低半积形式；`barrett_reduce` 是两次 `(t&0xFF)-(t>>8)` 折叠，6 条 e16 指令。`basemul4` 每次只处理 4 个系数，需跨实例向量化（调用方 `poly_mul_ntt` 的实例在内存中连续，步长 4），并用 int32 累加保留参考的 `c[7]` 语义。

## 第四轮：poly_sparse_mul_modt 稀疏乘累加（逐参数采用）

L1 两个参数的新画像里 `poly_sparse_mul_modt` 居首（SHAKE-L1 32.5%、SM3-L1 23.7%）。它对每个非零项做 `c_tmp[degree+j] += a_dense[j]*value`，正是一次连续向量的移位乘累加。

关键观察：参考最后只取 `(c_tmp[j] - c_tmp[N+j]) & (LORE_T-1)`，而 `LORE_T` 为 2 或 4，整除 2^16，所以**回绕 int16 累加与 int32 精确累加的输出逐位相同**，同时把累加器占用与访存减半。该函数受访存而非乘法限制——先做的 int32 扩宽版本（`vwmul` + e32 累加）实测中性。`c_tmp` 与 `coeffs` 都是定型数组，访问天然对齐，无需头尾处理。

[poly_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/poly_rvv.c) 只替换这一个符号，参考 `poly.c` 整体保留（重命名拼入），因此其余函数、CRT 辅助与逐层 `LORE_N`/`LORE_T` 都取自工作区自身的参数目录。

逐参数实测（90 样本/侧，官方 `--qualify`）：SHAKE-L1 **+8.1%**、SM3-L1 **+6.5%**、SM3-L2 +3.4%、SM3-L3 +1.0%，SHAKE-L2/L3/L4 中性（±0.2%），**SM3-L4 -2.3%**。故只在 SHAKE-L1、SM3-L1/L2/L3 四个参数接入，其余保留参考 `poly.c`——不按候选整体采用，避免把负收益计入。

## 第五轮：basemul4 跨实例向量化

第四轮后画像：`basemul4` 22.8%、`karatsuba_simple` 26.1%（其余为修正循环与 memset）、Keccak 9.4% + squeeze 7.0%、`ntt` 6.5%。

`poly_mul_ntt` 调用 `basemul4` 共 128 次（64 轮 × 两半），**实例 m 的系数就在偏移 4*m 处**，四个系数平面按 8 字节跨步，因此实例可直接跨步加载向量化，无需转置。实例 m 的 zeta 是 `zetas[64+m/2]`、奇数 m 取负，先展开成 128 项表，每块连续加载。

[basemul_rvv.c](../../../../vendor/ngcc-opt-rva23/kem-19/basemul_rvv.c)：Montgomery 用与多项式层相同的九指令高低半积对（q=257、QINV=-255），与参考的 int64 表达式及其 int32/int16 截断逐位一致。参考的 `c[7]` 用 int32 累加（任意输入下四个 fqmul 结果之和不保证落在 int16），故对角线用**扩宽加法 `vwadd.wv` 累加到 e32**，只在输出时窄化。

LORE_N=512 的 L1/L2/L3（6 个参数）走 basemul4；**L4 是 N=768/basemul6，保留参考 `poly_mul_ntt`**。

结果：SHAKE-L1 从 pass 升为 **target**，7/8 参数达标。

| 参数 | 第四轮 | 第五轮 |
| --- | ---: | ---: |
| Lore-SHAKE-L1 | 3.09× | 3.65× |
| Lore-SHAKE-L2 | 5.02× | 6.10× |
| Lore-SHAKE-L3 | 5.16× | 6.38× |
| Lore-SM3-L1 | 2.14× | 2.33× |
| Lore-SM3-L2 | 3.98× | 4.56× |
| Lore-SM3-L3 | 4.00× | 4.66× |

L4 两个参数未接入本轮内核，数值变化在测量噪声内。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Lore-SHAKE-L1 | 3.65× | 90 |
| Lore-SHAKE-L2 | 6.10× | 90 |
| Lore-SHAKE-L3 | 6.38× | 90 |
| Lore-SHAKE-L4 | 4.35× | 90 |
| Lore-SM3-L1 | 2.33× | 90 |
| Lore-SM3-L2 | 4.56× | 90 |
| Lore-SM3-L3 | 4.66× | 90 |
| Lore-SM3-L4 | 3.67× | 90 |
本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
