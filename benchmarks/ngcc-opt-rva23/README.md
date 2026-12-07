# RVA23 优化性能

CSV 中的 `mean_cycles_estimated`、`median_cycles_estimated` 及浏览表中的 cycle 列为估算值，使用对应均值／中位数 µs × 测量记录中的 2.2 GHz × 1000。频率依据见 [配置](../overview-frequencies.json)；估算值不是硬件计数器实测。

对应 [vendor/ngcc-opt-rva23](../../vendor/ngcc-opt-rva23/) 的目标目录。选定用户态配置为 RVA23U64；实测平台为 SpacemiT K3（RVA23U64 子集，VLEN=256）。

当前采用实现共 29 个候选、120 个参数（完整 KAT 通过）：kem-35 Scloud+ 9/15 达标（AES×5 target 8.26–13.12×（zvkned 硬件 CTR），SM3×4 pass 2.60–3.02×；SM3-192 2.494× 与 SHAKE×5 中性如实记录），kem-01 Aigis-Enc+ 3/3（2.52–2.82×），kem-11 COMPASS-KEM 4/4（2.73–3.28×），sign-01 Aigis-Sig+ 3/3（2.65–3.06×），sign-06 COMPASS-SIG 3/4（2.52–3.01×；512 2.492× 差 0.3% 如实记录），kem-30 PolarLAC 2/5（512/512-Star 2.63–2.77× pass；128/256/Light 2.16–2.25× below_target），hash-35 Wish 2/2 target（87.3×/164.9×，zvkned vaesem 全 lane 并行 + vrgather 混合层），kem-26 NSS-HQC 4/4 target（22–59×，稀疏旋转环乘法 + FHT Reed-Muller 译码），kem-07 BRQC 3/3 target（24–75×，zvbc 无进位乘 + Itoh-Tsujii 求逆），kem-06 BRA 3/3 target（33–62×，zvbc 无进位乘域乘法），kem-10 C-Multi-UR-AG 3/3 target（21–56×，zvbc 域乘法惠及 q-多项式），kem-37 TriQ-KEM 4/4 target（4.1–6.4×，zvbc clmul schoolbook），kex-09 TriQ-KEX 4/4 target（3.8–6.3×，同源 gf2x clmul），kem-16 HARE 4/4 达标（3.5–5.3×，gf2x clmul），kem-20 MAMBA-Frost 10/10 target（16.7–27.1×，zvkned AES ECB + 向量化矩阵乘加），kem-04 BAG-Piglet 4/4 达标（2.8–4.1×，zvbc 域乘 + 硬件 SM3），kem-13 DKEM 1/3 达标（512 3.01×）与 kex-01 ADKEX 1/3 达标（512 3.05×），均硬件 SM3+Ding NTT；hash-24 QuantaSylva 2/3 达标（768/1024 2.6×，ARX+平面 vrgather），hash-03 C Hash 2/2 target（5.5×，nibble SPN 整轮向量化），hash-22 Pavelor 3/3 target（9.5–11.9×，zvkned vaesem 硬件 AES 单轮），hash-05 uHash 3/3 target（4.69–4.94×，nibble-wise S 盒 + 复合索引 vrgather 整轮向量化 + 消除定长堆分配），hash-04 CHAMP 2/2 达标（512 3.03× pass、1024 3.63× target，融合寄存器 mulmod + 二叉 Euclid 求逆），kem-23 Mito 9/9 target（4.7–8.4×，zvbc clmul 环乘），hash-27 Vedak 3/3 pass（2.9×，nibble-wise S 盒 + 行向量异或矩阵 + vrgather/vror 置换），kem-36 TRIKE 1/4 达标（TRIKE-5 2.93× pass；2/7/9 1.3–1.9× below_target，zvbc 向量化 gf2x 竖式环乘使 keygen~9×，decaps 比特翻转解码器位 gather 主导），kem-22 Mithril 3/3 pass（3.1×，RVV vmul.vx 向量化 Toom-4 32×32 基例 + 硬件 SM3），kem-24 MORNING-Scabbard 3/3 target（3.3–8.5×，向量化 Toom-Cook NxN 基例 + 硬件 SM3），kem-18 Loong 4/4 pass（2.5–3.0×，vwmul 宽化竖式 + 向量化梅森归约 + 硬件 SM3）。[完整性能表](COMPARISON.md) · [完整 CSV](comparison.csv)。kem-30 PolarLAC NTT/点积/伴随（2×2/4×4/8×8）/polar 译码 RVV 内核 + 硬件 SM3 字访问全部落地并统一确认：512/512-Star 达标，128/256/Light 2.16–2.25× below_target（FFT ~34% 与硬件 SM3 ~12% 主导剩余耗时，FFT RVV 实测 1.02–1.04× 不采用，见平台 quirks）。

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
| kem-36 TRIKE | 1/4 达标 | 2.93×（TRIKE-5 pass；2/7/9 1.58/1.33/1.94× below_target，向量化 gf2x 环乘 keygen~9×，decaps 解码器主导） |
| kem-22 Mithril | 3/3 pass | 3.08×/3.11×/3.16×（RVV vmul.vx Toom-4 32×32 基例 + 硬件 SM3） |
| kem-24 MORNING-Scabbard | 3/3 target | 3.30×/5.02×/8.45×（向量化 Toom-Cook NxN 基例 + 硬件 SM3） |
| kem-18 Loong | 4/4 pass | 2.61×/2.51×/2.99×/2.84×（vwmul 宽化竖式 + 向量化梅森归约 + 硬件 SM3） |

发布前需在测量证据中明确 RVA23U64 配置，以及实际 CPU、系统、工具链、可选密码扩展和向量长度条件。通用 `riscv64` 平台名称不足以生成 RVA23 结果。实测平台为 RVA23U64 子集时（当前参考基线实测于 SpacemiT K3，VLEN=256，缺 Zacas/Zabha/Zicclsm），证据须记录 `isa_profile: RVA23U64-subset`、完整 `isa_actual` ISA 字符串与 `isa_deviations` 差异清单；优化内核不得依赖缺失扩展。

本目录保存当前采用实现的 `COMPARISON.md` 和 `comparison.csv`。参考 API 结果放入 `../ngcc/rva23/`。完整原始样本、构建记录、源码与二进制快照及 KAT 生成向量保存在工作区外缓存；仓库保留采用源码、最终统计和必要说明。

候选名称与编号见 [完整索引](../../vendor/CANDIDATES.md)，现有结果见 [性能入口](../README.md)。

采用实现的精简证据按 `evidence/<候选 ID>/` 保存，每算法目录最多 100 KB（100,000 字节，所有参数与子目录合计）。发布检查命令为 `python3 tools/check_evidence_size.py`。
