# Chinith（sign-05）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-05/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

- Chinith（SM4th/EM）为基于 SM4 的 MPC 签名。perf + 反汇编核实真热点：**bf8_inv_sm4（GF(2^8) 求逆 in^254，11 次比特串行 mul/square）占 ~79%**，经 sm4_norm_inv_from_norm_prover 在签名/验签重建逆值时调用；标准 SM4 轮（zvksed 可覆盖）仅 <2%。
- **GF8 逆 LUT + RVV 寄存器查表**（`asm/sbox.S` pqf_bf8_inv1，`fields_*.c`）：用参考实现预计算 256 项 GF8 逆 LUT，以 RVV vrgather 查表替换比特串行求逆。表/索引/目的统一 e8 m8 且互不重叠、避开 v0。
- 覆盖 8 个 bf8_inv_sm4 参数（sm4th_d3_128* + sm4th_em_d2_128*）；vistrutith 用不同模数 bf8_inv、ublockith 无 bf8_inv，该路径不适用（vistrutith 另由第三轮的 GF(2^512) clmul 覆盖）。
- **SM4 S-box 整体查表（`asm/sbox.S` pqf_sm4_sbox4 + `sm4_core_sbox.c`）**：loose 变体的主要热点位于 **SM4_T_non_lin_sub 的代数 S-box**（sm4_compute_sbox = affine(bf8_inv_sm4(affine(x)))，pqf_bf8_inv1 58.9% + sm4_affine_byte 30%）。预计算标准 256 字节 SM4 S-box 表，把 SM4_T_non_lin_sub 的 4 个字节 S-box 用**单次 vrgather**（一次加载表、gather 4 字节）替换 affine+inv+affine（每字节 ~48 op → ~4 op）。相对已核验参考基线，**loose 变体 d3 从 2.13× 提高至 3.26×，em 从 2.20× 提高至 12.26×**。tight 变体的参考实现本身已走查表路径，S-box 替换无收益（见下"基线口径更正"）。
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

`convert_to_vole` 15.7%、`bf256_mul` 剩余 12.3%（约减与调用开销）、Ballet 56%（见上，判定不划算）、`pqf_sm3_hw_compress` 5.6%。**vistrutith 两个参数已在第三轮接入**（见上），旧记录「需另写、512s 参考单流程约 584 s」已过期：实测参考流程 512f 48.9 s、512s 389.7 s，用 3×1 门槛即可确认。

## 第三轮：vistrutith 两个参数接入（GF(2^512) 无进位乘法）

vistrutith 的 `bf512_mul` 是 **512 轮比特串行**，每轮做 8 字移位、按最高位条件折叠模数、8 字掩码与 8 字异或——约 12800 条指令一次乘法；`bf512_mul_64`/`bf64_mul`/`bf8_mul` 同构（64/64/8 轮）。

[gen_fields_vistrutith.py](../../../../vendor/ngcc-opt-rva23/sign-05/gen_fields_vistrutith.py) 生成 [fields_vistrutith_d3_512f.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_vistrutith_d3_512f.c) 与 [fields_vistrutith_d3_512s.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_vistrutith_d3_512s.c)：

- `bf512_mul`：8×8 limb `clmul`+`clmulh` 教科书乘（128 条指令）+ **两次字级折叠**。模数 x^512+x^8+x^5+x^2+1，抽头 {0,2,5,8}；H 次数 ≤510 故 H·m 达 518，第二次折叠的高位 ≤7 比特且 7+8<512，必然清零。
- `bf512_mul_64`：积次数 ≤574，H 次数 ≤62、H·m ≤70，**一次折叠**即可。
- `bf64_mul`/`bf8_mul`：复用 ublockith 已验证的两折叠式（顶 4 / 顶 3 比特）。
- `bf512_mul_bit` 与 `bf512_sq_bit*` 的异或网络本已最优，逐字保留。

两参数的参考 fields.c **仅注释里的参数名不同**，生成器各出一份保留各自注释。`auxfunc.c`/`drng.c` 与 ublockith **逐字节相同**，直接复用 [glue/ublockith_auxfunc.c](../../../../vendor/ngcc-opt-rva23/sign-05/glue/ublockith_auxfunc.c) 与 [glue/ublockith_drng.c](../../../../vendor/ngcc-opt-rva23/sign-05/glue/ublockith_drng.c)（硬件 SM3）。

差分验证 **150016 例全匹配**（30000 组随机 × 5 个函数 + 全零/全一/单比特/最高位边界 × 64 个乘数）。完整 KAT 2/2 通过。`--qualify --samples 3 --batches 1 --workers 1 --cpu 2`：

### 第三轮补充：AES 轮硬件化（zvkned），1.90× → 41.17×

clmul 化后重新剖面，发现 `bf512_mul` 已降到 **0.17%**，而 `aes_sub_bytes` 42.25% + `aes_mix_columns` 11.04% + `aes_shift_rows` 3.12% = **56.4%**，另有 `vistrutah_gf8_square_x8` 23.48% 与 `bf8_mul` 16.14%。

**关键判断：那 39.6% 的“GF(2^8) 热点”不是独立目标。** 调用链核实：`vistrutah_gf8_square_x8` 与 `vistrutah_gf8_mul_x8` 只被 `vistrutah_sbox_x8` 调用，而 `sbox_x8` 只被 `aes_sub_bytes` 调用；`bf8_mul` 的调用绝大多数在 `aes_mix_columns` 内（每轮 8 次，乘 0x02/0x03）。所以它们全是**软件 AES 轮的内部实现**。

参考 `aes_round` = SubBytes+ShiftRows+MixColumns+AddRoundKey（16 字节状态），**精确等于 `vaesem.vs` 一条指令**；`aes_final_round` 等于 `vaesef.vs`。S-box 是标准 AES（仿射常量 `0x63`，域 x^8+x^4+x^3+x+1），参考用 bitsliced 代数求逆链（x^254，每 uint64 并行 8 字节）。

[gen_vistrutah.py](../../../../vendor/ngcc-opt-rva23/sign-05/gen_vistrutah.py) 拼接 `vistrutah.c`（560→547 行，diff 仅两个函数体加声明），调用 [asm/vistrutah_aes.S](../../../../vendor/ngcc-opt-rva23/sign-05/asm/vistrutah_aes.S)。差分 **100008 例全匹配**，完整 KAT 通过。

| 参数 | 端到端 | 状态 |
| --- | ---: | --- |
| vistrutith_d3_512f | 41.17× | target |
| vistrutith_d3_512s | 39.63× | target |

**Karatsuba 被否决**：`bf512_mul` 仅占 0.17%，Amdahl 上限 1.0017×；且指令核算显示 RISC-V 上 Karatsuba 反而更贵——ARM `vmull_p64` 一条出 128 位，RISC-V 需 `clmul`+`clmulh` 两条，27 次基乘的 Karatsuba 加分裂/合并 XOR 约 298 op，高于 8×8 教科书约 272 op。**基乘越便宜，Karatsuba 的 XOR 开销越不划算。**

512s 的基线样本复用先前同一次确认运行（参考模块 sha256 逐字节一致，已核验），仅重测优化侧 3 样本；KAT 为本次新 overlay 重新跑过并 PASS。512s 参考单流程 389.7 s，故用 3×1 门槛。

## 参数与接入源码

逐参数覆盖直接选择对应 recipe；下表列出实际替换文件，相同文件组合合并展示。包含路径与编译宏见配置。

| 参数 | 接入源码 |
| --- | --- |
| sm4th_d3_128f_loose | [fields_sm4th_d3_128f_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128f_loose.c)<br>[sm4_core_sbox.c](../../../../vendor/ngcc-opt-rva23/sign-05/sm4_core_sbox.c) |
| sm4th_d3_128s_loose | [fields_sm4th_d3_128s_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128s_loose.c) |
| sm4th_d3_128s_tight | [fields_sm4th_d3_128s_tight.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_d3_128s_tight.c) |
| sm4th_em_d2_128f_loose | [fields_sm4th_em_d2_128f_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128f_loose.c)<br>[sm4_core_sbox.c](../../../../vendor/ngcc-opt-rva23/sign-05/sm4_core_sbox.c) |
| sm4th_em_d2_128f_tight | [fields_sm4th_em_d2_128f_tight.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128f_tight.c)<br>[sm4_core_sbox.c](../../../../vendor/ngcc-opt-rva23/sign-05/sm4_core_sbox.c) |
| sm4th_em_d2_128s_loose | [fields_sm4th_em_d2_128s_loose.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_sm4th_em_d2_128s_loose.c) |
| ublockith_d3_256f<br>ublockith_d3_256s<br>ublockith_em_d3_256f<br>ublockith_em_d3_256s | [fields_clmul.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_clmul.c)<br>[glue/ublockith_auxfunc.c](../../../../vendor/ngcc-opt-rva23/sign-05/glue/ublockith_auxfunc.c)<br>[glue/ublockith_drng.c](../../../../vendor/ngcc-opt-rva23/sign-05/glue/ublockith_drng.c) |
| vistrutith_d3_512f<br>vistrutith_d3_512s | [fields_vistrutith_d3_512f.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_vistrutith_d3_512f.c) · [fields_vistrutith_d3_512s.c](../../../../vendor/ngcc-opt-rva23/sign-05/fields_vistrutith_d3_512s.c) · [vistrutah_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-05/vistrutah_rvv.c)<br>[glue/ublockith_auxfunc.c](../../../../vendor/ngcc-opt-rva23/sign-05/glue/ublockith_auxfunc.c) · [glue/ublockith_drng.c](../../../../vendor/ngcc-opt-rva23/sign-05/glue/ublockith_drng.c) |

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。


逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| ublockith_d3_256f | 3.31× | 90 |
| ublockith_d3_256s | 1.58× | 90 |
| ublockith_em_d3_256f | 2.99× | 90 |
| ublockith_em_d3_256s | 1.55× | 90 |
| sm4th_em_d2_128f_loose | 12.26× | 15 |
| sm4th_d3_128f_loose | 3.26× | 15 |
| sm4th_em_d2_128f_tight | 1.00× | 15 |
| sm4th_d3_128s_loose | 2.19× | 15 |
| sm4th_d3_128s_tight | 1.00× | 15 |
| sm4th_em_d2_128s_loose | 2.21× | 15 |
| vistrutith_d3_512f | 41.17× | 3 |
| vistrutith_d3_512s | 39.63× | 3 |

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。

## 基线口径更正与排除

`sm4th_d3_128f_loose/tight` 的 S-box 轮确认运行（缓存 `sign-05-qualify2`）所用基线模块**与已核验参考不符**：该轮基线 loose 14057.3 ms、tight 5068.9 ms，而参考表与 212 上的重建参考实测均为 loose 4678 ms、tight 1690 ms，**恰好慢 3.00×**；同轮 `sm4th_em_d2_128f` 的基线则与参考表完全吻合（3248.2 vs 3249.6 ms、99.4 vs 99.1 ms）。因此该页旧记录的 d3 loose **9.78×**、d3 tight **1.00×** 是相对错误基线算出的，现按已核验参考更正为 **3.26×** 与 **0.33×**（CSV 中的优化侧耗时一直是对的，未改动）。

按"无收益/净负参数不计入采用覆盖"的纪律（同 sign-13 GreatWall512 的 1.01×、DTRU-Prime 的 0.996×），**移除两个净负参数**：

| 移除参数 | 相对已核验参考 | 原因 |
| --- | ---: | --- |
| sm4th_d3_128f_tight | 0.33× | S-box 替换使 tight 变体净负 3×（参考本身已走查表路径） |
| sm4th_em_d2_128s_tight | 0.95× | 净负 |

两者的 recipe 文件已从 overlay 删除（布局校验要求每个 `.c` 都被配置引用；文件可在 git 历史中恢复）。`sm4th_d3_128s_tight` 与 `sm4th_em_d2_128f_tight` 为 1.00×（中性、无收益），沿用上一轮的如实归档，未在本轮改动。
