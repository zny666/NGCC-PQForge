# PQForge 全部算法加速进展

本轮 AArch64 优化覆盖 **114 / 119 个候选（95.8%）**、**552 / 589 组参数（93.7%）**。全部 552 组均找到与当前表的端到端均值、中位数一致的成对证据；其中 **531 组**双指标降低至少 1%，覆盖 **114 个候选**。

测量平台为 Apple M4 Pro / macOS / AArch64、单线程，CPU 核心未固定。本报告汇总该平台的算法优化进展；x86、RISC-V 的加速进度需按各自测量证据另行统计。优化任务持续推进，报告随已验收结果更新。

## 分类覆盖

| 类别 | 优化候选 / 全部候选 | 优化参数 / 全部参数 | 双指标降低≥1%的参数 | 已测参数覆盖率 |
|---|---:|---:|---:|---:|
| KEM | 40 / 41 | 186 / 189 | 182 | 98.4% |
| 签名 | 33 / 34 | 176 / 202 | 159 | 87.1% |
| 哈希 | 33 / 35 | 135 / 141 | 135 | 95.7% |
| 密钥交换 | 8 / 9 | 55 / 57 | 55 | 96.5% |

## 已测结果分布

| 端到端结果 | 参数组数 |
|---|---:|
| 均值与中位数均降低≥1% | 531 |
| 均值与中位数均降低<1% | 10 |
| 指标方向不一致 | 6 |
| 均值与中位数均回退 | 5 |

端到端均值加速超过 2 倍的参数为 **239 组**；均值与中位数均超过 2 倍的为 **236 组**。

双墙钟指标降低至少 1% 的 531 组中，529 组同时具备 CPU 均值和中位数下降的汇总证据。纳入性能表表示已有测量；验收还需要结合各参数的正确性、KAT 范围和 CPU 指标。

对照来源分为两种：**511 组**为同批参考实现与当前优化实现的对照；**41 组**为此前安装实现与当前发布实现的增量对照。以下总加速范围和增量加速范围分别标注，跨批次收益保持各自的对照关系。

加速比 = 对照耗时 / 当前耗时；耗时降低比例 = 1 − 当前耗时 / 对照耗时。KEM 端到端为逐样本 keygen + encaps + decaps；签名为 keygen + sign + verify；哈希为 hash；密钥交换采用 complete_protocol。中位数对逐样本总耗时计算。

## 参考实现对照中的主要收益

| 算法 | 参数组数 | 端到端均值加速范围 | 端到端中位数加速范围 | 最小样本数 / 每方 |
|---|---:|---:|---:|---:|
| NSS-HQC | 4 | 306.49–637.47× | 304.68–648.41× | 3 |
| BIKE-MLThre | 3 | 26.04–62.54× | 25.99–62.49× | 90 |
| BRQC | 3 | 26.02–34.73× | 26.85–34.70× | 30 |
| C-Multi-UR-AG | 3 | 19.33–36.50× | 19.12–36.51× | 30 |
| Mito | 9 | 11.01–33.47× | 10.96–32.99× | 30 |
| Wish Hash Function | 2 | 42.11–72.04× | 41.92–70.91× | 90 |
| C Hash | 2 | 30.45–30.86× | 29.28–30.61× | 90 |
| MAMBA-NIKE | 5 | 10.84–16.31× | 11.15–16.08× | 30 |

HQC 的端到端均值加速达到 306.49–637.47×，对应每方仅 3 个样本，适合列为已有测量中的高收益结果，后续应增加样本。其余长耗时参数也存在每方 5 个样本的测量；明细保留实际样本数。

## 后续已发布的增量优化

| 算法参数 | 端到端均值耗时降低 | 中位数耗时降低 | 当前均值（µs） | 证据 |
|---|---:|---:|---:|---|
| ZC-DM-1280-512 | 15.91% | 14.55% | 0.160391 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zcdm-1280-512/publication.json) |
| ZC-EDMC-1280-512 | 13.03% | 13.87% | 0.172085 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zcedmc-1280-512/publication.json) |
| Thunder-1024 | 5.11% | 9.38% | 0.286788 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/thunder-1024/publication.json) |
| Thunder-512 | 9.12% | 9.77% | 0.281760 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/thunder-512/publication.json) |
| Thunder-768 | 10.27% | 9.94% | 0.278848 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/thunder-768/publication.json) |
| BW_KEM_C128 | 16.73% | 18.25% | 73.587533 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/bw-kem-c128/parent-review.json) |
| Cheetah128 | 9.73% | 8.57% | 88.743078 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cheetah-128/parent-review.json) |
| COMPASS-KEM-128 | 31.29% | 29.47% | 46.389256 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/compass-kem-128-matrix4/publication.json) |
| COMPASS-KEM-256 | 38.38% | 37.29% | 121.062156 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/compass-kem-256-matrix4/publication.json) |
| COMPASS-KEM-384 | 34.01% | 33.45% | 162.146200 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/compass-kem-384-matrix4/publication.json) |
| COMPASS-KEM-512 | 36.28% | 35.43% | 256.301011 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/compass-kem-512-matrix4/publication.json) |
| POLARLAC-256 | 3.77% | 4.89% | 92.840233 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/polarlac-256-whole-refinement/publication.json) |
| Scloudplus-128-SHAKE-packed10 | 17.45% | 17.70% | 925.541656 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/scloudplus-128-shake-packed10-fused-squeeze/publication.json) |
| Scloudplus-192-AES-packed10 | 2.55% | 2.82% | 729.048578 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/scloudplus-192-aes-packed10-fused-squeeze/publication.json) |
| Scloudplus-192-SHAKE-packed10 | 19.16% | 19.60% | 1767.487067 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/scloudplus-192-shake-packed10-fused-squeeze/publication.json) |
| Scloudplus-256-AES-packed10 | 4.42% | 3.44% | 1551.489333 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/scloudplus-256-aes-packed10-fused-squeeze/publication.json) |
| Scloudplus-256-SHAKE-packed10 | 17.50% | 17.34% | 3403.256556 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/scloudplus-256-shake-packed10-fused-squeeze/publication.json) |
| Scloudplus-384-AES-packed10 | 2.08% | 2.24% | 3320.999044 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/scloudplus-384-aes-packed10-fused-squeeze/publication.json) |
| Scloudplus-384-SHAKE-packed10 | 17.63% | 17.76% | 7072.032367 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/scloudplus-384-shake-packed10-fused-squeeze/publication.json) |
| Scloudplus-512-SHAKE-packed10 | 18.15% | 16.96% | 13843.853322 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/scloudplus-512-shake-packed10-fused-squeeze/publication.json) |
| WeaverKEM-128 | 2.34% | 3.99% | 169.849578 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/weaver-128/parent-review.json) |
| yuanyang-1024 | 5.98% | 6.15% | 261.142622 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/yuanyang-1024/publication.json) |
| yuanyang-512 | 1.64% | 2.12% | 142.886522 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/yuanyang-512/publication.json) |
| BiT-128 | 3.09% | 3.38% | 199.626956 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/bit-128/publication.json) |
| BiT-256 | 3.66% | 3.38% | 446.927844 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/bit-256/publication.json) |
| BiT-512 | 5.27% | 3.12% | 928.892389 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/bit-512/publication.json) |
| CEDRUSC-512s | 5.28% | 5.34% | 4107895.949800 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cedrusc-fors-prefix512s/statistics.json) |
| sm4th_em_d2_128f_loose | 16.37% | 15.84% | 923593.657756 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/chinith-128f/publication.json) |
| COMPASS-SIG-128 | 37.99% | 40.16% | 206.763889 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/compass-sig-128-matrix-stream/publication.json) |
| COMPASS-SIG-256 | 47.08% | 48.84% | 611.396867 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/compass-sig-256-matrix-stream/publication.json) |
| COMPASS-SIG-384 | 5.09% | 3.82% | 874.429889 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/compass-sig-384-matrix-stream/publication.json) |
| COMPASS-SIG-512 | 7.10% | 6.81% | 1330.065244 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/compass-sig-512-matrix-stream/publication.json) |
| GreatWall128f | 44.00% | 43.56% | 12066.057244 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/greatwall-128f/parent-review.json) |
| Lynxer-160f | 2.24% | 2.38% | 102910.984389 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/lynxer-160f/parent-review.json) |
| Octarine-128 | 40.86% | 46.94% | 240.618011 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/octarine-128/result.json) |
| Phoenix-SM3-128f | 4.99% | 5.23% | 29911.465678 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/phoenix-sm3-128f-compression/publication.json) |
| SHUTTLE-128 | 1.15% | 1.47% | 1362.265222 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/shuttle-128/parent-review.json) |
| sydo_160f | 4.85% | 5.38% | 89264.469467 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/sydo-160f/result.json) |
| Tins128 | 19.31% | 19.84% | 287699.169611 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/tins-128/parent-review.json) |
| TSUOV_128 | 8.09% | 7.70% | 4911.133767 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/tsuov-128/publication.json) |
| TSUOV_256 | 11.29% | 11.17% | 33172.206922 | [统计](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/tsuov-256/publication.json) |

CEDRUSC-512s 的 FORS 前缀优化相对已经完成 WOTS 优化的安装实现，端到端均值再降低 5.28%。BiT-256、Thunder-768、TSUOV_256 的已发布增量收益分别为均值降低 3.66%、10.27%、11.29%。

## 全部 119 个候选

加速范围使用端到端均值。一个算法包含多个参数时，范围包含其已测参数中的回退项。“有收益”按均值与中位数均降低至少 1% 计；“待补”是参考实现测试通过但尚无优化表数据的参数。

### KEM

| 编号 | 算法 | 已测 / 全部参数 | 有收益参数 | 参考实现对照加速 | 已发布增量加速 | 待补 / 排除 / 受限 |
|---|---|---:|---:|---:|---:|---:|
| kem-01 | Aigis-Enc+ | 3 / 3 | 3 | 1.53–1.67× | — | 0 / 0 / 0 |
| kem-02 | Amoeba | 5 / 5 | 5 | 2.18–2.28× | — | 0 / 0 / 0 |
| kem-03 | BAG-Loong | 4 / 4 | 4 | 1.52–1.75× | — | 0 / 0 / 0 |
| kem-04 | BAG-Piglet | 4 / 4 | 4 | 2.77–6.67× | — | 0 / 0 / 0 |
| kem-05 | BIKE-MLThre | 3 / 3 | 3 | 26.04–62.54× | — | 0 / 0 / 0 |
| kem-06 | BRA | 3 / 3 | 3 | 12.38–23.66× | — | 0 / 0 / 0 |
| kem-07 | BRQC | 3 / 3 | 3 | 26.02–34.73× | — | 0 / 0 / 0 |
| kem-08 | BW-KEM | 3 / 3 | 3 | 1.29–2.03× | 1.20× | 0 / 0 / 0 |
| kem-09 | CheetahKEM | 4 / 4 | 4 | 1.24–2.57× | 1.11× | 0 / 0 / 0 |
| kem-10 | C-Multi-UR-AG | 3 / 3 | 3 | 19.33–36.50× | — | 0 / 0 / 0 |
| kem-11 | COMPASS-KEM | 4 / 4 | 4 | — | 1.46–1.62× | 0 / 0 / 0 |
| kem-12 | CTL Algorithm | 3 / 3 | 2 | 1.01–1.06× | — | 0 / 0 / 0 |
| kem-13 | DKEM (Ding Key Encapsulation) | 3 / 3 | 3 | 3.41–6.21× | — | 0 / 0 / 0 |
| kem-14 | DTRU | 12 / 12 | 11 | 1.03–1.70× | — | 0 / 0 / 0 |
| kem-15 | FLIT | 3 / 3 | 3 | 1.56–1.99× | — | 0 / 0 / 0 |
| kem-16 | HARE | 4 / 4 | 4 | 6.35–11.18× | — | 0 / 0 / 0 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | 4 / 4 | 4 | 1.86–1.98× | — | 0 / 0 / 0 |
| kem-18 | LoongKEM | 4 / 4 | 4 | 1.60–2.65× | — | 0 / 0 / 0 |
| kem-19 | Lore | 8 / 8 | 8 | 1.11–2.65× | — | 0 / 0 / 0 |
| kem-20 | MAMBA-Frost | 10 / 10 | 10 | 9.58–14.01× | — | 0 / 0 / 0 |
| kem-21 | MAMBA-Viper | 5 / 5 | 5 | 1.49–1.74× | — | 0 / 0 / 0 |
| kem-22 | Mithril | 3 / 3 | 3 | 2.77–3.58× | — | 0 / 0 / 0 |
| kem-23 | Mito | 9 / 9 | 9 | 11.01–33.47× | — | 0 / 0 / 0 |
| kem-24 | MORNING-Scabbard | 3 / 3 | 3 | 1.71–2.99× | — | 0 / 0 / 0 |
| kem-25 | NEV | 12 / 12 | 12 | 1.04–1.43× | — | 0 / 0 / 0 |
| kem-26 | NSS-HQC | 4 / 4 | 4 | 306.49–637.47× | — | 0 / 0 / 0 |
| kem-27 | NTRE Key Encapsulation Mechanism | 3 / 3 | 3 | 1.19–1.34× | — | 0 / 0 / 0 |
| kem-28 | OAEP-NTRU | 3 / 3 | 3 | 1.13–1.47× | — | 0 / 0 / 0 |
| kem-29 | Polar-KEM | 3 / 3 | 3 | 1.77–1.86× | — | 0 / 0 / 0 |
| kem-30 | PolarLAC | 5 / 5 | 5 | 1.71–2.19× | 1.04× | 0 / 0 / 0 |
| kem-31 | QIMEN-PIKE | 3 / 3 | 1 | 1.00–1.03× | — | 0 / 0 / 0 |
| kem-32 | Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | 0 / 3 | 0 | — | — | 3 / 0 / 0 |
| kem-33 | QUBE | 5 / 5 | 5 | 1.16–1.49× | — | 0 / 0 / 0 |
| kem-34 | Rudraksh2 | 3 / 3 | 3 | 2.05–3.96× | — | 0 / 0 / 0 |
| kem-35 | Scloud+ | 15 / 15 | 15 | 2.56–15.23× | 1.02–1.24× | 0 / 0 / 0 |
| kem-36 | TRIKE | 4 / 4 | 4 | 7.27–20.70× | — | 0 / 0 / 0 |
| kem-37 | TriQ-KEM | 4 / 4 | 4 | 9.09–12.31× | — | 0 / 0 / 0 |
| kem-38 | UVW Key Encapsulation Mechanism | 3 / 3 | 3 | 4.09–5.00× | — | 0 / 0 / 0 |
| kem-39 | Weaver | 3 / 3 | 3 | 1.41–2.11× | 1.02× | 0 / 0 / 0 |
| kem-40 | YuanYang.KEM | 3 / 3 | 3 | 1.07× | 1.02–1.06× | 0 / 0 / 0 |
| kem-41 | ZEN | 3 / 3 | 3 | 1.23–1.61× | — | 0 / 0 / 0 |

### 签名

| 编号 | 算法 | 已测 / 全部参数 | 有收益参数 | 参考实现对照加速 | 已发布增量加速 | 待补 / 排除 / 受限 |
|---|---|---:|---:|---:|---:|---:|
| sign-01 | Aigis-Sig+ | 3 / 3 | 3 | 1.86–2.06× | — | 0 / 0 / 0 |
| sign-02 | BIT: Bimodal Triangular distribution based lattice signatures | 3 / 3 | 3 | — | 1.03–1.06× | 0 / 0 / 0 |
| sign-03 | CEDRUS+C | 8 / 8 | 8 | 1.69–3.58× | 1.06× | 0 / 0 / 0 |
| sign-04 | CEDRUSɑ | 8 / 8 | 8 | 1.72–3.25× | — | 0 / 0 / 0 |
| sign-05 | Chinith | 1 / 14 | 1 | — | 1.20× | 13 / 0 / 0 |
| sign-06 | COMPASS-SIG | 4 / 4 | 4 | — | 1.05–1.89× | 0 / 0 / 0 |
| sign-07 | CS | 3 / 3 | 3 | 1.30–1.82× | — | 0 / 0 / 0 |
| sign-08 | DARTS | 3 / 3 | 3 | 2.58–2.74× | — | 0 / 0 / 0 |
| sign-09 | DOVE | 6 / 6 | 6 | 1.06–1.22× | — | 0 / 0 / 0 |
| sign-10 | Facto-DSA | 3 / 3 | 3 | 2.03–3.94× | — | 0 / 0 / 0 |
| sign-11 | FlexTree | 8 / 8 | 8 | 1.03–1.74× | — | 0 / 0 / 0 |
| sign-12 | Galas Signature Scheme | 8 / 8 | 8 | 2.60–17.35× | — | 0 / 0 / 0 |
| sign-13 | GreatWall Signature Algorithm | 8 / 8 | 8 | 1.07–1.19× | 1.79× | 0 / 0 / 0 |
| sign-14 | Lynxer | 8 / 8 | 8 | 1.01–3.53× | 1.02× | 0 / 0 / 0 |
| sign-15 | MORNING-ATLAS | 4 / 4 | 4 | 1.05–1.61× | — | 0 / 0 / 0 |
| sign-16 | Octarine | 3 / 3 | 3 | 1.50–1.51× | 1.69× | 0 / 0 / 0 |
| sign-17 | OPS Digital Signature Algorithm | 3 / 3 | 3 | 3.14–3.25× | — | 0 / 0 / 0 |
| sign-18 | Origami | 4 / 4 | 4 | 1.64–2.22× | — | 0 / 0 / 0 |
| sign-19 | Phoenix | 16 / 24 | 9 | 1.00–1.40× | 1.05× | 4 / 0 / 4 |
| sign-20 | Qing Luan | 4 / 4 | 4 | 1.56–2.99× | — | 0 / 0 / 0 |
| sign-21 | ReSolveD-ɑ | 8 / 8 | 8 | 1.01–26.60× | — | 0 / 0 / 0 |
| sign-22 | Rhyme | 8 / 8 | 8 | 2.68–3.61× | — | 0 / 0 / 0 |
| sign-23 | Shuttle | 3 / 3 | 3 | 1.37–1.46× | 1.01× | 0 / 0 / 0 |
| sign-24 | Sigurd | 3 / 3 | 3 | 1.07–1.13× | — | 0 / 0 / 0 |
| sign-25 | SQIsign2D2 | 16 / 16 | 12 | 0.98–1.03× | — | 0 / 0 / 0 |
| sign-26 | SQIsign2D-push1/2 | 4 / 4 | 1 | 1.00–1.07× | — | 0 / 0 / 0 |
| sign-27 | SQIsignTriangle | 4 / 4 | 3 | 1.02–1.08× | — | 0 / 0 / 0 |
| sign-28 | SYDO | 6 / 6 | 5 | 1.01–1.23× | 1.05× | 0 / 0 / 0 |
| sign-29 | Tins | 3 / 3 | 2 | 1.00–1.01× | 1.24× | 0 / 0 / 0 |
| sign-30 | TRINE | 4 / 6 | 4 | 1.06–1.15× | — | 0 / 2 / 0 |
| sign-31 | TSUOV | 3 / 3 | 3 | 1.10× | 1.09–1.13× | 0 / 0 / 0 |
| sign-32 | UVW signature | 0 / 3 | 0 | — | — | 0 / 3 / 0 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | 3 / 3 | 3 | 3.15–19.44× | — | 0 / 0 / 0 |
| sign-34 | YuanYang.DSA | 3 / 3 | 3 | 1.10–1.16× | — | 0 / 0 / 0 |

### 哈希

| 编号 | 算法 | 已测 / 全部参数 | 有收益参数 | 参考实现对照加速 | 已发布增量加速 | 待补 / 排除 / 受限 |
|---|---|---:|---:|---:|---:|---:|
| hash-01 | AFS-TrEDM | 3 / 3 | 3 | 2.25–3.48× | — | 0 / 0 / 0 |
| hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | 3 / 3 | 3 | 3.12–3.72× | — | 0 / 0 / 0 |
| hash-03 | C Hash | 2 / 2 | 2 | 30.45–30.86× | — | 0 / 0 / 0 |
| hash-04 | CHAMP | 2 / 2 | 2 | 5.44–7.16× | — | 0 / 0 / 0 |
| hash-05 | Cryptographic Hash Algorithm uHash | 3 / 3 | 3 | 5.85–6.61× | — | 0 / 0 / 0 |
| hash-06 | Cuishen | 3 / 3 | 3 | 2.12–2.28× | — | 0 / 0 / 0 |
| hash-07 | Dragon Hash Family | 6 / 6 | 6 | 1.20–12.29× | — | 0 / 0 / 0 |
| hash-08 | Duet | 3 / 3 | 3 | 1.74–3.72× | — | 0 / 0 / 0 |
| hash-09 | Eijen Hash Function | 5 / 5 | 5 | 1.11–1.15× | — | 0 / 0 / 0 |
| hash-10 | FEILIAN | 3 / 3 | 3 | 1.06–1.07× | — | 0 / 0 / 0 |
| hash-11 | Garnet | 8 / 8 | 8 | 2.50–2.77× | — | 0 / 0 / 0 |
| hash-12 | Iphe | 3 / 3 | 3 | 8.75–9.79× | — | 0 / 0 / 0 |
| hash-13 | JuziHash | 2 / 2 | 2 | 7.46–7.72× | — | 0 / 0 / 0 |
| hash-14 | Laurus | 4 / 4 | 4 | 1.79–1.82× | — | 0 / 0 / 0 |
| hash-15 | Litchi | 4 / 4 | 4 | 1.78–1.88× | — | 0 / 0 / 0 |
| hash-16 | LLH | 4 / 4 | 4 | 1.13–1.64× | — | 0 / 0 / 0 |
| hash-17 | MasterCube | 3 / 3 | 3 | 4.47–6.59× | — | 0 / 0 / 0 |
| hash-18 | Megascon Hash Function | 10 / 10 | 10 | 3.81–4.12× | — | 0 / 0 / 0 |
| hash-19 | MoFang Hash Function | 6 / 6 | 6 | 1.33–2.20× | — | 0 / 0 / 0 |
| hash-20 | Mozi Hash Function | 10 / 10 | 10 | 2.63–3.09× | — | 0 / 0 / 0 |
| hash-21 | Neulaser | 3 / 3 | 3 | 1.90–2.33× | — | 0 / 0 / 0 |
| hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | 3 / 3 | 3 | 4.64–6.57× | — | 0 / 0 / 0 |
| hash-23 | QILIN | 3 / 3 | 3 | 6.13–6.33× | — | 0 / 0 / 0 |
| hash-24 | QuantaSylva Hash | 3 / 3 | 3 | 6.04–8.58× | — | 0 / 0 / 0 |
| hash-25 | TaiChi | 3 / 3 | 3 | 4.14–4.60× | — | 0 / 0 / 0 |
| hash-26 | The Hash Function CHIME | 2 / 2 | 2 | 2.24–2.27× | — | 0 / 0 / 0 |
| hash-27 | The Vedak Hash Function Family | 3 / 3 | 3 | 2.24–2.44× | — | 0 / 0 / 0 |
| hash-28 | The XRH-1 Hash Function | 0 / 3 | 0 | — | — | 3 / 0 / 0 |
| hash-29 | The XRH-2 Hash Function | 0 / 3 | 0 | — | — | 3 / 0 / 0 |
| hash-30 | The ZC-DM Hash Function | 6 / 6 | 6 | 1.14–1.26× | 1.19× | 0 / 0 / 0 |
| hash-31 | The ZC-DMC Hash Function | 6 / 6 | 6 | 1.24–1.33× | — | 0 / 0 / 0 |
| hash-32 | The ZC-EDMC Hash Function | 6 / 6 | 6 | 1.14–1.33× | 1.15× | 0 / 0 / 0 |
| hash-33 | Thunder Hash Family | 6 / 6 | 6 | 5.51–6.61× | 1.05–1.11× | 0 / 0 / 0 |
| hash-34 | WChain Hash Function | 2 / 2 | 2 | 1.16–1.19× | — | 0 / 0 / 0 |
| hash-35 | Wish Hash Function | 2 / 2 | 2 | 42.11–72.04× | — | 0 / 0 / 0 |

### 密钥交换

| 编号 | 算法 | 已测 / 全部参数 | 有收益参数 | 参考实现对照加速 | 已发布增量加速 | 待补 / 排除 / 受限 |
|---|---|---:|---:|---:|---:|---:|
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | 3 / 3 | 3 | 2.87–4.98× | — | 0 / 0 / 0 |
| kex-02 | AFS-KEX | 3 / 3 | 3 | 1.43–2.27× | — | 0 / 0 / 0 |
| kex-03 | CreTAKE | 25 / 25 | 25 | 1.28–2.37× | — | 0 / 0 / 0 |
| kex-04 | DKEX (Ding Key Exchange) | 3 / 3 | 3 | 1.79–2.09× | — | 0 / 0 / 0 |
| kex-05 | Loom | 3 / 3 | 3 | 1.41–1.48× | — | 0 / 0 / 0 |
| kex-06 | MAMBA-NIKE | 5 / 5 | 5 | 10.84–16.31× | — | 0 / 0 / 0 |
| kex-07 | NEV-AKE | 9 / 9 | 9 | 1.04–1.50× | — | 0 / 0 / 0 |
| kex-08 | NIIKE | 0 / 2 | 0 | — | — | 2 / 0 / 0 |
| kex-09 | TriQ-KEX | 4 / 4 | 4 | 7.91–10.34× | — | 0 / 0 / 0 |

## 剩余项与验收状态

**当前监督范围**：按用户要求，UVW 签名与 UVW-KEM 均排除后续测试、优化和性能测量。下面的覆盖统计保留已有数据，待补数量仅表示历史数据缺口。

**尚未进入优化性能表的 5 个候选**：UVW signature、Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism、NIIKE、The XRH-1 Hash Function、The XRH-2 Hash Function。全量参数中还有 28 组参考测试通过但待补优化数据，5 组排除、4 组受限。

| 候选 | 待补参数 | 排除参数 | 受限参数 |
|---|---:|---:|---:|
| sign-05 · Chinith | 13 | 0 | 0 |
| sign-19 · Phoenix | 4 | 0 | 4 |
| sign-30 · TRINE | 0 | 2 | 0 |
| sign-32 · UVW signature | 0 | 3 | 0 |
| kem-32 · Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | 3 | 0 | 0 |
| kex-08 · NIIKE | 2 | 0 | 0 |
| hash-28 · The XRH-1 Hash Function | 3 | 0 | 0 |
| hash-29 · The XRH-2 Hash Function | 3 | 0 | 0 |

**组件优化待完整算法验收**：ReSolveD 的 GF384 全乘为 27.89–29.48×、GF384×GF64 为 58.53–59.97×、VOLE 为 3.72–3.87×；TRINE-256 的矩阵乘为 9.39–9.58×、矩阵向量乘为 4.24–4.25×、转置矩阵向量乘为 8.25–8.28×。以上为组件结果，端到端表保留此前发布数据。

[ReSolveD 组件证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/components/sign-21/README.md) · [TRINE 组件证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/components/sign-30/README.md)

**近期已验收并发布**：YuanYang-1024、YuanYang-2048、Vedak-1024、Thunder-1024、BiT-512、TSUOV_512，以及 Thunder-XOF-256 / 384 / 512。各项实际对照范围和收益见参数表；三组 XOF 通过整字节输出批量复制减少逐位处理开销，每侧 30×3 样本，每样本重复256次并保留未归一化耗时。

**本批已替换回退参数**：LLH-256 / 512、MoFang-256 / 512 / 256-XOF。LLH 恢复 C 轮函数并按完整块吸收消息；MoFang 恢复 C 压缩路径并保留批量小端消息读取。每侧均为 30×3 样本，每个样本重复256次。完整 API、独立整数模型、生成 KAT、ABI、普通 O2 独立重建和实际工作区重建均通过；此前对应表行、源码和六份成对原始测量已归档。

| 参数 | 均值耗时降低（参考实现对照） | 中位数耗时降低 | 当前均值（µs） |
|---|---:|---:|---:|
| LLH-256 | 19.87% | 19.12% | 0.259579 |
| LLH-512 | 11.25% | 11.21% | 0.255049 |
| MoFang-256 | 32.02% | 30.06% | 0.074309 |
| MoFang-512 | 25.69% | 25.36% | 0.083554 |
| MoFang-256-XOF | 25.04% | 24.50% | 0.088585 |

**本批已验收并替换原表**：Phoenix-SHAKE 四组通过 rho/pi 交替寄存器与 chi 原位计算减少复制指令；CEDRUSC-256f 对四条 WOTS 链批量执行 SM3。每组同时测量参考实现、冻结的此前优化实现和新实现，每方 30×3 样本。完整 API/随机数状态、100组生成 KAT、整数模型、ABI、独立 O2 重建及实际工作区复核均通过；此前表行、源码与原始测量保留在证据包。

| 参数 | 相对此前优化实现均值耗时降低 | 中位数耗时降低 | 相对参考实现均值耗时降低 | 证据 |
|---|---:|---:|---:|---|
| Phoenix-SHAKE-128f | 5.51% | 6.17% | 6.23% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/phoenix-shake-128f-compact-chi/README.md) |
| Phoenix-SHAKE-192f | 8.61% | 8.59% | 7.64% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/phoenix-shake-192f-compact-chi/README.md) |
| Phoenix-SHAKE-256f | 11.44% | 11.80% | 12.85% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/phoenix-shake-256f-compact-chi/README.md) |
| Phoenix-SHAKE-384f | 12.73% | 13.46% | 20.99% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/phoenix-shake-384f-compact-chi/README.md) |
| CEDRUSC-256f | 45.97% | 45.89% | 44.71% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cedrusc-256f-batch-wots/README.md) |

## 新增已验收优化

Phoenix 继续优化 Keccak 轮函数的指令与寄存器调度；CEDRUSC 与 CEDRUSALPHA 对独立 WOTS 链批量执行普通 SM3。每组均采用参考实现、冻结的此前优化实现和新实现三方同批测量，每方 30×3 样本。完整 API、随机数状态、100组生成 KAT、独立整数模型、ABI、普通 O2 重建和实际工作区复核均通过，原表对应数据已替换，此前证据保留。

| 参数 | 相对此前优化实现均值耗时降低 | 中位数耗时降低 | 相对参考实现均值耗时降低 | 证据 |
|---|---:|---:|---:|---|
| ReSolveD-alpha-160s | 95.14% | 95.22% | 95.18% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/resolved-alpha-160s-field-aes/README.md) |
| ReSolveD-alpha-256s | 96.23% | 96.25% | 96.24% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/resolved-alpha-256s-field-aes/README.md) |
| Phoenix-SHAKE-128f | 14.17% | 14.30% | 18.70% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/phoenix-shake-128f-fused-theta/README.md) |
| Phoenix-SHAKE-192f | 13.65% | 13.25% | 21.00% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/phoenix-shake-192f-fused-theta/README.md) |
| Phoenix-SHAKE-256f | 13.17% | 13.09% | 23.97% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/phoenix-shake-256f-fused-theta/README.md) |
| Phoenix-SHAKE-384f | 11.93% | 11.90% | 28.32% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/phoenix-shake-384f-fused-theta/README.md) |
| CEDRUSALPHA-160f | 46.80% | 46.84% | 44.83% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cedrusalpha-160f-batch-wots/README.md) |
| CEDRUSALPHA-160s | 48.92% | 48.87% | 47.58% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cedrusalpha-160s-batch-wots/README.md) |
| CEDRUSALPHA-256s | 46.19% | 46.10% | 44.28% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cedrusalpha-256s-batch-wots/README.md) |
| CEDRUSALPHA-256f | 44.05% | 44.39% | 41.74% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cedrusalpha-256f-batch-wots/README.md) |
| CEDRUSALPHA-384f | 47.49% | 47.34% | 64.08% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cedrusalpha-384f-batch-wots/README.md) |
| CEDRUSC-384s | 44.28% | 44.57% | 61.76% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cedrusc-384s-batch-wots/README.md) |
| CEDRUSALPHA-384s | 46.41% | 46.26% | 62.70% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cedrusalpha-384s-batch-wots/README.md) |
| CEDRUSC-384f | 17.54% | 16.70% | 72.08% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cedrusc-384f-leaf-prefix-wots/README.md) |
| CEDRUSALPHA-512f | 55.48% | 55.52% | 69.26% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cedrusalpha-512f-seed-prefix-wots/README.md) |
| CEDRUSALPHA-512s | 15.45% | 16.21% | 67.76% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cedrusalpha-512s-seed-prefix-wots/README.md) |
| CEDRUSC-512f | 4.90% | 7.93% | 71.44% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cedrusc-512f-partial-batch-wots/README.md) |
| CEDRUSC-160f | 2.50% | 1.69% | 44.47% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cedrusc-160f-cached-words-wots/README.md) |
| CEDRUSC-160s | 1.50% | 1.60% | 41.65% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cedrusc-160s-cached-words-wots/README.md) |
| Phoenix-SHAKE-128s | 19.54% | 20.08% | 19.59% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/phoenix-shake-128s-fused-shake/README.md) |
| Phoenix-SHAKE-192s | 21.27% | 21.50% | 21.18% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/phoenix-shake-192s-fused-shake/README.md) |
| Phoenix-SHAKE-256s | 24.10% | 24.35% | 24.46% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/phoenix-shake-256s-fused-shake/README.md) |
| CEDRUSC-256s | 2.55% | 2.74% | 40.87% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/cedrusc-256s-partial-batch-wots/README.md) |

## 哈希算法已验收优化

采用参考实现、冻结的此前优化实现和新实现三方轮换同批测量，每方 30×3 样本。均值与中位数相对两组对照均降低至少 1%，CPU 两项统计均改善；正确性、ABI、实际工作区重建与封存证据核验通过。

| 参数 | 相对此前实现均值耗时降低 | 中位数耗时降低 | 相对参考实现均值耗时降低 | 中位数耗时降低 | 证据 |
|---|---:|---:|---:|---:|---|
| Eijen-1024 | 5.32% | 5.40% | 13.31% | 12.94% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/eijen-1024-direct-blocks/README.md) |
| Eijen-256 | 4.18% | 4.72% | 11.14% | 11.68% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/eijen-256-direct-blocks/README.md) |
| Eijen-384 | 10.00% | 5.02% | 11.81% | 11.45% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/eijen-384-direct-blocks/README.md) |
| Eijen-512 | 3.99% | 3.91% | 11.14% | 11.11% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/eijen-512-direct-blocks/README.md) |
| Eijen-768 | 3.29% | 4.97% | 9.77% | 11.51% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/eijen-768-direct-blocks/README.md) |
| LLH-1024 | 6.99% | 6.86% | 38.86% | 38.95% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/llh-1024-direct-blocks/README.md) |
| LLH-512 | 1.95% | 1.88% | 11.25% | 11.21% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/llh-512-direct-blocks/README.md) |
| LLH-768 | 9.52% | 8.53% | 26.23% | 25.77% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/llh-768-direct-blocks/README.md) |
| MoFang-1024 | 16.13% | 16.13% | 53.47% | 53.35% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/mofang-1024-direct-blocks/README.md) |
| MoFang-256 | 24.53% | 21.52% | 32.02% | 30.06% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/mofang-256-direct-blocks/README.md) |
| MoFang-256-XOF | 19.44% | 19.20% | 25.04% | 24.50% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/mofang-256-xof-direct-blocks/README.md) |
| MoFang-512 | 15.15% | 15.30% | 25.69% | 25.36% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/mofang-512-direct-blocks/README.md) |
| MoFang-768 | 16.13% | 15.41% | 54.55% | 54.48% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/mofang-768-direct-blocks/README.md) |
| MoFang-768-XOF | 7.59% | 7.28% | 39.96% | 39.38% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/mofang-768-xof-direct-blocks/README.md) |

## MOZI 三输入异或融合

六处 GF(16) 矩阵异或链采用 EOR3 指令。共享汇编的十组参数全部通过完整 Hash/XOF API 验收，每组参考、冻结此前汇编和候选各 90 个样本。独立模型、ABI、保护页、重叠、RNG、生成 KAT、编译依赖及主工程重建核验通过，最终表已替换，旧测量证据保留。

| 参数 | 相对此前汇编均值耗时降低 | 中位数耗时降低 | 证据 |
|---|---:|---:|---|
| MOZI-1024 | 4.59% | 3.39% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/mozi-1024-fused-xor/README.md) |
| MOZI-384 | 6.00% | 2.17% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/mozi-384-fused-xor/README.md) |
| MOZI-384-XOF-1024 | 2.90% | 2.39% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/mozi-384-xof-1024-fused-xor/README.md) |
| MOZI-384-XOF-2048 | 2.19% | 2.67% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/mozi-384-xof-2048-fused-xor/README.md) |
| MOZI-384-XOF-256 | 3.51% | 3.31% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/mozi-384-xof-256-fused-xor/README.md) |
| MOZI-512 | 3.44% | 2.91% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/mozi-512-fused-xor/README.md) |
| MOZI-512-XOF-1024 | 4.09% | 2.87% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/mozi-512-xof-1024-fused-xor/README.md) |
| MOZI-512-XOF-2048 | 2.73% | 3.17% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/mozi-512-xof-2048-fused-xor/README.md) |
| MOZI-512-XOF-256 | 11.02% | 2.63% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/mozi-512-xof-256-fused-xor/README.md) |
| MOZI-768 | 5.54% | 3.21% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/mozi-768-fused-xor/README.md) |

## QSH 批量构造填充块

批量复制消息片段并插入位填充和长度字段，再按字读取，减少逐字节构造开销。三组参数全部通过完整 Hash API 验收，每组参考、冻结当前与候选各 90 个样本，每样本重复 256 次调用。独立模型、块边界、保护页、重叠、ABI、RNG、生成 KAT、编译依赖和主工程重建核验通过。最终表已替换；previous 保留各参数完整前次发布证据包。

| 参数 | 相对此前实现均值耗时降低 | 中位数耗时降低 | 证据 |
|---|---:|---:|---|
| QSH-1024 | 11.51% | 11.24% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/qsh-1024-padded-blocks/README.md) |
| QSH-512 | 8.17% | 7.06% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/qsh-512-padded-blocks/README.md) |
| QSH-768 | 10.03% | 8.42% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/qsh-768-padded-blocks/README.md) |

## QILIN 部分尾块直接吸收

仅吸收实际消息字与填充标记，省去完整零填充缓冲区和空字异或。三组参数全部通过完整 Hash API 验收，每组参考、冻结当前与候选各 90 个样本，每样本重复 256 次调用。独立模型、块边界、保护页、重叠、ABI、RNG、生成 KAT、编译依赖和主工程重建核验通过。最终表已替换；previous 保留各参数完整前次发布证据包。

| 参数 | 相对此前实现均值耗时降低 | 中位数耗时降低 | 证据 |
|---|---:|---:|---|
| QILIN-1024 | 2.34% | 1.67% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/qilin-1024-partial-block/README.md) |
| QILIN-512 | 4.57% | 4.39% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/qilin-512-partial-block/README.md) |
| QILIN-768 | 3.19% | 3.03% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/qilin-768-partial-block/README.md) |

## CHAMP 12 位窗口矩阵乘法

每三个完整字节用两个 12 位窗口处理，首窗口直接初始化矩阵，减少完整消息的矩阵乘法次数。CHAMP-512/1024 均通过完整 Hash API 验收，每组参考、冻结当前与候选各 90 个样本，每样本重复 256 次调用。独立大整数模型、96 种消息长度、保护页、重叠、ABI、RNG、生成 KAT、编译依赖和主工程重建核验通过。previous 保存完整首字节优化证据及其九份原始测量，并绑定此前发布源码与当前构建。新增表分别占 256/512 KiB，首次调用构造 4096 项；性能收益对应不含一次性建表的 56 字节热调用。

| 参数 | 相对此前实现均值耗时降低 | 中位数耗时降低 | 证据 |
|---|---:|---:|---|
| CHAMP-1024 | 14.84% | 15.82% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/champ-1024-window12/README.md) |
| CHAMP-512 | 11.03% | 9.53% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/champ-512-window12/README.md) |

## Vedak 四路交错 S-box 查表

每次处理四个独立 16 字节向量，交错执行 nibble 查表，循环从 20 次降为 5 次，并用 LDP/STP 访问恰好 40 个状态字。三组参数全部通过完整 Hash API 验收，每组参考、冻结当前与候选各 90 个样本，每样本重复 256 次调用。独立整数模型、块边界、保护页、重叠、ABI、RNG、生成 KAT、编译依赖和主工程重建核验通过。previous 保存完整此前发布证据及其九份原始测量，并绑定此前发布源码与冻结当前构建。收益对应本机 56 字节完整 API 负载。

| 参数 | 相对此前实现均值耗时降低 | 中位数耗时降低 | 证据 |
|---|---:|---:|---|
| Vedak-1024 | 10.04% | 9.14% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/vedak-1024-sboxfour/README.md) |
| Vedak-512 | 8.47% | 8.76% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/vedak-512-sboxfour/README.md) |
| Vedak-768 | 8.78% | 7.34% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/vedak-768-sboxfour/README.md) |

## ZC 新增汇编覆盖

完整 Hash API 采用参考、冻结当前对照、候选三方轮换测量，各 90 个样本。新增覆盖的当前对照是精确参考模块；完整输出、独立整数模型、接口边界、DRNG、ABI、生成 KAT、父级重建、编译依赖及实际主仓库验证通过。

| 参数 | 均值耗时降低 | 中位数耗时降低 | 证据 |
|---|---:|---:|---|
| WChain-V1-512 | 13.93% | 15.21% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/wchain-v1-512-new-coverage/README.md) |
| WChain-V2-1024 | 15.79% | 5.43% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/wchain-v2-1024-new-coverage/README.md) |
| ZC-DM-1280-1024 | 20.49% | 24.84% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc-dm-1280-1024-new-coverage/README.md) |
| ZC-DM-1280-768 | 17.12% | 17.37% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc-dm-1280-768-new-coverage/README.md) |
| ZC-DM-1536-1024 | 18.63% | 17.67% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc-dm-1536-1024-new-coverage/README.md) |
| ZC-DM-1536-512 | 12.11% | 12.02% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc-dm-1536-512-new-coverage/README.md) |
| ZC-DM-1536-768 | 16.08% | 17.19% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc-dm-1536-768-new-coverage/README.md) |
| ZC-DMC-1280-1024 | 25.04% | 25.09% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc-dmc-1280-1024-new-coverage/README.md) |
| ZC-DMC-1280-512 | 23.88% | 23.50% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc-dmc-1280-512-new-coverage/README.md) |
| ZC-DMC-1280-768 | 22.92% | 23.13% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc-dmc-1280-768-new-coverage/README.md) |
| ZC-DMC-1536-1024 | 21.80% | 21.57% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc-dmc-1536-1024-new-coverage/README.md) |
| ZC-DMC-1536-512 | 19.47% | 20.21% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc-dmc-1536-512-new-coverage/README.md) |
| ZC-DMC-1536-768 | 22.53% | 22.40% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc-dmc-1536-768-new-coverage/README.md) |
| ZC-EDMC-1280-1024 | 24.66% | 25.10% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc-edmc-1280-1024-new-coverage/README.md) |
| ZC-EDMC-1280-768 | 17.20% | 17.11% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc-edmc-1280-768-new-coverage/README.md) |
| ZC-EDMC-1536-1024 | 18.57% | 18.14% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc-edmc-1536-1024-new-coverage/README.md) |
| ZC-EDMC-1536-512 | 12.42% | 10.74% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc-edmc-1536-512-new-coverage/README.md) |
| ZC-EDMC-1536-768 | 16.37% | 16.55% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc-edmc-1536-768-new-coverage/README.md) |

**ZC 1536 中间尝试**：基础 NEON 九项均为 HOLD；源码与原始测量已封存。[尝试记录](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc1536-basic-neon-attempt/README.md)。


**ZC 1536 中间尝试**：SHA3 指令合并八项 HOLD、一项达到测量门槛；源码与原始测量已封存。[尝试记录](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc1536-sha3-fused-attempt/README.md)。


**ZC 1536 中间尝试**：寄存器轮换五项 HOLD、四项达到测量门槛；源码与原始测量已封存。[尝试记录](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/zc1536-banked-rho-attempt/README.md)。


## PolarLAC 整段 NTT 与 SM3

POLARLAC-Light 完整 KEM 的平均耗时降低 41.47%，中位数降低 37.56%。三方轮换各 90 个样本；完整 API、随机数状态、变换整数模型、SM3/XOF 差分、ABI、100 条生成 KAT、父级与实际仓库重建、编译依赖和封存证据验证通过。NTT-only HOLD 的源码和原始测量完整保留。[完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/polarlac-light-new-coverage/README.md)。


## PolarLAC 其余参数

各参数采用独立头文件，复用 SM3 汇编、XOF 前缀与批量 DRNG；128 另复用整段 NTT。
每组通过完整 KEM 输出和随机数状态逐字节对照、密文逐字节篡改、NULL/长度错误、SM3/XOF/DRNG 差分、ABI、100 条生成 KAT、父级及实际仓库重建和独立证据复算。

| 参数 | 完整 KEM 均值降低 | 中位数降低 | 证据 |
| --- | ---: | ---: | --- |
| POLARLAC-128 | 45.97% | 44.53% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/polarlac-128-new-coverage/README.md) |
| POLARLAC-512 | 54.43% | 54.17% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/polarlac-512-new-coverage/README.md) |
| POLARLAC-512-Star | 51.45% | 50.04% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/polarlac-512-star-new-coverage/README.md) |


## PolarLAC 大参数整段变换优化

保留此前 SM3/XOF/DRNG 优化，加入参数独立的整段 NTT/INTT。三方轮换各 90 个完整 KEM 样本；相对参考和冻结当前，墙钟均值与中位数均降低至少 1%，CPU 均改善。完整 API、整数模型、ABI、生成 KAT、父级及实际仓库重建与独立证据复算通过，原表数据直接替换，原证据保留。

| 参数 | 相对此前均值降低 | 中位数降低 | 相对参考均值降低 | 中位数降低 | 证据 |
| --- | ---: | ---: | ---: | ---: | --- |
| POLARLAC-256 | 3.77% | 4.89% | 35.93% | 38.26% | [完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/polarlac-256-whole-refinement/README.md) |


**PolarLAC 大参数整段变换 HOLD**：512 与 512-Star 未达到相对冻结 SM3 优化版本的均值和中位数同时降低至少 1% 的门槛；正式实现保留原数据，候选源码、完整 API 检查和三方原始样本已封存。[试验记录](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/polarlac-large-whole-hold/README.md)。


**NIIKE-128 算术调度 HOLD**：整数模型、参考代表元、原地运算、页面边界与 ABI 检查通过；短算术测量墙钟均值耗时增加 42.82%，中位数增加 47.00%，未进入完整协议验证和正式表。[试验记录](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/niike128-field-schedule-hold/README.md)。


**QCTM128 批量乘加 HOLD**：独立整数模型、原地运算、非对齐访问、页面边界和 ABI 检查通过；短算术测量均值降低 0.23%、中位数降低 2.00%，均值未达门槛，未进入完整 KEM 测试和正式表。[试验记录](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/qctm128-row-kernel-hold/README.md)。


## Phoenix-SM3-128f 内部压缩汇编

完整签名 API 相对此前优化实现均值耗时降低 4.99%，中位数降低 5.23%；相对参考分别降低 5.19%、5.55%。三方各90个样本、完整密钥和签名/随机数状态对照、独立整数/增量/MGF1模型、页面/重叠/ABI、100条生成KAT、父级与实际仓库重建、编译依赖和独立证据复算均通过。原表四行直接替换，原始两份测量与源码已封存。[完整证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/phoenix-sm3-128f-compression/README.md)。


**Phoenix 展开与寄存器重排试验 HOLD**：四组完成独立模型、ABI、100组生成 KAT、完整 API 与同批三方测量，部分参数未满足端到端均值、中位数同时降低至少 1% 的门槛。共享汇编保留已验收的 theta 版本；试验数据与工作流保存在缓存。


**CEDRUSC-160f 打包试验 HOLD**：相对此前优化实现端到端均值耗时降低 0.26%，中位数降低 1.52%，未达到双墙钟指标均降低至少 1% 的门槛。正确性与同批三方测量完成，主表保留已验收实现，试验证据保存在缓存。


**CEDRUSC-160s 部分链批处理试验 HOLD**：相对此前优化实现端到端均值耗时降低 0.83%，中位数降低 0.58%，未满足验收门槛；主表保留已验收实现，完整试验证据保存在缓存。


**CEDRUSALPHA-160s 部分链批处理试验 HOLD**：相对此前优化实现端到端均值耗时降低 0.41%，中位数降低 0.47%，未满足验收门槛；主表保留已验收实现，完整试验证据保存在缓存。


**CEDRUSALPHA-256s 部分链批处理试验 HOLD**：相对此前优化实现端到端均值耗时降低 0.99%，中位数降低 0.60%，未满足验收门槛；主表保留已验收实现，完整试验证据保存在缓存。


**此前试验 HOLD**：MoFang-256 混合通用寄存器 / SIMD 方案、LLH-256 四通道 table gather 方案均通过正确性验证，但性能未达门槛，证据保留在缓存，主表采用上述已验收路径。

**HOLD**：QCTM-128 均值 / 中位数仅降低约 0.88% / 0.67%；NIIKE-128 约回退 39.05% / 39.45%。POLARLAC-Light 的早期蝶形及 NTT-only 尝试、WChain-V1-512 的早期单轮尝试均为 HOLD，后续完整实现以当前发布证据为准。早期 ZC-DMC-1280-512 尝试为 HOLD，该参数后续实现已验收。

**HOLD 新试验**：TRINE-128 的两组参数未达到双墙钟指标至少降低1%的门槛；Thunder-XOF-256 仅替换旋转函数的试验也未达到门槛，已保留证据。Chinith-128f tight 的中断批次仍缺少最终验收结论。

## 当前表中的回退参数

以下为该批已保存测量的均值、中位数均回退；小幅变化和低样本条目需要结合批次波动复核。具体参数及变化幅度见下表。

| 参数 | 均值耗时增加 | 中位数耗时增加 | 每方样本数 |
|---|---:|---:|---:|
| SQISign2Dsquare-Level1-eff_uncompressed | 1.14% | 0.59% | 90 |
| SQISign2Dsquare-Level1-sec_uncompressed | 0.77% | 0.99% | 90 |
| SQISign2Dsquare-Level2-eff_uncompressed | 2.46% | 2.21% | 90 |
| Phoenix-SHAKE-512s | 0.11% | 0.50% | 5 |
| Phoenix-SM3-256s | 0.44% | 1.89% | 5 |

**Vedak 固定缓冲区逐块吸收试验 HOLD**：三组正确性与完整 API 测量通过复核，Vedak-1024 相对此前实现墙钟均值降低 -0.01%、中位数降低 0.27%，未满足全部参数共同门槛。主工程保持此前已采用实现，27 份原始测量和独立审计已封存。[试验证据](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/evidence/vedak-blockstream-api-attempt/decision.json)


## 数据与核验

本次核验 2200 份成对原始测量数据 SHA256 并重算端到端统计，另核验 1185 份父级证据原始数据哈希；552 组当前参数均匹配证据中的均值、中位数，允许误差为 CSV 六位小数舍入。核验发现差异数为 0。后续发布包的核验范围、输入指纹记录情况及对照关系在参数 CSV 中逐项列明。

算法表覆盖 119 个唯一候选，参数表覆盖 589 个唯一候选 / 参数组合。参数表同时保留参考测量耗时与成对对照耗时；加速比采用成对对照耗时。

[全部候选清单](file:///Users/bytedance/dev/PQForge/metadata/ngcc/candidates.json) · [参考原始数据](file:///Users/bytedance/dev/PQForge/benchmarks/data/aarch64/performance.json) · [当前优化性能表](file:///Users/bytedance/dev/PQForge/benchmarks/ngcc-opt-aarch64/comparison.csv)

[算法汇总 CSV](algorithms.csv) · [全部参数 CSV](parameters.csv) · [核验摘要](audit.json)
