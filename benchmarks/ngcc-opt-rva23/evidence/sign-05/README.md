# Chinith（sign-05）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-05/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Chinith（SM4th/EM）为基于 SM4 的 MPC 签名。perf + 反汇编核实真热点：**bf8_inv_sm4（GF(2^8) 求逆 in^254，11 次比特串行 mul/square）占 ~79%**，经 sm4_norm_inv_from_norm_prover 在签名/验签重建逆值时调用；标准 SM4 轮（zvksed 可覆盖）仅 <2%。
- **GF8 逆 LUT + RVV 寄存器查表**（`asm/sbox.S` pqf_bf8_inv1，`fields_*.c`）：用参考实现预计算 256 项 GF8 逆 LUT，以 RVV vrgather 查表替换比特串行求逆。表/索引/目的统一 e8 m8 且互不重叠、避开 v0。
- 覆盖 8 个 bf8_inv_sm4 参数（sm4th_d3_128* + sm4th_em_d2_128*）；vistrutith 用不同模数 bf8_inv、ublockith 无 bf8_inv，不适用。
- **SM4 S-box 整体查表（`asm/sbox.S` pqf_sm4_sbox4 + `sm4_core_sbox.c`）**：loose 变体的主要热点位于 **SM4_T_non_lin_sub 的代数 S-box**（sm4_compute_sbox = affine(bf8_inv_sm4(affine(x)))，pqf_bf8_inv1 58.9% + sm4_affine_byte 30%）。预计算标准 256 字节 SM4 S-box 表，把 SM4_T_non_lin_sub 的 4 个字节 S-box 用**单次 vrgather**（一次加载表、gather 4 字节）替换 affine+inv+affine（每字节 ~48 op → ~4 op）。记录的 **loose 变体 d3 加速从 2.13× 提高至 9.78×，em 从 2.20× 提高至 12.25×**。tight 变体参考实现已使用 REF_USE_LOOKUP_TABLES 查表，测量约 1.0×。
- SM4 S-box 整体查表的完整流程测量覆盖 128f 的 4 个参数；128s 保留 bf8_inv LUT 的已采用结果，基线单样本约 144 s。
- 完整 KAT 通过（128f 4 参数）。

汇编入口：[asm/sbox.S](../../../../vendor/ngcc-opt-rva23/sign-05/asm/sbox.S)。

配置声明的 ISA 要求：`v`。

这里记录的 KAT 与性能测量用于验证正确性和耗时；本说明未提供目标处理器上的时间侧信道验证记录。

## 第二轮：ublockith 四个参数接入（无进位乘法 + 硬件 SM3）

此前只覆盖 8 个 sm4th 参数。ublockith 的热点完全不同：参考画像（ublockith_d3_256f）显示 **`bf256_mul` 占 59.5%**、Ballet256256EncDataS 14.1%、`sm3_bit_compress` 10.1%、`convert_to_vole` 4.9%、`bf256_mul_64` 2.7%。

`bf256_mul` 是**比特串行**乘法：256 次迭代，每次做 256 位移位、按最高位条件折叠模数、取一位掩码、再做 256 位异或——每次数千条指令。`bf64_mul` 是同样的 64 次迭代形式。

- **标量无进位乘法**（[gen_fields_clmul.py](../../../../vendor/ngcc-opt-rva23/sign-05/gen_fields_clmul.py) → [fields_clmul.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_clmul.c)）：目标机 ISA 同时枚举 **zbc（标量）与 zvbc（向量）**，`clmul`/`clmulh` 已实测可执行且结果正确。GF(2^256)=GF(2)[x]/(x^256+x^10+x^5+x^2+1) 的乘法改为 4×4 个 limbs 的 `clmul`+`clmulh`（32 条指令）加稀疏模约减；GF(2^64) 用 1+1 条。约减利用 x^256 ≡ m(x)：P = L + x^256·H ≡ L + H·m，H·m 写成 H 按模数非零指数 {0,2,5,10} 移位后的异或，其高 10 位 T 再折叠一次 T·m（次数 ≤ 19，落在 limb 0）。`bf256_mul_64` 的积次数 ≤ 318，H·m 次数 ≤ 72，**一次折叠即可**。
- **硬件 SM3**：ublockith 的 auxfunc.c/drng.c 接入 [_shared/sm3/hw_compress.S](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S)（zvksh）。
- `fields.c`、`auxfunc.c`、`drng.c`、Ballet 核在四个 ublockith 参数间逐字节相同，一份胶水覆盖全部；**`prg.c` 逐参数不同**（各自只保留本参数 bavc.c 调用的 wrapper），故逐参数生成。

结果（90 样本/侧，官方 `--qualify`，完整 KAT 4/4）：

| 参数 | 端到端 | 状态 |
| --- | ---: | --- |
| ublockith_d3_256f | 3.31× | pass |
| ublockith_em_d3_256f | 2.99× | pass |
| ublockith_d3_256s | 1.58× | below_target |
| ublockith_em_d3_256s | 1.54× | below_target |

`s` 变体的签名工作量相对域运算更大，故收益低于 `f`，如实记录。

### 实测排除：Ballet 4 路向量化

替换后 Ballet 合计占 56%（EncDataS 43.3% + GenRK 9.5% + coree 3.3%）。Ballet 是 74 轮、四个 64 位字的 **ARX** 结构（无 S-box、无查表），PRG 每批加密 32 个计数器块且轮密钥相同，看起来非常适合 4 路向量化：lane l 放第 l 块的 a/b/c/d，轮密钥标量广播，ROTL64→`vrol`、SWAP64→`vbrev8`（均 zvbb）。

**实测零收益**（103.8 ms vs 99.8 ms，画像中 Ballet 占比 43.27% → 43.29%），已回退。原因是微架构：K3 向量约 1 op/cycle，而标量可达 ~3.75 IPC；ARX 每 lane 的指令数在标量与向量形式下相同，4 路并行只是把 4 份标量工作换成 1 份向量工作，吞吐相当。这与 `_shared/keccak/perm4.S` 早先 0.80–0.90× 的结论同源。**在此核上，向量化的收益来自"每元素指令数下降"（如比特串行→clmul），而非单纯的 lane 并行。**

### 尚未移植

`convert_to_vole` 15.7%、`bf256_mul` 剩余 12.3%（约减与调用开销）、Ballet 56%（见上，判定不划算）、`pqf_sm3_hw_compress` 5.6%。vistrutith 两个参数用 GF(2^512)（模数 x^512+x^8+x^5+x^2+1）与 GF(2^8)，fields.c 与 ublockith 不同，需另写；其 512s 参考单流程约 584 s，测量成本高。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| sm4th_d3_128f_loose | [fields_sm4th_d3_128f_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128f_loose.c)<br>[sm4_core_sbox.c](../../../../vendor/ngcc-opt-rva23/sign-05/sm4_core_sbox.c) |
| sm4th_d3_128f_tight | [fields_sm4th_d3_128f_tight.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128f_tight.c)<br>[sm4_core_sbox.c](../../../../vendor/ngcc-opt-rva23/sign-05/sm4_core_sbox.c) |
| sm4th_d3_128s_loose | [fields_sm4th_d3_128s_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128s_loose.c) |
| sm4th_d3_128s_tight | [fields_sm4th_d3_128s_tight.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128s_tight.c) |
| sm4th_em_d2_128f_loose | [fields_sm4th_em_d2_128f_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128f_loose.c)<br>[sm4_core_sbox.c](../../../../vendor/ngcc-opt-rva23/sign-05/sm4_core_sbox.c) |
| sm4th_em_d2_128f_tight | [fields_sm4th_em_d2_128f_tight.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128f_tight.c)<br>[sm4_core_sbox.c](../../../../vendor/ngcc-opt-rva23/sign-05/sm4_core_sbox.c) |
| sm4th_em_d2_128s_loose | [fields_sm4th_em_d2_128s_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128s_loose.c) |
| sm4th_em_d2_128s_tight | [fields_sm4th_em_d2_128s_tight.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128s_tight.c) |
| ublockith_d3_256f<br>ublockith_d3_256s<br>ublockith_em_d3_256f<br>ublockith_em_d3_256s | [fields_clmul.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_clmul.c)<br>[glue/ublockith_auxfunc.c](../../../../vendor/ngcc-opt-rva23/sign-05/glue/ublockith_auxfunc.c)<br>[glue/ublockith_drng.c](../../../../vendor/ngcc-opt-rva23/sign-05/glue/ublockith_drng.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| ublockith_d3_256f | 3.31× | 90 |
| ublockith_d3_256s | 1.58× | 90 |
| ublockith_em_d3_256f | 2.99× | 90 |
| ublockith_em_d3_256s | 1.54× | 90 |
| sm4th_em_d2_128f_loose | 12.25× | 15 |
| sm4th_d3_128f_loose | 9.78× | 15 |
| sm4th_d3_128f_tight | 1.00× | 15 |
| sm4th_em_d2_128f_tight | 1.01× | 15 |
| sm4th_d3_128s_loose | 2.19× | 15 |
| sm4th_d3_128s_tight | 1.00× | 15 |
| sm4th_em_d2_128s_loose | 2.21× | 15 |
| sm4th_em_d2_128s_tight | 0.95× | 15 |

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
