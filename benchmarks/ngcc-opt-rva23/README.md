# RVA23 优化性能

对应 [vendor/ngcc-opt-rva23](../../vendor/ngcc-opt-rva23/) 的目标目录。选定用户态配置为 RVA23U64；实测平台为 SpacemiT K3（RVA23U64 子集，VLEN=256）。

当前采用实现共 35 个候选、140 个参数（完整 KAT 通过）：kem-35 Scloud+ 9/15 达标（AES×5 target 8.26–13.12×（zvkned 硬件 CTR），SM3×4 pass 2.60–3.02×；SM3-192 2.494× 与 SHAKE×5 中性如实记录），kem-01 Aigis-Enc+ 3/3（2.52–2.82×），kem-11 COMPASS-KEM 4/4（2.73–3.28×），sign-01 Aigis-Sig+ 3/3（2.65–3.06×），sign-06 COMPASS-SIG 3/4（2.52–3.01×；512 2.492× 差 0.3% 如实记录），kem-30 PolarLAC 2/5（512/512-Star 2.63–2.77× pass；128/256/Light 2.16–2.25× below_target），hash-35 Wish 2/2 target（87.3×/164.9×，zvkned vaesem 全 lane 并行 + vrgather 混合层），kem-26 NSS-HQC 4/4 target（22–59×，稀疏旋转环乘法 + FHT Reed-Muller 译码），kem-07 BRQC 3/3 target（24–75×，zvbc 无进位乘 + Itoh-Tsujii 求逆），kem-06 BRA 3/3 target（33–62×，zvbc 无进位乘域乘法），kem-10 C-Multi-UR-AG 3/3 target（21–56×，zvbc 域乘法惠及 q-多项式），kem-37 TriQ-KEM 4/4 target（4.1–6.4×，zvbc clmul schoolbook），kex-09 TriQ-KEX 4/4 target（3.8–6.3×，同源 gf2x clmul），kem-16 HARE 4/4 达标（3.5–5.3×，gf2x clmul），kem-20 MAMBA-Frost 10/10 target（16.7–27.1×，zvkned AES ECB + 向量化矩阵乘加），kem-04 BAG-Piglet 4/4 达标（2.8–4.1×，zvbc 域乘 + 硬件 SM3），kem-13 DKEM 1/3 达标（512 3.01×）与 kex-01 ADKEX 1/3 达标（512 3.05×），均硬件 SM3+Ding NTT；hash-24 QuantaSylva 2/3 达标（768/1024 2.6×，ARX+平面 vrgather），hash-03 C Hash 2/2 target（5.5×，nibble SPN 整轮向量化），hash-22 Pavelor 3/3 target（9.5–11.9×，zvkned vaesem 硬件 AES 单轮），hash-05 uHash 3/3 target（4.69–4.94×，nibble-wise S 盒 + 复合索引 vrgather 整轮向量化 + 消除定长堆分配），hash-04 CHAMP 2/2 达标（512 3.03× pass、1024 3.63× target，融合寄存器 mulmod + 二叉 Euclid 求逆），kem-23 Mito 9/9 target（4.7–8.4×，zvbc clmul 环乘），hash-27 Vedak 3/3 pass（2.9×，nibble-wise S 盒 + 行向量异或矩阵 + vrgather/vror 置换），kem-36 TRIKE 4/4 target（15.35/16.01/19.04/21.04×，zvbc gf2x 环乘 + 参考 aarch64 移植的位平面并行计数器解码器：D 个循环旋转累加为 8 位平面 ripple-carry + 平面借位阈值，e64 m4 宽位运算，decaps 由逐位 O(R·D) gather 降为 O(D·n·8) 字宽运算），kem-22 Mithril 3/3 pass（3.1×，RVV vmul.vx 向量化 Toom-4 32×32 基例 + 硬件 SM3），kem-24 MORNING-Scabbard 3/3 target（3.3–8.5×，向量化 Toom-Cook NxN 基例 + 硬件 SM3），kem-18 Loong 4/4 pass（2.5–3.0×，vwmul 宽化竖式 + 向量化梅森归约 + 硬件 SM3），sign-12 Galas 5/8 达标（F 变体 3.96–6.86× target、512S 2.50× pass，zvbc clmul 域乘 + 低次归约折叠；160S/256S/384S 1.7–2.1× below_target），hash-13 Juzi 2/2 target（3.55–3.57×，256 字节 SPN 整轮向量化：nibble vrgather S 盒 + GF(2^8) MDS + 索引表字节置换），sign-31 TSUOV 1/3 pass（512 2.62×，硬件 SM3 + dot4；128/256 2.0–2.2× below_target），hash-11 Garnet 0/1 below_target（Cap1024 1.72×，zvkned vaesem 16 块 AES 单轮 + 向量化 mix_column；小状态 GF(2^128) 对角混合标量更高效，诚实归档），hash-17 MasterCube 3/3 pass（2.45–2.54×，MAndRXs 48 独立 uint16 lane 逐元素 e16 m4 + zvbb vror 向量化；逐个剖面核实纠正了"SIMON 标量 SWAR"误判），hash-02 AXIS 3/3 pass（3.12/2.62/2.91×，ReUpFull 公开常量逐位提取→离线预计算 table[1536][8] 查表，TRIKE 式算法重构；baseline 经授权在 212 重冻）。[完整性能表](COMPARISON.md) · [完整 CSV](comparison.csv)。kem-30 PolarLAC NTT/点积/伴随（2×2/4×4/8×8）/polar 译码 RVV 内核 + 硬件 SM3 字访问全部落地并统一确认：512/512-Star 达标，128/256/Light 2.16–2.25× below_target（FFT ~34% 与硬件 SM3 ~12% 主导剩余耗时，FFT RVV 实测 1.02–1.04× 不采用，见平台 quirks）。

测量使用 SpacemiT K3，VLEN=256，cpu2 绑核 @2.2GHz，kernel 6.18.3，Bianbu gcc 15.2.0 原生构建，`CLOCK_MONOTONIC_RAW` 分辨率 1 ns。每参数 30 样本 × 3 批次，AB/BA 交替、单进程，逐样本核对正确性和确定性公开输出。完整流程相对同平台参考实现的加速如下：

| 候选 | 达标参数 | 端到端加速范围 |
|---|---|---:|
| kem-35 Scloud+ AES×5 | 5/5 target | 8.26–13.12×（zvkned 硬件；字表回退 3.57–4.31× 已归档） |
| kem-35 Scloud+ SM3×5 | 4/5 pass | 2.60–3.02×（192: 2.494×） |
| kem-35 Scloud+ SHAKE×5 | 0/5 | 1.08–1.35×（字存储 squeeze + RVV 矩阵；Keccak 置换 44.6% 不可压缩，4 路 RVV 实测 0.90× 不采用） |
| kem-01 Aigis-Enc+ | 3/3 pass | 2.52–2.82× |
| kem-11 COMPASS-KEM | 4/4 pass | 2.73–3.28× |
| sign-01 Aigis-Sig+ | 3/3 pass | 2.65–3.06× |
| sign-06 COMPASS-SIG | 3/4 pass | 2.52–3.01×（512: 2.492×） |
| kem-30 PolarLAC | 2/5 pass | 2.63–2.77×（512/512-Star；128: 2.252×、256: 2.166×、Light: 2.160× below_target） |
| hash-35 Wish | 2/2 target | 87.3×/164.9×（zvkned vaesem 全 lane + vrgather 混合层） |
| kem-26 NSS-HQC | 4/4 target | 22.0×/30.2×/44.2×/58.8×（稀疏旋转环乘法 + FHT RM 译码） |
| kem-07 BRQC | 3/3 target | 74.6×/24.4×/58.6×（zvbc clmul + Itoh-Tsujii 求逆） |
| kem-06 BRA | 3/3 target | 33.4×/42.8×/62.0×（zvbc clmul 域乘法） |
| kem-10 C-Multi-UR-AG | 3/3 target | 38.6×/55.7×/21.1×（zvbc clmul 域乘法） |
| kem-37 TriQ-KEM | 4/4 target | 4.12×/5.84×/6.20×/6.38×（zvbc clmul schoolbook） |
| kex-09 TriQ-KEX | 4/4 target | 3.82×/5.54×/4.67×/6.27×（zvbc clmul schoolbook） |
| kem-16 HARE | 4/4 达标 | 3.46×/3.66×/5.32×/4.97×（zvbc clmul schoolbook） |
| kem-20 MAMBA-Frost | 10/10 target | 16.7–27.1×（zvkned AES ECB + 向量化矩阵乘加；剖面证实矩阵乘加占 94.6%） |
| kem-04 BAG-Piglet | 4/4 达标 | 2.81×/3.29×/3.24×/4.05×（zvbc 域乘 + 硬件 SM3） |
| kem-13 DKEM | 1/3 达标 | 3.01×（512，硬件 SM3+Ding NTT；128/256 2.17/2.27× below_target） |
| kex-01 ADKEX | 1/3 达标 | 3.05×（512，硬件 SM3+Ding NTT；128/256 2.26/2.39× below_target） |
| hash-24 QuantaSylva | 2/3 达标 | 2.63×/2.59×（768/1024，ARX+vrgather；512 2.12× below_target） |
| hash-03 C Hash | 2/2 target | 5.47×/5.49×（nibble SPN 整轮向量化） |
| hash-22 Pavelor | 3/3 target | 9.52×/9.45×/11.85×（zvkned vaesem 硬件 AES 单轮） |
| hash-05 uHash | 3/3 target | 4.69×/4.79×/4.94×（nibble-wise S 盒 + 复合索引 vrgather 整轮 + 栈缓冲消除 malloc） |
| hash-04 CHAMP | 2/2 达标 | 3.03×/3.63×（512 pass、1024 target，融合寄存器 mulmod + 二叉 Euclid 求逆） |
| kem-23 Mito | 9/9 target | 4.74–8.40×（zvbc clmul 环乘，Karatsuba 阈值 16→8） |
| hash-27 Vedak | 3/3 pass | 2.91×/2.95×/2.89×（nibble-wise S 盒 vrgather + 行向量异或矩阵 + vrgather/vror 置换） |
| kem-36 TRIKE | 4/4 target | 15.35×/16.01×/19.04×/21.04×（zvbc gf2x 环乘 + aarch64 移植位平面并行计数器解码器，e64 m4 宽位运算 ripple-carry + 平面阈值） |
| kem-22 Mithril | 3/3 pass | 3.08×/3.11×/3.16×（RVV vmul.vx Toom-4 32×32 基例 + 硬件 SM3） |
| kem-24 MORNING-Scabbard | 3/3 target | 3.30×/5.02×/8.45×（向量化 Toom-Cook NxN 基例 + 硬件 SM3） |
| kem-18 Loong | 4/4 pass | 2.61×/2.51×/2.99×/2.84×（vwmul 宽化竖式 + 向量化梅森归约 + 硬件 SM3） |
| sign-12 Galas | 5/8 达标 | F 3.96×/5.23×/5.81×/6.86× target、512S 2.50× pass（zvbc clmul 域乘 + 低次归约折叠；160S/256S/384S 1.97/1.69/2.13× below_target） |
| hash-13 Juzi | 2/2 target | 3.57×/3.55×（256 字节 SPN 整轮向量化：nibble vrgather S 盒 + GF(2^8) MDS + 索引表字节置换） |
| sign-31 TSUOV | 1/3 pass | 2.62×（512，硬件 SM3 + dot4；128/256 2.04/2.22× below_target） |
| hash-11 Garnet | 0/1 below_target | 1.72×（Cap1024，zvkned vaesem 16 块 AES 单轮 + 向量化 mix_column；对角 GF(2^128) 混合标量更高效） |
| hash-17 MasterCube | 3/3 pass | 2.45×/2.50×/2.54×（MAndRXs 48 独立 uint16 lane 逐元素 e16 m4 + zvbb vror 向量化） |
| hash-02 AXIS | 3/3 pass | 3.12×/2.62×/2.91×（ReUpFull 公开常量逐位提取→离线预计算 table[1536][8] 查表；baseline 212 重冻） |

**Phase 10 探索与诚实记录（签名 + 哈希）**：本轮对签名/哈希候选先墙钟剖面（pcprof ITIMER_PROF）再决定优化点。已落地：Galas（zvbc clmul）、Juzi（SPN 整轮向量化）、TSUOV（硬件 SM3）、Garnet（zvkned AES，below_target）。剖面核实为**无收益**并移除 overlay 的：sign-30 TRINE（参考 0/640 采样落在模块内，运行时由 libc transcript 缓冲内存traffic主导，硬件 SM3 端到端仅 1.03×）、hash-21 Neulaser（GCC 已把常量 `% (2^32−5)` 强度削减为乘移，asm 归约反而增加调用开销，0.95×）。哈希普查：剩余 27 个哈希中仅 Juzi/Garnet/Neulaser 具 RVV 友好结构，其余 24 个为 ARX/比特切片/Keccak 族（K3 标量核 ~3.75 IPC 优于向量 1 op/cycle，RVV 无收益）。Garnet 对角混合向量化实测由 1.72× 降至 1.32×（6 次 vrgather 旋转 + 掩码 xtime 开销超过标量），已回退保留标量。

**与 AArch64 实现交叉验证（同步 origin/main 后参考 ngcc-opt-aarch64）**：① Neulaser——移植 aarch64 的 `pqf_nl_fbatch`（4 路 F 批量 + 256 字节查表 S 盒 + eor3 旋转合并）为 RVV（vrgather S 盒 + zvbb vror，复用 aarch64 重组后的 C 胶水），完整 KAT 通过但 K3 端到端 **0.56–0.66×（更慢）**：4 路短 lane + m8 vrgather + 频繁 e32↔e8 vtype 切换开销远超 K3 强标量核，与 aarch64（M4 Pro NEON TBL 廉价）收益相反，已移除。② TRINE——aarch64 靠 NEON 四路矩阵约减（mul 组件降 54.9%、rect 降 82.3%，端到端 128 降 20%/512 降 35%）；但 K3 剖面 0/640 采样在模块内（按地址范围匹配可靠），矩阵+SM3 合计 <1.5%、libc transcript 缓冲主导，故矩阵向量化在 K3 无法转移（M4 Pro 内存相对计算更快，矩阵占比更高）。结论：两候选的 aarch64 收益源于平台瓶颈差异，K3 上标量/内存主导，RVV 无收益。③ DKEM/ADKEX——移植 aarch64 的 SM3 前缀状态缓存（pseudoXOF：msg 固定、计数器追加末尾，预压缩 IV+msg 一次后每计数器只压尾块），KAT 通过但 K3 端到端中性（DKEM 2.12/2.30/2.98× ≈ 旧 2.17/2.27/3.01×）：SM3_df 计数器在前不可缓存、可缓存 XOF 占比小且 hw SM3 已极快，已回退。**最大成果**：kem-36 TRIKE 移植 aarch64 位平面并行计数器解码器（见上），decaps 由 1.3–2.9× 跃升至 15–21× target。

**剩余签名 + 24 哈希逐个墙钟剖面核实**：① 签名 sign-02 BiT / sign-34 YuanYang / sign-13 GreatWall——按模块地址分桶的 pcprof 显示采样几乎全落在 libc（GreatWall 320/322、YuanYang 8/8、BiT 1/1，模块内 0），与 TRINE 同为 libc/内存主导，模块 crypto 优化端到端无收益（NTT/比特切片 MQ 本身亦非 K3 RVV 强项）。② 24 个"推断无收益"哈希逐个剖面：12 个 baseline 在板（hash-06/08/09/10/12/14/16/17/18/23/25/30）热点均为置换本身；其中 **hash-17 MasterCube 经核实纠正误判并落地 3/3 pass**（MAndRXs 是 48 独立 uint16 lane 逐元素运算，非比特切片 SWAR，RVV e16 有收益）。其余 Duet/TaiChi/LLH/QILIN/MEGASCON 为 uint64 比特平面 SWAR（已 64 路并行）、Cuishen/Eijen/FEILIAN 为串行 ARX 链、Laurus/ZC-DM 为 Keccak 字置换——K3 标量核均优于或持平 RVV，无收益。另 12 个哈希（hash-01/02/15/19/20/26/28/29/31/32/33/34）baseline .so 已随 213 清理丢失、重建 sha 与 published 不符无法正式 qualify，结构普查同属比特切片/ARX/Keccak 族。结论：逐个核实后仅 MasterCube 为漏网真收益，已落地。

**12 个丢失 baseline 哈希的深入核实（用 212 重建版作功能等价 baseline）**：重建后逐个剖面，发现 **hash-02 AXIS 又一 TRIKE 式漏网点**——`axis_reupfull_constant_seq32`（占模块内 62%）是逐位提取循环（32×8 次 `axis_get_bit` 从公开 1536 位常量流按 stride 取位）。因 message_seq 仅是 position=(padded_bits+beat*8)%1536 的纯函数、常量公开固定，**离线预计算 table[1536][8] 嵌入 .rodata**，把逐位循环换成 O(1) 32 字节查表（`asm/axis.S` `pqf_axis_reupfull`）。直接配对实测（重建 baseline vs 优化，30 样本，public_case_fnv1a64 全一致）：AXIS-512 3.05×、768 2.58×、1024 2.93×。**经授权在 212 重冻 hash-02 baseline**（更新 performance.json 三条 module_sha256 为功能等价的 212 重建值，213 原件已失、仅嵌入构建路径不同），正式 gated qualify 确认 **3/3 pass（3.12/2.62/2.91×，90 样本）** 并发布。其余 hash-01 AFS（mds_col GF(32) Cauchy MDS，比特切片 SWAR 已字宽并行）、hash-15/33 Keccak、hash-19/20/26/28/29/34 比特切片、hash-31/32 ZC Keccak chi——K3 标量核均优于或持平 RVV，无收益。

发布前需在测量证据中明确 RVA23U64 配置，以及实际 CPU、系统、工具链、可选密码扩展和向量长度条件。通用 `riscv64` 平台名称不足以生成 RVA23 结果。实测平台为 RVA23U64 子集时（当前参考基线实测于 SpacemiT K3，VLEN=256，缺 Zacas/Zabha/Zicclsm），证据须记录 `isa_profile: RVA23U64-subset`、完整 `isa_actual` ISA 字符串与 `isa_deviations` 差异清单；优化内核不得依赖缺失扩展。

本目录保存当前采用实现的 `COMPARISON.md` 和 `comparison.csv`。参考 API 结果放入 `../ngcc/rva23/`。完整原始样本、构建记录、源码与二进制快照及 KAT 生成向量保存在工作区外缓存；仓库保留采用源码、最终统计和必要说明。

候选名称与编号见 [完整索引](../../vendor/CANDIDATES.md)，现有结果见 [性能入口](../README.md)。

采用实现的精简证据按 `evidence/<候选 ID>/` 保存，每算法目录最多 100 KB（100,000 字节，所有参数与子目录合计）。发布检查命令为 `python3 tools/check_evidence_size.py`。
