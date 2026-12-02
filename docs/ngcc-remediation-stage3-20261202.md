# NGCC 第三轮实现修复与向量核对

本轮已完成 Galas 随机数接口修复和回归，以及 LWR-DSA、SQIsign2D 的独立作者向量核对。完整修复仍在进行，正式性能基线尚未启动。已完成证据保存在 `metadata/ngcc/remediation-stage3.json`，原有验证记录继续保留。

## Galas

八个参数的普通密钥生成接口现使用调用方播种的模块随机数流。显式作者 KAT 辅助入口继续保留独立播种方式。

八个模块的三项回归全部通过：连续生成推进随机数流、同种子重新播种复现密钥、不同种子生成不同密钥。完整 KAT 批次仍在运行，结果收齐后再更新模块包与验证总表。

## MORNING-ATLAS（LWR-DSA）

四个参数的本机正常流程全部通过。独立下载的原始作者向量共 40 条，分别验证播种后生成的公钥、私钥、有效签名，以及原始签名验签和修改消息拒绝，全部通过。

作者文件的签名字段在有效签名之后还包含 56–128 字节尾部，长度随消息长度变化。当前比对范围是接口规定长度内的完整分离式签名。原文件和摘要均保留，原始整文件 KAT 差异继续记录。

## SQIsign2D

四个参数的本机正常流程全部通过。Level 3 原始向量文件包含 12 条记录，其中 10 条私钥长度为 676 字节，与本机 Level 3 接口要求的 900 字节不符；这些记录单独标为错误参数记录。

剩余两条正确尺寸作者记录的公钥、私钥、签名逐字节比对、原签名验签和修改消息拒绝全部通过。两条记录构成当前独立向量验证范围。

## Phoenix

本轮重新下载并核对官方发布包。主规范与当前源码仓库中的规范摘要一致；补充规范给出参数与目标安全等级的关系。主规范表 4 列出 48/64 字节节点参数，相关章节定义哈希函数输入输出长度，当前尚未找到对应 SM3 扩展的完整定义。

官方优化目录在 PRF 和树哈希中调用 `sm3_xof`，其消息随机化路径仍从 32 字节 HMAC-SM3 输出所在缓冲区复制 `SPX_N` 字节。该路径在 48/64 字节参数下包含超出实际摘要的字节。因此，直接移植优化目录尚不能解决全部一致性问题。

四个受限参数继续保持前一轮的明确错误返回。完整功能仍待解决；当前没有替换密码构造或更新原始 KAT 预期值。

## UVW 与 CTL

UVW 的完整本机正常流程验证仍在运行，本轮另启动全部三个参数的原始 KAT 核对。记录计算完成后的结果。

CTL 已有 Linux x86 模块，本机 ARM64 移植仍需补齐。参考求解器使用 binary128 实数和复数运算；现有 Linux AArch64 兼容层依赖 128 位 `long double`。本机 Clang 实测预定义宏给出 `sizeof(long double)=8`、有效精度 53 位，无法沿用该精度假设。

## 性能采样准备

原生采样工具已覆盖 KEM、签名、密钥交换和哈希四类接口，并保存原始样本、统计结果和构建摘要。队列包含 118 个保留候选。采样入口检查修复状态；当前拒绝启动正式基线。

工具编译通过，框架回归 15/15 通过。四类采样路径的实际基线验证将在修复完成后进行。

## 复现

```bash
python3 tools/repair_galas_rng.py --source <独立源码目录> --output <新账本目录>
python3 tools/test_ngcc_forum.py --source <独立源码目录> --only galas --output <随机数回归.json>
python3 tools/check_ngcc_signature_vectors.py --source <独立源码目录> --vectors <作者向量收据.json> --id sign-15 --instances lwrdsa128 lwrdsa192 lwrdsa256 lwrdsa512 --allow-signature-tail --output <LWR比对.json>
python3 tools/check_ngcc_signature_vectors.py --source <独立源码目录> --vectors <作者向量收据.json> --id sign-26 --instances SQIsign2D-lvl3 --record-parameter-splice --output <SQI比对.json>
```

作者向量收据由 `tools/fetch_ngcc_author_vectors.py` 从固定发布包生成；比对工具在使用前核对文件摘要。源代码修复工具要求新的账本目录，保留修改前后的摘要与原文件备份。
