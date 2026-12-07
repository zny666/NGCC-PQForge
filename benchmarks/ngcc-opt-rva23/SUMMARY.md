# RVA23 优化结果汇总

[完整性能表](COMPARISON.md) · [完整 CSV](comparison.csv) · [参考性能表](../ngcc/rva23/COMPARISON.md)

当前发布覆盖 44 个候选、195 个参数、769 行操作统计。每个参数保留当前采用实现的一套最终数据，均值、中位数与实际样本数均可在完整表中查看。

| 类别 | 已测候选 | 已测参数 |
|---|---:|---:|
| KEM | 22 | 114 |
| 签名 | 8 | 42 |
| 哈希 | 11 | 27 |
| 密钥交换 | 3 | 12 |
| 合计 | 44 | 195 |

各候选当前采用实现的达标情况与端到端加速范围如下（及格 2.5×、期望 3.5×；below_target 为诚实归档的实测正收益但未达 2.5×）。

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
| kex-06 MAMBA-NIKE | 5/5 target | 6.16×/7.29×/6.13×/4.47×/4.91×（int64 Toom→uint16 模 2^16 单层 Toom，eval7/conv64/interp7 RVV，模逆元插值） |
| sign-21 ReSolveD-ɑ | 4/8 达标 | 160f 6.86×/160s 17.19×/256f 12.52×/256s 24.62× target（AES PRG zvkned）；384/512 Rijndael-256/SHACAL2 非 AES 1.0× below_target |
| kem-05 BIKE-MLThre | 3/3 target | 8.59×/17.60×/18.58×（gf2x 逐位→字级重构 + 双周期缓冲 RVV funnel 旋转内核 + 字级 Euclid 求逆，复杂度降 ~64×） |
| sign-03 CEDRUS+C | 8/8 target | 3.99–4.51×（硬件 SM3 zvksh，WOTS 链/域分离/DRNG） |
| kem-15 FLIT | 0/3 below_target | 1.43–1.84×（硬件 SM3 + RVV Montgomery NTT 蝶形 + zvbc clmul F₂ 解码；K3 短 lane 向量收益有限） |
| sign-22 Rhyme | 0/8 below_target | 1.08–1.19×（硬件 SM3 + keygen 运行期素数 Barrett 去硬件除法；keygen 占 97.5%，剩余大整数 NTRU 求解固有昂贵） |
| sign-20 QingLuan | 0/4 below_target | 1.58–2.36×（硬件 SM3；MPC 限制校验/域矩阵乘剩余，XOF 直接块压缩与 RVV 矩阵乘经测边际/不稳定已回退） |
| kem-25 NEV | 0/12 below_target | 1.37–1.96×（硬件 SM3；Q=3329 最高，perf 核实剩余由平台 RNG 主导） |
| kem-19 Lore | 0/8 below_target | SM3-L1 2.01×、L2–L4 1.35–1.44×；SHAKE 变体 ~1.0×（硬件 SM3 DRNG；perf 核实非 SM3 成本扁平无单一热点） |

