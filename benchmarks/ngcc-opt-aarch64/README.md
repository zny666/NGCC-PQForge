# AArch64 算法内核优化性能

对应 [vendor/ngcc-opt-aarch64](../../vendor/ngcc-opt-aarch64/) 的优化源码。[comparison.csv](comparison.csv) 当前包含 111 个候选、520 个参数、2086 行操作统计。常规测量为 30 个样本 × 3 个批次；部分长耗时档位（如 sign-12 的 Galas 512 位及若干慢速签名参数）按实测预算降为 5 个样本 × 1 个批次，`samples` 列如实反映。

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
