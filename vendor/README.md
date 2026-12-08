# 随仓库提供的算法源码

[English](README-en.md)

代码、优化实现与来源清单的更新流程见 [仓库贡献与维护规则](../docs/zh/update-rule.md)。

算法名称与编号的完整对照见 [全部 119 个候选索引](CANDIDATES.md)，包含名称、编号、基线源码和已接入的架构优化源码链接。`kem`、`sign`、`kex`、`hash` 分别表示密钥封装、数字签名、密钥交换和哈希。数字部分沿用 NGCC harness 的候选标识。

常用对应为 **Scloud+ = `kem-35`**、**MAMBA-Frost = `kem-20`**。同一候选在基线与优化目录中使用同一编号，例如 `ngcc/kem-35/` 与 `ngcc-opt-aarch64/kem-35/neon/` 都对应 Scloud+。

`ngcc/` 包含全部 119 个候选的参考源码、PQForge 修复、参数表、兼容代码和各候选的 Makefile，以及四个独立命名的 Phoenix Wide v1 实验实例。目录结构如下：

```text
vendor/
  ngcc/                 候选基线源码、参数和回归测试输入
    kem-20/pqforge/      MAMBA-Frost 适配代码
    kem-35/pqforge/      Scloud+ 适配代码
  ngcc-opt-x86_64/       x86_64 优化内核，包含 Scloud+ AVX2
  ngcc-opt-aarch64/      AArch64 候选优化内核
  ngcc-opt-rva23/        RVA23 候选优化内核
```

各目标架构的优化目录按候选 ID 和后端组织，共享标量代码和参数复用 `ngcc/` 中的实现。指令扩展要求见各优化目录的说明与配置。`src/core/` 包含通用框架；候选适配代码与对应算法源码一起保存。

克隆 PQForge，安装[构建说明](../docs/zh/build.md)中的系统依赖后，即可直接构建：

```sh
python3 tools/build_ngcc.py --source vendor/ngcc --output /tmp/pqforge-ngcc-build
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel 4
ctest --test-dir build --output-on-failure
build/pqforge ngcc list vendor/ngcc
build/pqforge ngcc test vendor/ngcc/kem-01/lib/libAigis-enc1.so
```

源码快照的 `upstream.json` 记录原始仓库、固定提交和随仓库提供的各输入文件的 SHA-256；构建时核对这些摘要。作者声明与必需的预计算源码表随源码保留，生成的目标文件、库、本地源码符号链接和构建日志不纳入版本库。

Markdown 文档采用默认中文版与 `*-en.md` 英文版。清单记录两版的当前摘要，并在 `documentation_localization.original_documents` 中保留上游原文摘要；算法源码与原始提交标识保持不变。

`vendor/source-layout.json` 记录字节完全一致的文件去重、输入文件迁移和原始快照标识。Scloud+ 的 KAT 文本输入位于 `ngcc/kem-35/Implementations and Test_Vectors/Test_Vectors/`。上游特有的辅助构建文件和作者说明保留在 `ngcc/kem-35/pqforge/upstream-notes/`，用于追溯来源；PQForge 通过根目录 CMake 和各候选的 NGCC Makefile 构建。

NGCC 基线快照对应当前 589 个模块集成包的源码来源，来源记录见 `pqforge-source-promotion.json` 和 `validated-modules.json`。其中的模块摘要用于标识已测量的二进制包；本地重新构建的二进制摘要可能不同。`pending-source-revisions.json` 记录补充修正的 UVW 源码。UVW 的完整验证仍有待完成项，四个原始 Phoenix-SM3 宽输出参数仍受限制，四个实验参数的安全等级尚未评估。

仓库提供冻结的 KAT 摘要清单。测试框架从源码重新生成向量并比较摘要，因此常规 NGCC 模块验证可直接使用这些清单。Scloud+ 原生 API 测试使用保留的文本输入。本地修复 KAT 的来源记录见 `tests/results/ngcc/` 和向量生成工具；实验参数使用独立的本地 KAT 流程，兼容范围按各自记录说明。

候选集成元数据随源码保存在 `<候选 ID>/pqforge/metadata.json`（已提供该文件的候选），记录固定源码版本、作者及授权状态和实现限制。共享候选清单位于 `metadata/ngcc/candidates.json`。
