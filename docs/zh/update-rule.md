# 仓库更新与贡献规则

[English](../en/update-rule.md) · [文档目录](../README.md)

本文面向提交代码、算法优化和文档的贡献者，也作为合并变更时的维护清单。先确定改动属于核心接口、候选参考实现、架构优化还是结果发布，再按对应流程提交源码、验证和说明。命令均从仓库根目录执行；示例将构建、运行日志和临时文件放在 `/tmp/`。

## 1. 从哪些入口了解仓库

| 要了解的内容 | 权威入口 |
|---|---|
| 当前目录、调用路径与能力 | [架构](architecture.md)、[根 README](../../README.md) |
| 候选编号、算法名、源码位置 | [全部候选索引](../../vendor/CANDIDATES.md) |
| 依赖、候选/参数/后端选择、安装 | [构建](build.md)、[选择示例](../../examples/build-selection.json) |
| 公共接口与所有权 | [原生 API](api.md)、[通用模块接口](ngcc.md)、[公开头文件](../../include/pqforge/) |
| 架构优化覆盖与硬件要求 | [优化接入](optimization.md)、[AArch64 源码](../../vendor/ngcc-opt-aarch64/)、[RVA23 源码](../../vendor/ngcc-opt-rva23/)、[x86_64 源码](../../vendor/ngcc-opt-x86_64/) |
| 正式性能结果与字段 | [性能目录](../../benchmarks/README.md)、[采集与发布](performance-collection.md)、[Overview 字段说明](../../benchmarks/overview.md) |
| 内存、尺寸与资源对比 | [合并大表](../../benchmarks/ngcc-opt-aarch64/memory/comparison.csv)、[内存采集](memory-collection.md) |
| 上游来源、许可与文件摘要 | [源码说明](../../vendor/README.md)、[目录迁移清单](../../vendor/source-layout.json) |

阅读上游保留文档时，区分作者的历史目录与 PQForge 当前目录。`vendor/ngcc/UPSTREAM-README.md` 和候选里的历史报告用于追溯；当前构建命令以本仓库 `docs/` 为准，当前性能入口以 `benchmarks/README.md` 为准。

## 2. 整体架构与目录职责

```mermaid
flowchart LR
  Selection["CMake 与构建选择"] --> Native["原生 KEM 适配库"]
  Selection --> Modules["reference / asm 动态模块"]
  Native --> Core["src/core 与 crypto.h"]
  Core --> Provider["OpenSSL Provider / 原生 CLI"]
  Modules --> Loader["ngcc.h 与通用模块 CLI"]
  Baseline["vendor/ngcc 公共基线"] --> Native
  Baseline --> Modules
  Overlays["vendor/ngcc-opt-* 优化覆盖"] --> Modules
  Overlays --> Native
  Modules --> Evidence["验证 / 性能采集 / benchmarks"]
```

原生路径当前接入 Scloud+ 和 MAMBA-Frost，通过 `include/pqforge/crypto.h` 调用，并供 Provider 使用。通用模块路径通过 `include/pqforge/ngcc.h` 加载 KEM、签名、KEX 和哈希候选。新增 EVP 算法时，同时提交原生适配、Provider 注册及 EVP 测试。

| 目录 | 提交内容 |
|---|---|
| `include/pqforge/` | 公共 C API、类型和契约；接口变更同步调用者、测试和 API 文档 |
| `src/core/` | 对象生命周期、调度、平台能力、模块加载、内存和错误处理 |
| `integrations/openssl/` | Provider 操作及参数；同步 EVP 测试与 Provider 文档 |
| `vendor/ngcc/<id>/` | 候选参考源码、参数、Makefile、适配代码、冻结 KAT 与算法说明 |
| `vendor/ngcc-opt-<target>/<id>/` | 当前采用的架构优化实现及其接入清单 |
| `metadata/ngcc/` | 候选身份、是否接入及性能排除/受限策略 |
| `tools/`、`tests/` | 可复用构建/验证/采样工具与回归用例 |
| `benchmarks/` | 当前参考结果、采用优化结果、环境与验证范围说明 |
| `tests/results/` | 已执行验证的精简收据；保留实际测试对象及覆盖范围 |
| `docs/zh/`、`docs/en/` | 中英文使用与维护文档 |

候选适配代码与算法源码一起放在候选目录的 `pqforge/` 下。`src/algorithms/` 是旧位置。构建产物写入隔离构建目录，完整运行材料保存到仓库外缓存。

## 3. 一次贡献应该包含什么

提交前检查 `git status --short` 和实际 diff，选取本次改动的文件。一个 PR 围绕一个可以独立验证的目标组织；标题说明变化，正文说明触发场景、最终行为、涉及候选/参数/架构以及已执行的验证。

贡献正文至少提供：

1. 改动对象：候选 ID、参数全名、目标架构、API 和后端；核心改动则列出受影响接口。
2. 实现方式：修改的调用路径、关键算法或数据布局，以及需要的指令扩展。
3. 正确性结果：命令、环境、测试对象摘要、通过/失败状态、未覆盖项。
4. 性能结果（适用时）：参考对象、采用对象、样本数、计时方式、各操作和完整流程变化。
5. 文档与清单：更新了哪些使用说明、来源摘要、选择清单和结果入口。

测试结果对应最终提交的代码。测量后再改源码、编译选项或依赖，应重新构建并验证受影响对象。状态为未完成、受限或失败时直接写明，保留其实际原因。

## 4. 算法优化提交在哪里

### 4.1 按目标架构放置源码

| 目标 | 源码位置 | 当前接入方式 |
|---|---|---|
| AArch64 | `vendor/ngcc-opt-aarch64/<id>/` | `implementation.json` 覆盖清单，`tools/arm_optimization.py`，通用 `asm` 后端 |
| RVA23 / RISC-V | `vendor/ngcc-opt-rva23/<id>/` | `implementation.json` 覆盖清单，`tools/rva23_optimization.py`，通用 `asm` 后端 |
| x86_64 | `vendor/ngcc-opt-x86_64/<id>/` | 已有 Scloud+ 使用 `kem-35/avx2/` 原生适配；其他候选需同时补构建选择、调用与验证接入 |

沿用 [候选索引](../../vendor/CANDIDATES.md) 的 ID。例如 Scloud+ 是 `kem-35`，MAMBA-Frost 是 `kem-20`。共享参数和通用算法复用参考目录。汇编、桥接、参数特化与后端私有头放在相应优化目录。

AArch64 和 RVA23 的典型布局：

```text
vendor/ngcc-opt-<target>/<id>/
  implementation.json
  asm/*.S
  *_asm.c / *_rvv.c
  README.md
  README-en.md
```

优化覆盖按实际构建且可调用的参数统计。`assembly` 列出参与构建的 `asm/` 下 `.S` 文件，C 实现和 intrinsics 通过对应构建路径接入。现有两个 `asm` 构建器要求真实汇编输入；新增接入方式时，一并提交构建支持、调用路径和回归测试。

### 4.2 正确填写覆盖清单

可参照 [AArch64 Scloud+ 清单](../../vendor/ngcc-opt-aarch64/kem-35/implementation.json) 与 [RVA23 Aigis 清单](../../vendor/ngcc-opt-rva23/kem-01/implementation.json)：

- `schema: 1`、`id`：清单格式与候选身份。
- `parameters`：支持的完整参数名，须与参考构建参数一致。
- `assembly`：编译的汇编输入；`required_features`：实际硬件要求。
- `default`：默认覆盖；`overrides`：按完整参数名选择的覆盖。
- `replace`：以唯一参考文件后缀指定替换；`add`：额外桥接或输入。
- `include_dirs`、`defines`：包含路径与宏；RVA23 可声明 `march`、`mtune`。

构建器为每个参数选择一份完整配置：优先使用对应的 `overrides` 项，否则使用 `default`。每份配置应包含该参数所需的全部替换、附加文件和编译设置。路径相对清单目录，并通过构建器的路径约束校验。使用 `_shared/` 公共组件时，同时维护引用关系；RVA23 的纯构建回退在 `_shared/fallbacks.json` 声明。

### 4.3 保持算法与接口语义

后端优化应保持算法身份、参数、字节格式、随机流、输出长度、错误返回和隐式拒绝语义。覆盖正常输入、异常输入、缓冲区边界、别名及中间整数截断；优化秘密数据路径时检查分支、地址访问和清理行为。

修改原语实例化、线格式或安全参数时，使用独立身份并说明兼容性。补参考实现的错误走参考修复流程，同时更新对应 KAT 与来源记录。

### 4.4 构建、验证、测量、采用

1. 在对应原生架构构建，记录实际编译器、ISA、选项和输入摘要。AArch64、RVA23 的详细命令见 [优化接入](optimization.md#覆盖清单与构建)。
2. 对最终模块做差分、正常流程、异常输入和适用 KAT；参考预期先冻结，采用独立路径交叉检查并说明共用范围。
3. 用相同参数、API、消息与确定性输入配对测量。保存各操作、完整流程、样本数、原始耗时、归一化方式及模块摘要。
4. 对很短操作使用批量计时；对慢操作说明实际样本数量。每个算法操作保持单线程，绑核、频率和硬件条件按实际环境记录。
5. 将当前采用源码、最终结果和精简说明一起提交。未采纳尝试、前序实现和完整归档保存在仓库外。

`--qualify` 的 2.5× 达标、3.5× 目标是现有配对工具的特定认证模式。一般优化贡献按实际正确性与收益评估；使用该模式时按其额外验证要求执行。组件、单操作和完整流程收益分别报告。

## 5. 参考实现修复和新候选接入

参考修改涉及 `vendor/ngcc/<id>/`、候选 Makefile、适用 `pqforge/metadata.json`、来源及验证收据。原作者通知和许可声明随源码保留；新增第三方实现说明原仓库、来源提交、授权状态、修改范围和必要生成输入。

带 `upstream.json` 的源码在构建前按 SHA-256 检查。参考源码修复必须经过重新构建、验证和来源提升流程，参考 [promote_ngcc_sources.py](../../tools/promote_ngcc_sources.py) 的 `--help` 及已有收据结构；该工具需要匹配的 composition 和 module package，先在仓库外生成待审查快照。保留原来源提交身份和修复来源，更新当前文件摘要、模块摘要、KAT 及受影响的目录迁移记录。文档摘要工具只负责 Markdown。

引入当前候选集之外的算法时，联动 `metadata/ngcc/candidates.json`、类型/API 适配、构建选择、CLI 识别、安装/打包、测试和候选索引。当前全候选表生成器包含 119 个候选等覆盖约束，应同时调整生成逻辑与测试，并以新数据重新生成总表。

KAT 原始预期与本地修复预期分别保留来源。修复改变输出时，明确固定种子、输入字段、记录数和生成程序；使用冻结预期重放最终模块。具体要求见 [验证与 KAT](ngcc.md#验证与-kat)。

## 6. 性能结果和验证证据提交在哪里

| 内容 | 位置 |
|---|---|
| 各平台参考样本与数据质量 | `benchmarks/data/<target>/` |
| 参考结果与逐操作统计 | `benchmarks/ngcc/<target>/comparison.csv`，`README.md` 与 `README-en.md` 提供精简说明 |
| 当前采用优化统计 | `benchmarks/ngcc-opt-<target>/comparison.csv` |
| 算法优化方法、采用与验证范围 | `benchmarks/ngcc-opt-<target>/evidence/<id>/README.md`、`README-en.md` |
| 平台说明与导航 | `benchmarks/ngcc-opt-<target>/README.md`、`README-en.md` |
| 跨平台总览 | `benchmarks/overview.csv`，字段说明为 `overview.md`、`overview-en.md` |
| 功能验证收据 | `tests/results/` |

各平台的参考与优化完整结果均以 CSV 为入口，目录说明提供导航、测量条件与验证范围。生成器只输出 CSV 与精简说明，不再复制逐参数 Markdown 大表。x86_64 当前保留待测状态；新增正式数据时同时补目标专属发布与生成逻辑，按实测结果填列。

首页与目录入口保留项目概况、整体覆盖统计和导航；单个算法的参数细节、优化进展、性能收益与验证记录放在对应 evidence。整体统计更新时核对实际接入清单与最终 CSV，通用接入说明使用可复用的方法和平台约束。

每个算法 evidence 目录只发布两版 README；包含所有参数和子目录的合计上限为 **100,000 字节**。说明包括优化对象、思路、最终采用实现、实际参数覆盖、验证方法、性能和局限。完整样本、构建日志、源码快照、二进制和归档存放仓库外，保持可追溯。

CSV 主键使用候选、参数、后端、API、操作组合；同一身份保留一套当前采用结果。确认后的参考数据直接替换对应条目。文件名采用固定名称，性能入口展示最终结果；耗时、样本数、实验参数与必要环境信息保留。

均值、中位数、P95、标准差、最小/最大值和 N 按实际样本生成。空缺、排除、受限和时钟分辨率状态保持明确。估算 cycles 与硬件计数器实测分别标识。参考与优化数据分别保存，按 [性能采集与发布](performance-collection.md#数据与统计) 的口径对齐。

发布前先在仓库外导出和审查结果，再更新正式数据源；用相应生成器重建表和总览：

```sh
python3 tools/generate_performance_comparison.py
python3 tools/generate_optimized_comparison.py
python3 tools/check_evidence_size.py
```

默认参考生成器处理 AArch64；其他平台使用其 `--data`、`--inventory`、`--output` 参数。先准备并审查对应平台的输入数据，再运行生成命令，检查 CSV、双语说明与总览 diff。

## 7. 修改代码后需要更新哪些文档

| 改动 | 同步更新 |
|---|---|
| 公共 API、错误/缓冲区/随机源语义 | `docs/{zh,en}/api.md` 或 `ngcc.md`、头文件说明、调用示例与接口测试 |
| 构建选项、参数选择、依赖或安装布局 | `docs/{zh,en}/build.md`、`examples/`、构建选择与安装测试、CI |
| Provider 算法、属性或后端行为 | `docs/{zh,en}/provider.md`、EVP 示例、Provider 测试 |
| 核心调用路径或目录职责 | `docs/{zh,en}/architecture.md`、根 README、源码目录说明 |
| 算法或架构优化 | 对应源码 README、`implementation.json`、算法 evidence、平台 README；覆盖率变化同步根 README 与候选索引 |
| 性能数据、样本策略或统计字段 | 正式数据源与生成器、性能/数据质量说明、参考/优化表、Overview、根 README 中的摘要 |
| 新增、删除或迁移文档/文件 | 两个语言版本、所有入链、`docs/README.md` 等索引，必要的源码/迁移摘要 |
| 修改贡献流程 | 本文两版及相应工具/CI |

### 双语、路径和旧链接规则

- `docs/` 使用 `docs/zh/<name>.md` 与 `docs/en/<name>.md`，在 `docs/README.md` 同时列出。
- 其他目录默认 `<name>.md` 为中文，英文兄弟文件为 `<name>-en.md`；两版提供切换链接。
- 普通文档链接指向当前语言版本；语言切换与双语索引明确链接两版。CSV、源码和 JSON 共用。
- 仓库内链接使用相对路径；含空格或括号的目标用 `<...>` 包围或 URL 编码。
- 文件或标题移动后更新所有入链及 `#标题锚点`。源码目录链接指目录，文档入口尽量直接指对应 README。
- 未随仓库提供的历史材料保留来源 URL 或代码格式的原路径，并注明来源。链接工具离线检查仓库内目标；外部站点可用性由维护者另行核验。
- 构建/运行样例区分源码路径、构建目录和已生成文件，按工具实际输出引用文件。

### 文档摘要更新

编辑清单覆盖的 Markdown 后，先检查双语、链接和内容，再运行：

```sh
python3 tools/update_documentation_hashes.py --write
python3 tools/update_documentation_hashes.py
python3 -m unittest discover -s tests -p 'test_source_*.py'
```

工具只刷新已有 `upstream.json` 文档条目及 `source-layout.json` 文档行的当前摘要；保留 `source_commit`、`original_sha256` 和上游原文摘要。它先检查所有非 Markdown 输入，发现源码变化会停止。新增源码、来源变更和实际算法修复按第 5 节处理。

## 8. 提交前验证

所有贡献先运行文档和来源检查：

```sh
python3 tools/check_documentation.py
python3 tools/update_documentation_hashes.py
python3 tools/check_evidence_size.py
python3 -m unittest discover -s tests -p 'test_source_*.py'
git diff --check
```

代码贡献再根据修改范围执行构建、CTest、异常输入测试和适用 KAT。构建/选择修改运行 `test_build_selection.py`，架构覆盖修改运行 `test_arm_optimization.py` 或 `test_rva23_optimization.py`，统计/发布修改运行 `test_performance_comparison.py`、`test_benchmark_publication.py` 等相关测试。修改检查工具时运行 `test_documentation.py`。

核心库或 Provider 的基本验证：

```sh
cmake -S . -B /tmp/pqforge-contribution -DCMAKE_BUILD_TYPE=Release
cmake --build /tmp/pqforge-contribution --parallel 2
ctest --test-dir /tmp/pqforge-contribution --output-on-failure
cmake --install /tmp/pqforge-contribution --prefix /tmp/pqforge-contribution-install
cmake -S examples -B /tmp/pqforge-consumer \
  -DCMAKE_PREFIX_PATH=/tmp/pqforge-contribution-install
cmake --build /tmp/pqforge-consumer
```

内存、长度和所有权改动使用 `-DPQFORGE_SANITIZE=ON` 的调试构建检查。当前 CI 的 Linux x86_64/AArch64 构建和 sanitizer 检查见 [工作流](../../.github/workflows/build.yml)。平台专属优化在实际目标机验证，并随 PR 提供 RVA23 或所用密码扩展的测试记录。

## 9. 合并时的维护清单

- [ ] 最终源码、参数、架构和后端身份一致，实际构建会选中它们。
- [ ] 许可与原作者通知完整，来源、当前摘要和实际验证对象可追溯。
- [ ] 适用的正常流程、异常输入、差分与 KAT 已执行，覆盖与限制写清。
- [ ] 优化报告包含完整流程变化，正式结果对应最终采用源码。
- [ ] 两版文档、根入口、候选索引、平台说明与生成表同步。
- [ ] 链接、文档摘要、证据尺寸、相关回归和 `git diff --check` 通过。
- [ ] 构建目录、完整日志、二进制、个人环境信息和未采纳尝试留在仓库外。

维护者按 PR 的实际范围审查与合并；发布摘要列出已完成结果及对应验证记录。


## 内存与尺寸发布

参考数据放入 `benchmarks/ngcc/memory/<target>/`，优化数据和合并表放入 `benchmarks/ngcc-opt-<target>/memory/`。
发布两侧 `samples.json`、优化侧 `environment.json` 及生成的 CSV；完整日志和构建产物保存在仓库外。
更新确认后的配置时，重建同一张合并表，再同步首页、两侧 memory 说明和文档导航：

```sh
python3 tools/generate_memory_comparison.py --source-root . --output-root .
python3 tools/check_documentation.py --source-root .
```

表格生成器同步首页内存覆盖数字和两侧目录说明。采集、完整配对与单位规则见 [内存说明](memory-collection.md)。

Markdown 保留方法、解释、精简汇总和导航，逐参数结果使用 CSV。
`check_documentation.py` 同时检查本地链接、标题锚点、语言配对和表格长度。
调整检查器或参考表生成器后，运行相应回归测试：

```sh
python3 -m unittest discover -s tests -p test_documentation.py
python3 -m unittest discover -s tests -p test_performance_comparison.py
```
