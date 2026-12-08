# AArch64 优化源码

[English](README-en.md)

候选编号与算法名称见 [完整索引](../CANDIDATES.md)。本目录的 `kem-35` 对应 **Scloud+**，其基线在 [ngcc/kem-35](../ngcc/kem-35)。

目标：AArch64，即本机（Apple M4 Pro）使用的 64 位执行状态。
各候选的 `implementation.json` 包含覆盖配置、汇编和胶水源码。
Scloud+ 迁移到此布局时已停用旧 `neon/` 内核；在加入统一覆盖层之前，
Scloud+ 仅从标量后端构建。

通用算法代码、标量对照、参数集、KAT 输入和 PQForge 适配器共享
`../ngcc/kem-35/` 中的实现。`upstream.json` 记录保留的导入输入及其摘要。

新 AArch64 实现应放在对应 NGCC 候选 ID 下，使用独立后端目录并明确所需扩展。
SVE/SVE2 实现必须声明自身的 ISA 和向量长度要求。
性能结果保留实测 CPU 和环境标识。
