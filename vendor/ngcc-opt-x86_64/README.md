# x86_64 优化源码

[English](README-en.md)

候选编号与算法名称见 [完整索引](../CANDIDATES.md)。本目录的 `kem-35/avx2/` 对应 **Scloud+**，其基线在 [ngcc/kem-35](../ngcc/kem-35)。

目标为 64 位 x86 架构。`kem-35/avx2/` 包含现有 Scloud+ AVX2 内核。AES 后端要求 AVX2、AES-NI、BMI2 和 POPCNT，以及向量寄存器状态所需的 OSXSAVE/XCR0 支持。CMake 使用 `-mavx2 -mbmi2 -mpopcnt -maes`；运行时分派会检查这些能力。

通用算法代码、标量对照、参数集、KAT 输入和 PQForge 适配器共享自 `../ngcc/kem-35/`。内核输入保留原始字节和声明；`upstream.json` 记录其来源和哈希。

新增 x86_64 实现应放在相应 NGCC 候选编号下，使用独立后端目录并明确所需扩展。目录名标识架构；每个后端定义其指令要求。
