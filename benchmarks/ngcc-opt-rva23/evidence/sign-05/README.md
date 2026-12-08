# Chinith（sign-05）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-05/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Chinith（SM4th/EM）为基于 SM4 的 MPC 签名。perf + 反汇编核实真热点：**bf8_inv_sm4（GF(2^8) 求逆 in^254，11 次比特串行 mul/square）占 ~79%**，经 sm4_norm_inv_from_norm_prover 在签名/验签重建逆值时调用；标准 SM4 轮（zvksed 可覆盖）仅 <2%。
- **GF8 逆 LUT + 常数时间 vrgather**（`asm/sbox.S` pqf_bf8_inv1，`fields_*.c`）：用参考实现预计算 256 项 GF8 逆 LUT，以 RVV vrgather 查表替换比特串行求逆。vrgather 执行时间与索引无关，故秘密索引查表常数时间（标量查表会经 cache 泄露）。表/索引/目的统一 e8 m8 且互不重叠、避开 v0（K3 vrgather EMUL 须一致 quirk）。
- 覆盖 8 个 bf8_inv_sm4 参数（sm4th_d3_128* + sm4th_em_d2_128*）；vistrutith 用不同模数 bf8_inv、ublockith 无 bf8_inv，不适用。
- **SM4 S-box 整体查表（本轮关键，`asm/sbox.S` pqf_sm4_sbox4 + `sm4_core_sbox.c`）**：perf 优化版发现 loose 变体真热点是 **SM4_T_non_lin_sub 的代数 S-box**（sm4_compute_sbox = affine(bf8_inv_sm4(affine(x)))，pqf_bf8_inv1 58.9% + sm4_affine_byte 30%），而非 witness prover 的逆值重建。预计算标准 256 字节 SM4 S-box 表，把 SM4_T_non_lin_sub 的 4 个字节 S-box 用**单次 vrgather**（一次加载表、gather 4 字节）替换 affine+inv+affine（每字节 ~48 op → ~4 op）。vrgather 索引无关时间故常数时间。**loose 变体 d3 2.13→9.78×、em 2.20→12.25×（target）**。tight 变体参考本已 REF_USE_LOOKUP_TABLES 查表，~1.0× 无收益。
- 128s 变体基线单样本 ~144 s（qualify 不现实），本轮仅纳入 128f 4 参数；128s 保留前轮 bf8_inv LUT 结果。
- 完整 KAT 通过（128f 4 参数）。

汇编入口：[asm/sbox.S](../../../../vendor/ngcc-opt-rva23/sign-05/asm/sbox.S)。

配置声明的 ISA 要求：`v`。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| sm4th_d3_128f_loose | [fields_sm4th_d3_128f_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128f_loose.c) |
| sm4th_d3_128f_tight | [fields_sm4th_d3_128f_tight.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128f_tight.c) |
| sm4th_d3_128s_loose | [fields_sm4th_d3_128s_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128s_loose.c) |
| sm4th_d3_128s_tight | [fields_sm4th_d3_128s_tight.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128s_tight.c) |
| sm4th_em_d2_128f_loose | [fields_sm4th_em_d2_128f_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128f_loose.c) |
| sm4th_em_d2_128f_tight | [fields_sm4th_em_d2_128f_tight.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128f_tight.c) |
| sm4th_em_d2_128s_loose | [fields_sm4th_em_d2_128s_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128s_loose.c) |
| sm4th_em_d2_128s_tight | [fields_sm4th_em_d2_128s_tight.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128s_tight.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| sm4th_em_d2_128f_loose | 12.25× | 15 |
| sm4th_d3_128f_loose | 9.78× | 15 |
| sm4th_d3_128f_tight | 1.00× | 15 |
| sm4th_em_d2_128f_tight | 1.01× | 15 |
| sm4th_d3_128s_loose | 2.19× | 15 |
| sm4th_d3_128s_tight | 1.00× | 15 |
| sm4th_em_d2_128s_loose | 2.21× | 15 |
| sm4th_em_d2_128s_tight | 0.95× | 15 |

验证口径与测量条件见[性能入口说明](../../README.md)。本页依据当前接入源码说明方法；单独的完整 API/KAT 验证结论以对应缓存记录为准。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
