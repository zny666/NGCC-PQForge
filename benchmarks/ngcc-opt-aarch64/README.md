# AArch64 算法内核优化性能

[优化结果汇总](SUMMARY.md) · [完整性能 CSV](comparison.csv)

PolarLAC 以 NEON 并行计算八个八系数点乘小块，保留整数转换及输入输出别名语义。
首轮测量、独立二次构建复测和实际主树验证均通过，主表采用复测的最终数据。

| 参数 | 平均耗时下降 | 中位数下降 | 完整证据 |
|---|---:|---:|---|
| POLARLAC-512 | 10.45% | 10.58% | [源码、原始样本与验证](evidence/polarlac-512-pointwise/README.md) |
| POLARLAC-512-Star | 11.06% | 10.70% | [源码、原始样本与验证](evidence/polarlac-512-star-pointwise/README.md) |

参考、当前、候选、二次构建和主树的完整生成 KAT 各含 100 条，五侧内容一致。
参考实现原有的作者向量不匹配仍存在，KAT 命令返回 2；此轮验证生成结果一致性。
PolarLAC 译码优化的局部收益未达到完整 KEM 门槛，见[未采用记录](evidence/polarlac-minsum-attempt/README.md)。
COMPASS-KEM 预解码候选在最终复测中未通过门槛，见[完整尝试记录](evidence/compass-predecode-attempt/README.md)。

COMPASS-SIG 在按需矩阵流基础上，用 NEON 转置四路 SM3 摘要并转换字节序。
四组参数均通过独立整数模型、完整 API 与随机数状态对照、完整提交 KAT、
二次构建和主仓库构建验证。主表采用独立复测结果，每方 90 个样本；
完整签名流程相对此前采用实现的耗时下降如下：

| 参数 | 平均耗时下降 | 中位数下降 | 完整证据 |
|---|---:|---:|---|
| COMPASS-SIG-128 | 3.72% | 4.39% | [源码、原始样本与验证](evidence/compass-sig-128-digest/README.md) |
| COMPASS-SIG-256 | 4.63% | 5.10% | [源码、原始样本与验证](evidence/compass-sig-256-digest/README.md) |
| COMPASS-SIG-384 | 2.44% | 2.59% | [源码、原始样本与验证](evidence/compass-sig-384-digest/README.md) |
| COMPASS-SIG-512 | 3.85% | 3.49% | [源码、原始样本与验证](evidence/compass-sig-512-digest/README.md) |

完整表核验结果与发布流程见[本轮证据](evidence/compass-digest-cohort/README.md)。
Compass 最终乘加筛选与 PolarLAC 打包尝试的未采用结果见
[后续尝试记录](evidence/focus-more-attempts/README.md)。
PolarLAC-Star 的独立 CRT 分块打包完整试验见
[未采用记录](evidence/polarlac-star-crt-attempt/README.md)。

Scloud+ 用 NEON 交错指令准备 SME 的成对矩阵输入，并保留原始行数据供回退路径使用。
十组 AES/SHAKE 参数的完整 KEM 相对此前采用实现的耗时下降如下；每方 90 个样本。
独立转置模型、整数边界、偏移、页面边界、ASan/UBSan、完整 API、随机数状态、
完整提交 KAT、二次构建和主树构建均验证通过。

| 参数 | 平均耗时下降 | 中位数下降 | 完整证据 |
|---|---:|---:|---|
| Scloudplus-128-AES-packed10 | 5.40% | 4.75% | [源码、原始样本与验证](evidence/scloudplus-128-aes-packed10-pair-transpose/README.md) |
| Scloudplus-128-SHAKE-packed10 | 1.99% | 2.09% | [源码、原始样本与验证](evidence/scloudplus-128-shake-packed10-pair-transpose/README.md) |
| Scloudplus-192-AES-packed10 | 3.49% | 4.78% | [源码、原始样本与验证](evidence/scloudplus-192-aes-packed10-pair-transpose/README.md) |
| Scloudplus-192-SHAKE-packed10 | 2.08% | 1.88% | [源码、原始样本与验证](evidence/scloudplus-192-shake-packed10-pair-transpose/README.md) |
| Scloudplus-256-AES-packed10 | 3.68% | 3.81% | [源码、原始样本与验证](evidence/scloudplus-256-aes-packed10-pair-transpose/README.md) |
| Scloudplus-256-SHAKE-packed10 | 1.81% | 1.87% | [源码、原始样本与验证](evidence/scloudplus-256-shake-packed10-pair-transpose/README.md) |
| Scloudplus-384-AES-packed10 | 8.66% | 6.49% | [源码、原始样本与验证](evidence/scloudplus-384-aes-packed10-pair-transpose/README.md) |
| Scloudplus-384-SHAKE-packed10 | 2.31% | 4.04% | [源码、原始样本与验证](evidence/scloudplus-384-shake-packed10-pair-transpose/README.md) |
| Scloudplus-512-AES-packed10 | 2.68% | 4.23% | [源码、原始样本与验证](evidence/scloudplus-512-aes-packed10-pair-transpose/README.md) |
| Scloudplus-512-SHAKE-packed10 | 1.75% | 1.80% | [源码、原始样本与验证](evidence/scloudplus-512-shake-packed10-pair-transpose/README.md) |

Scloud+ 两次筛选、PolarLAC 三元采样、Compass 签名 NTT 层融合和矩阵乘加
的中间尝试见[尝试记录](evidence/focus-experiments/README.md)，包含未采用结果及构建失败记录。
Compass 签名后续矩阵乘加筛选见[完整测量记录](evidence/compass-accumulation-attempts/README.md)。

COMPASS-KEM 在四路 SM3 矩阵流基础上，用 NEON 转置摘要并转换字节序。
完整 KAT、独立协议与数学验证、流边界和计数器回绕检查、第二次构建
及主代码树验证均通过。独立复测中，相对此前采用实现的完整 KEM 耗时下降如下：

| 参数 | 平均耗时下降 | 中位数下降 | 完整证据 |
|---|---:|---:|---|
| COMPASS-KEM-128 | 2.26% | 2.51% | [源码、原始样本与验证](evidence/compass-kem-128-digest/README.md) |
| COMPASS-KEM-256 | 4.88% | 5.68% | [源码、原始样本与验证](evidence/compass-kem-256-digest/README.md) |
| COMPASS-KEM-384 | 4.33% | 4.41% | [源码、原始样本与验证](evidence/compass-kem-384-digest/README.md) |
| COMPASS-KEM-512 | 3.76% | 3.55% | [源码、原始样本与验证](evidence/compass-kem-512-digest/README.md) |

对应 [vendor/ngcc-opt-aarch64](../../vendor/ngcc-opt-aarch64/) 的优化源码。[comparison.csv](comparison.csv) 当前包含 114 个候选、552 个参数、2168 行操作统计。常规测量为 30 个样本 × 3 个批次；部分长耗时档位（如 sign-12 的 Galas 512 位及若干慢速签名参数）按实测预算降为 5 个样本 × 1 个批次，`samples` 列如实反映。

表中数据来自 Apple M4 Pro 的实测，后端为 `AArch64_Assembly`。各条目的样本数与 KAT 验证范围按对应证据记录；常规采样为 30 个样本 × 3 个批次。表格只发布实测耗时与统计量，不标注达标状态。

后续结果应明确实际算法参数、后端和测量范围，并使用同环境的参考实现对照。当前全部候选的参考结果见 [AArch64 参考表](../ngcc/aarch64/COMPARISON.md)；测量证据见 [数据说明](../data/aarch64/README.md)，候选编号见 [名称索引](../../vendor/CANDIDATES.md)。

全部候选按同一口径接入，既有集成接口采样不作为算法内核优化结果。

组件优化数据按 `components/<候选 ID>/` 保存，包含对照统计、原始样本、
测量身份和验证摘要。当前包含 [ReSolveD GF384](components/sign-21/README.md)
的乘法、VOLE 和 ZK 结果，以及 [TRINE](components/sign-30/README.md) 的矩阵乘、
矩阵向量乘、转置矩阵向量乘和线性组合结果。组件稳定后再合并做完整算法
验收；这两批组件结果的端到端测量尚待完成，主表中的相关参数行对应
此前发布的实现。

[Selected release evidence](evidence/selected-release/archive.json), [archive manifest](evidence/selected-release/manifest.json), and [raw samples](evidence/selected-release/raw.csv).

[Octarine-128 算术优化与实测证据](evidence/octarine-128/README.md)。

[SYDO-160f 有限域优化与实测证据](evidence/sydo-160f/README.md)。

[CEDRUSC-512s FORS 优化、实测数据与验证范围](evidence/cedrusc-fors-prefix512s/README.md)。

[SHUTTLE-128 Montgomery 优化与实测证据](evidence/shuttle-128/README.md)。

[GreatWall128f AES 轮运算优化与实测证据](evidence/greatwall-128f/README.md)。

[Lynxer-160f PMULL 有限域乘法优化与实测证据](evidence/lynxer-160f/README.md)。

[Tins128 NEON 条件加法优化与实测证据](evidence/tins-128/README.md)。

[Cheetah128 十位窗口采样优化与实测证据](evidence/cheetah-128/README.md)。

[WeaverKEM-128 NEON NTT 优化与实测证据](evidence/weaver-128/README.md)。

[BW_KEM_C128 NEON NTT 优化与实测证据](evidence/bw-kem-c128/README.md)。


[Vedak-512 hash evidence](evidence/vedak-512/README.md).

[Thunder-512 hash evidence](evidence/thunder-512/README.md).


[ZC-DM-1280-512 PROMOTE evidence](evidence/zcdm-1280-512/README.md).

[ZC-DMC-1280-512 HOLD evidence](evidence/zcdmc-1280-512/README.md).

[ZC-EDMC-1280-512 PROMOTE evidence](evidence/zcedmc-1280-512/README.md).

[WChain-V1-512 HOLD evidence](evidence/wchain-v1-512/README.md).


[BiT-128 PROMOTE evidence](evidence/bit-128/README.md).

[TSUOV_128 PROMOTE evidence](evidence/tsuov-128/README.md).

[POLARLAC-Light HOLD evidence](evidence/polarlac-light/README.md).

[yuanyang-512 PROMOTE evidence](evidence/yuanyang-512/README.md).


[sm4th_em_d2_128f_loose evidence](evidence/chinith-128f/README.md).

[Vedak-768 evidence](evidence/vedak-768/README.md).


[Thunder-768 evidence](evidence/thunder-768/README.md).


[BiT-256 evidence](evidence/bit-256/README.md).


[TSUOV_256 evidence](evidence/tsuov-256/README.md).


[yuanyang-1024 优化证据](evidence/yuanyang-1024/README.md)。

[Vedak-1024 优化证据](evidence/vedak-1024/README.md)。

[Thunder-1024 优化证据](evidence/thunder-1024/README.md)。

[BiT-512 优化证据](evidence/bit-512/README.md)。


[yuanyang-2048 优化证据](evidence/yuanyang-2048/README.md)。


[TSUOV_512 优化证据](evidence/tsuov-512/README.md)。


[Thunder-XOF-256 优化证据](evidence/thunder-xof-256/README.md)。


[Thunder-XOF-384 优化证据](evidence/thunder-xof-384/README.md)。


[Thunder-XOF-512 优化证据](evidence/thunder-xof-512/README.md)。


[MoFang-256 优化证据](evidence/mofang-256/README.md)。


[LLH-256 优化证据](evidence/llh-256/README.md)。


[MoFang-512 优化证据](evidence/mofang-512/README.md)。


[LLH-512 优化证据](evidence/llh-512/README.md)。


[MoFang-256-XOF 优化证据](evidence/mofang-256-xof/README.md)。


[FEILIAN512 优化证据](evidence/feilian512/README.md)。


[FEILIAN768 优化证据](evidence/feilian768/README.md)。


[Phoenix-SHAKE-384f 优化证据](evidence/phoenix-shake-384f-fused-shake/README.md)。


[CEDRUSC-256f 优化证据](evidence/cedrusc-256f-batch-wots/README.md)。


[Phoenix-SHAKE-128f 优化证据](evidence/phoenix-shake-128f-compact-chi/README.md)。


[Phoenix-SHAKE-192f 优化证据](evidence/phoenix-shake-192f-compact-chi/README.md)。


[Phoenix-SHAKE-256f 优化证据](evidence/phoenix-shake-256f-compact-chi/README.md)。


[Phoenix-SHAKE-384f 优化证据](evidence/phoenix-shake-384f-compact-chi/README.md)。


[CEDRUSC-160f 优化证据](evidence/cedrusc-160f-batch-wots/README.md)。


[Phoenix-SHAKE-128f 优化证据](evidence/phoenix-shake-128f-fused-theta/README.md)。


[Phoenix-SHAKE-192f 优化证据](evidence/phoenix-shake-192f-fused-theta/README.md)。


[Phoenix-SHAKE-256f 优化证据](evidence/phoenix-shake-256f-fused-theta/README.md)。


[Phoenix-SHAKE-384f 优化证据](evidence/phoenix-shake-384f-fused-theta/README.md)。


[CEDRUSALPHA-160f 优化证据](evidence/cedrusalpha-160f-batch-wots/README.md)。


[CEDRUSC-160s 优化证据](evidence/cedrusc-160s-batch-wots/README.md)。


[CEDRUSALPHA-160s 优化证据](evidence/cedrusalpha-160s-batch-wots/README.md)。


[CEDRUSC-256s 优化证据](evidence/cedrusc-256s-batch-wots/README.md)。


[Phoenix-SHAKE-128s 优化证据](evidence/phoenix-shake-128s-fused-shake/README.md)。


[CEDRUSALPHA-256s 优化证据](evidence/cedrusalpha-256s-batch-wots/README.md)。


[Phoenix-SHAKE-192s 优化证据](evidence/phoenix-shake-192s-fused-shake/README.md)。


[CEDRUSC-384f 优化证据](evidence/cedrusc-384f-batch-wots/README.md)。


[CEDRUSC-256s 优化证据](evidence/cedrusc-256s-partial-batch-wots/README.md)。


[CEDRUSC-160f 优化证据](evidence/cedrusc-160f-cached-words-wots/README.md)。


[CEDRUSALPHA-256f 优化证据](evidence/cedrusalpha-256f-batch-wots/README.md)。


[CEDRUSC-512f 优化证据](evidence/cedrusc-512f-partial-batch-wots/README.md)。


[CEDRUSC-384f 优化证据](evidence/cedrusc-384f-leaf-prefix-wots/README.md)。


[CEDRUSALPHA-512s 优化证据](evidence/cedrusalpha-512s-seed-prefix-wots/README.md)。


[CEDRUSALPHA-384f 优化证据](evidence/cedrusalpha-384f-batch-wots/README.md)。


[Phoenix-SHAKE-256s 优化证据](evidence/phoenix-shake-256s-fused-shake/README.md)。


[CEDRUSALPHA-512f 优化证据](evidence/cedrusalpha-512f-seed-prefix-wots/README.md)。


[CEDRUSALPHA-384s 优化证据](evidence/cedrusalpha-384s-batch-wots/README.md)。


[CEDRUSC-160s 优化证据](evidence/cedrusc-160s-cached-words-wots/README.md)。


[CEDRUSC-384s 优化证据](evidence/cedrusc-384s-batch-wots/README.md)。


[SQISign2Dsquare-Level1-eff_compressed 优化证据](evidence/sqisign2dsquare-level1-eff_compressed-public-window/README.md)。


[ReSolveD-alpha-160s 优化证据](evidence/resolved-alpha-160s-field-aes/README.md)。


[SQISign2Dsquare-Level1-sec_compressed 优化证据](evidence/sqisign2dsquare-level1-sec_compressed-public-window/README.md)。


[SQISign2Dsquare-Level2-eff_compressed 优化证据](evidence/sqisign2dsquare-level2-eff_compressed-public-window/README.md)。


[SQISign2Dsquare-Level3-eff_uncompressed 优化证据](evidence/sqisign2dsquare-level3-eff_uncompressed-public-window/README.md)。


[SQISign2Dsquare-Level2-sec_compressed 优化证据](evidence/sqisign2dsquare-level2-sec_compressed-public-window/README.md)。


[SQISign2Dsquare-Level3-sec_uncompressed 优化证据](evidence/sqisign2dsquare-level3-sec_uncompressed-public-window/README.md)。


[SQISign2Dsquare-Level3-eff_compressed 优化证据](evidence/sqisign2dsquare-level3-eff_compressed-public-window/README.md)。


[ReSolveD-alpha-256s 优化证据](evidence/resolved-alpha-256s-field-aes/README.md)。


[SQISign2Dsquare-Level3-sec_compressed 优化证据](evidence/sqisign2dsquare-level3-sec_compressed-public-window/README.md)。


[SQISign2Dsquare-Level5-eff_uncompressed 优化证据](evidence/sqisign2dsquare-level5-eff_uncompressed-public-window/README.md)。


[SQISign2Dsquare-Level5-sec_uncompressed 优化证据](evidence/sqisign2dsquare-level5-sec_uncompressed-public-window/README.md)。


[SQISign2Dsquare-Level5-eff_compressed 优化证据](evidence/sqisign2dsquare-level5-eff_compressed-public-window/README.md)。


[SQISign2Dsquare-Level5-sec_compressed 优化证据](evidence/sqisign2dsquare-level5-sec_compressed-public-window/README.md)。

[Eijen-1024 优化与验证证据](evidence/eijen-1024-direct-blocks/README.md)。

[Eijen-256 优化与验证证据](evidence/eijen-256-direct-blocks/README.md)。

[Eijen-384 优化与验证证据](evidence/eijen-384-direct-blocks/README.md)。

[Eijen-512 优化与验证证据](evidence/eijen-512-direct-blocks/README.md)。

[Eijen-768 优化与验证证据](evidence/eijen-768-direct-blocks/README.md)。

[LLH-1024 优化与验证证据](evidence/llh-1024-direct-blocks/README.md)。

[LLH-512 优化与验证证据](evidence/llh-512-direct-blocks/README.md)。

[LLH-768 优化与验证证据](evidence/llh-768-direct-blocks/README.md)。

[MoFang-1024 优化与验证证据](evidence/mofang-1024-direct-blocks/README.md)。

[MoFang-256 优化与验证证据](evidence/mofang-256-direct-blocks/README.md)。

[MoFang-256-XOF 优化与验证证据](evidence/mofang-256-xof-direct-blocks/README.md)。

[MoFang-512 优化与验证证据](evidence/mofang-512-direct-blocks/README.md)。

[MoFang-768 优化与验证证据](evidence/mofang-768-direct-blocks/README.md)。

[MoFang-768-XOF 优化与验证证据](evidence/mofang-768-xof-direct-blocks/README.md)。

[ZC-DM-1280-768 优化与验证证据](evidence/zc-dm-1280-768-new-coverage/README.md)。

[ZC-DM-1280-1024 优化与验证证据](evidence/zc-dm-1280-1024-new-coverage/README.md)。

[ZC-EDMC-1280-768 优化与验证证据](evidence/zc-edmc-1280-768-new-coverage/README.md)。

[ZC-EDMC-1280-1024 优化与验证证据](evidence/zc-edmc-1280-1024-new-coverage/README.md)。

[ZC-DMC-1280-512 优化与验证证据](evidence/zc-dmc-1280-512-new-coverage/README.md)。

[ZC-DMC-1280-768 优化与验证证据](evidence/zc-dmc-1280-768-new-coverage/README.md)。

[ZC-DMC-1280-1024 优化与验证证据](evidence/zc-dmc-1280-1024-new-coverage/README.md)。

[XRH-1 容量反馈保存尝试记录](evidence/xrh1-capacity-attempt/README.md)。

[ZC-DM-1536-512 优化与验证证据](evidence/zc-dm-1536-512-new-coverage/README.md)。

[ZC-DM-1536-768 优化与验证证据](evidence/zc-dm-1536-768-new-coverage/README.md)。

[ZC-DM-1536-1024 优化与验证证据](evidence/zc-dm-1536-1024-new-coverage/README.md)。

[ZC-DMC-1536-512 优化与验证证据](evidence/zc-dmc-1536-512-new-coverage/README.md)。

[ZC-DMC-1536-768 优化与验证证据](evidence/zc-dmc-1536-768-new-coverage/README.md)。

[ZC-DMC-1536-1024 优化与验证证据](evidence/zc-dmc-1536-1024-new-coverage/README.md)。

[ZC-EDMC-1536-512 优化与验证证据](evidence/zc-edmc-1536-512-new-coverage/README.md)。

[ZC-EDMC-1536-768 优化与验证证据](evidence/zc-edmc-1536-768-new-coverage/README.md)。

[ZC-EDMC-1536-1024 优化与验证证据](evidence/zc-edmc-1536-1024-new-coverage/README.md)。

[ZC 1536 基础 NEON 尝试记录](evidence/zc1536-basic-neon-attempt/README.md)。

[ZC 1536 SHA3 指令合并尝试记录](evidence/zc1536-sha3-fused-attempt/README.md)。

[ZC 1536 寄存器轮换尝试记录](evidence/zc1536-banked-rho-attempt/README.md)。

[XRH 寄存器布局尝试记录](evidence/xrh-register-layout-attempt/README.md)。

[WChain-V1-512 整块压缩优化与验证证据](evidence/wchain-v1-512-new-coverage/README.md)。

[POLARLAC-Light 整段 NTT 与 SM3 优化验证证据](evidence/polarlac-light-new-coverage/README.md)。

[POLARLAC-128 SM3 优化验证证据](evidence/polarlac-128-new-coverage/README.md)。 [POLARLAC-256 SM3 优化验证证据](evidence/polarlac-256-new-coverage/README.md)。 [POLARLAC-512 SM3 优化验证证据](evidence/polarlac-512-new-coverage/README.md)。 [POLARLAC-512-Star SM3 优化验证证据](evidence/polarlac-512-star-new-coverage/README.md)。

[POLARLAC-256 整段变换优化验证证据](evidence/polarlac-256-whole-refinement/README.md)。

[PolarLAC 大参数整段变换未达标试验](evidence/polarlac-large-whole-hold/README.md)。

[NIIKE-128 乘法调度未达标试验](evidence/niike128-field-schedule-hold/README.md)。 [QCTM128 批量乘加未达标试验](evidence/qctm128-row-kernel-hold/README.md)。

[Phoenix-SM3-128f 内部压缩优化证据](evidence/phoenix-sm3-128f-compression/README.md)。

[WChain-V2-1024 压缩优化与验证证据](evidence/wchain-v2-1024-new-coverage/README.md)。

[MOZI-384 三输入异或优化证据](evidence/mozi-384-fused-xor/README.md)。

[MOZI-512 三输入异或优化证据](evidence/mozi-512-fused-xor/README.md)。

[MOZI-768 三输入异或优化证据](evidence/mozi-768-fused-xor/README.md)。

[MOZI-1024 三输入异或优化证据](evidence/mozi-1024-fused-xor/README.md)。

[MOZI-384-XOF-256 三输入异或优化证据](evidence/mozi-384-xof-256-fused-xor/README.md)。

[MOZI-384-XOF-1024 三输入异或优化证据](evidence/mozi-384-xof-1024-fused-xor/README.md)。

[MOZI-384-XOF-2048 三输入异或优化证据](evidence/mozi-384-xof-2048-fused-xor/README.md)。

[MOZI-512-XOF-256 三输入异或优化证据](evidence/mozi-512-xof-256-fused-xor/README.md)。

[MOZI-512-XOF-1024 三输入异或优化证据](evidence/mozi-512-xof-1024-fused-xor/README.md)。

[MOZI-512-XOF-2048 三输入异或优化证据](evidence/mozi-512-xof-2048-fused-xor/README.md)。

[QILIN-512 XAR 优化证据](evidence/qilin-512-xar/README.md)。

[QILIN-768 XAR 优化证据](evidence/qilin-768-xar/README.md)。

[QILIN-1024 XAR 优化证据](evidence/qilin-1024-xar/README.md)。

[QSH-768 XAR 优化证据](evidence/qsh-768-xar/README.md)。

[QSH-1024 XAR 优化证据](evidence/qsh-1024-xar/README.md)。

[QSH-512 固定初始状态优化证据](evidence/qsh-512-initial-state/README.md)。

[QSH-768 固定初始状态优化证据](evidence/qsh-768-initial-state/README.md)。

[QSH-1024 固定初始状态优化证据](evidence/qsh-1024-initial-state/README.md)。

[QSH-512 批量构造填充块优化证据](evidence/qsh-512-padded-blocks/README.md)。

[QSH-768 批量构造填充块优化证据](evidence/qsh-768-padded-blocks/README.md)。

[QSH-1024 批量构造填充块优化证据](evidence/qsh-1024-padded-blocks/README.md)。

[QILIN-512 部分尾块直接吸收优化证据](evidence/qilin-512-partial-block/README.md)。

[QILIN-768 部分尾块直接吸收优化证据](evidence/qilin-768-partial-block/README.md)。

[QILIN-1024 部分尾块直接吸收优化证据](evidence/qilin-1024-partial-block/README.md)。

[CHAMP-512 首字节单位矩阵乘法消除证据](evidence/champ-512-first-byte/README.md)。

[CHAMP-1024 首字节单位矩阵乘法消除证据](evidence/champ-1024-first-byte/README.md)。

[CHAMP-512 12 位窗口矩阵乘法证据](evidence/champ-512-window12/README.md)。

[CHAMP-1024 12 位窗口矩阵乘法证据](evidence/champ-1024-window12/README.md)。

[Vedak-512 按字节复制消息填充证据](evidence/vedak-512-bytepadding/README.md)。

[Vedak-768 按字节复制消息填充证据](evidence/vedak-768-bytepadding/README.md)。

[Vedak-1024 按字节复制消息填充证据](evidence/vedak-1024-bytepadding/README.md)。

[Vedak-512 四路交错 S-box 查表证据](evidence/vedak-512-sboxfour/README.md)。

[Vedak-768 四路交错 S-box 查表证据](evidence/vedak-768-sboxfour/README.md)。

[Vedak-1024 四路交错 S-box 查表证据](evidence/vedak-1024-sboxfour/README.md)。

[PolarLAC NTT 蝶形交付证据](evidence/polarlac-ntt-cohort/README.md)。

[COMPASS-SIG-384 拒绝采样交付](evidence/compass-rejection-cohort/README.md) · [小矩阵与采样尝试原始数据](evidence/small-products-attempts/README.md)。

[Scloud+ SME 小输出乘法完整尝试](evidence/scloud-cs-sme-attempts/README.md)。

[COMPASS-KEM-512 拒绝采样交付](evidence/compass-kem-rejection-cohort/README.md) · [完整测试与失败日志](evidence/compass-kem-rejection-attempts/README.md)。

COMPASS-SIG-128 采用八系数 NEON 无穷范数检查，完整签名流程均值降低
2.43%，中位数降低 4.29%；完整作者 KAT、整数数学、API、页面边界与 ABI、
独立二次构建和实际仓库构建通过。
[源码、两轮原始样本与验证](evidence/compass-sig-128-norm/README.md)。

PolarLAC-256 采用八块并行 NEON 四次基乘法，完整 KEM 均值降低
14.97%，中位数降低 20.34%；重叠输入沿用标量顺序。完整 API、随机数状态、
整数模型、内存边界、ABI、二次构建和实际仓库构建通过。五侧生成 KAT 一致，
作者向量的既有不匹配保留。
[源码、两轮原始样本与验证](evidence/polarlac-256-quartic/README.md)。

两项收益均相对于本轮之前的优化实现；主表采用独立确认测量，
每侧 90 个样本、单线程。[范数与 Scloud+ 输出尝试完整记录](evidence/norm-squeeze-attempts/README.md)。

PolarLAC-128 二次基乘法候选通过整数、NTT、完整 API 与内存检查；
完整 KEM 首轮中位数回退，保留此前接受的实现及主表数据。
[源码、全部样本与 HOLD 记录](evidence/polarlac-quadratic-attempt/README.md)。

Scloud+ 直接点积的六组完整 KEM 未达到采纳门槛，COMPASS 四累加器平方范数
在局部测量中回退；保留已接受实现及主表数据。
[源码、完整样本与首次失败记录](evidence/dot-squared-norm-attempts/README.md)。

Scloud+ 10 位打包候选通过局部正确性与性能检查，六组完整 KEM 均为 HOLD。
[打包源码、全部样本与决定](evidence/scloud-pack10-attempt/README.md)。

Scloud+ AES-128/192 仅初始化矩阵解码需要的六字节行尾，完整 KEM
均值分别再下降 4.12%、4.11%，中位数分别下降 3.10%、3.47%。
完整 API、作者 KAT、30 组密钥与随机数状态、页面边界、ABI、干净构建、
依赖闭包和实际主树验证通过，主表采用最终两参数配置的独立确认数据。
[AES-128 完整证据](evidence/scloudplus-128-aes-packed10-rowpad/README.md) ·
[AES-192 完整证据](evidence/scloudplus-192-aes-packed10-rowpad/README.md)。
SHAKE 的第二轮均值改善不足门槛，COMPASS 舍入半差的四组完整 KEM
均未达到采纳门槛；[全部原始样本、源码与驱动失败记录](evidence/rowpad-roundhalf-attempts/README.md)完整保留。
