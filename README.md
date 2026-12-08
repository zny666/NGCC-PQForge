# PQForge

[English](README-en.md)

[中文 / English 文档](docs/README.md)

后量子密码算法库，提供算法源码、统一 C 接口、功能验证、性能采集及 OpenSSL 3 Provider。

仓库包含 119 个 NGCC 候选的参考实现，覆盖 x86、ARM、RISC-V 平台，各平台算法优化覆盖率如下：

覆盖率按已接入优化源码的候选数除以该类别全部候选数统计。

**x86（x86_64）**

| 类别 | 候选总数 | 已有优化实现 | 覆盖率 |
|---|---:|---:|---:|
| Hash | 35 | 0 | 0.00% |
| KEM | 41 | 1 | 2.44% |
| KEX | 9 | 0 | 0.00% |
| Sign | 34 | 0 | 0.00% |
| 合计 | 119 | 1 | 0.84% |

**ARM（AArch64）**

| 类别 | 候选总数 | 已有优化实现 | 覆盖率 |
|---|---:|---:|---:|
| Hash | 35 | 35 | 100.00% |
| KEM | 41 | 40 | 97.56% |
| KEX | 9 | 9 | 100.00% |
| Sign | 34 | 33 | 97.06% |
| 合计 | 119 | 117 | 98.32% |

ARM 已覆盖全部 35 个 Hash 候选。[XRH-2 优化说明](benchmarks/ngcc-opt-aarch64/evidence/hash-29/README.md)记录 512、768、1024 三档参数的实现、完整 KAT、边界验证和完整 Hash 配对结果；56 字节消息的均值耗时分别下降 0.37%、0.29%、0.51%。

**RISC-V（RVA23）**

| 类别 | 候选总数 | 已有优化实现 | 覆盖率 |
|---|---:|---:|---:|
| Hash | 35 | 7 | 20.00% |
| KEM | 41 | 18 | 43.90% |
| KEX | 9 | 2 | 22.22% |
| Sign | 34 | 2 | 5.88% |
| 合计 | 119 | 29 | 24.37% |

## 快速开始

安装编译器、Python 3.9+、CMake、OpenSSL 3 和 GMP；macOS ARM64 另需 MPFR。完整依赖见 [构建说明](docs/zh/build.md)。

```sh
python3 tools/build_ngcc.py --source vendor/ngcc --output /tmp/pqforge-ngcc-build
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel 4
ctest --test-dir build --output-on-failure
build/pqforge ngcc list vendor/ngcc
build/pqforge ngcc test vendor/ngcc/kem-01/lib/libAigis-enc1.so
```

算法源码随仓库提供，来源提交、作者声明和输入摘要保存在各源码目录的清单中。构建直接使用这些源码，说明见 [vendor](vendor/README.md)。

## 使用与验证

| 内容 | 入口 |
|---|---|
| 算法名称与目录编号对照 | [全部 119 个候选索引](vendor/CANDIDATES.md)，按名称排序，可直接进入源码目录 |
| 算法基线源码与参数 | `vendor/ngcc/`，候选适配代码在各候选的 `pqforge/` |
| 目标架构优化源码 | `vendor/ngcc-opt-x86_64/`、`vendor/ngcc-opt-aarch64/`、`vendor/ngcc-opt-rva23/` |
| 算法优化方法与采用证据 | [AArch64 算法说明](benchmarks/ngcc-opt-aarch64/evidence)，按候选 ID 分目录保存 |
| C 接口及失败语义 | [API 契约](docs/zh/api.md)、[NGCC 接口](docs/zh/ngcc.md) |
| 调用示例 | [C 示例](examples/kem.c)、[OpenSSL EVP 示例](examples/evp.c) |
| OpenSSL Provider | [集成说明](docs/zh/provider.md)，当前覆盖 Scloud+ 和 Frost |
| 功能验证与 KAT | `tests/`、`tools/test_ngcc.py`、`tools/test_ngcc_kats.py`、[KAT 口径](docs/zh/ngcc.md#验证与-kat) |
| 性能测试与数据 | **[三平台 Overview](benchmarks/overview.csv)**（[字段说明](benchmarks/overview.md)）、[AArch64 优化完整 CSV](benchmarks/ngcc-opt-aarch64/comparison.csv)、[全部 119 个候选参考表](benchmarks/ngcc/aarch64/COMPARISON.md)、[性能目录入口](benchmarks/README.md)、[采集说明](docs/zh/performance-collection.md) |
| 实现与后端设计 | [架构说明](docs/zh/architecture.md) |
| 按需构建 | [候选、参数与后端裁剪](docs/zh/build.md#选择候选参数与后端) |
| 提交代码、算法优化与维护仓库 | [仓库更新与贡献规则](docs/zh/update-rule.md) |

干净检出已完成 119 个候选、589 个模块的编译验收；框架回归 15/15、安装后的全部模块加载、六组选定流程及独立 C 消费程序通过。摘要见 [源码交付验收](tests/results/source-delivery.json)。

**[AArch64 优化完整 CSV](benchmarks/ngcc-opt-aarch64/comparison.csv)** 收录 117 个候选、575 个参数、2258 行实测操作统计。[AArch64 参考表](benchmarks/ngcc/aarch64/COMPARISON.md) 使用 `Reference_Implementation / reference`，涵盖全部 119 个候选、589 个参考参数条目：580 项成功、5 项排除、4 项官方受限，共 15,472 个成功样本。优化结果与参考数据分别保存。

[三平台 Overview](benchmarks/overview.csv)按候选、参数和操作对齐各平台的参考均值与采用实现均值。具体优化的收益以算法说明中的同轮配对结果为准；Overview 的历史参考基线与配对测量的采样条件可能不同。

完成快速开始中的构建后，用以下命令采集新结果，默认每参数 30 次，输出 JSON 原始样本、CSV 操作统计和状态表：

```sh
python3 tools/performance.py baseline --id kem-01
python3 tools/performance.py baseline --samples auto
```

`baseline` 不填 `--id` 即测全部参考候选。输出默认位于系统临时目录，完整参数与发布表生成见[采集说明](docs/zh/performance-collection.md)。

## 仓库内容

`docs/` 按 `zh/` 与 `en/` 分目录保存中英文文档。其他目录中的 Markdown 默认文件为中文版，同目录的 `*-en.md` 为英文版；两版提供语言切换链接。

仓库保留可运行源码、必要构建与测试工具、使用文档、最新验证证据和正式性能结果。排查草稿、一次性修复试验、完整运行日志、本机环境记录和失效测量保存在工作区外的本地缓存。算法来源、冻结 KAT 及复现实验必需的输入随源码保留。

`src/core/` 负责通用对象、调度和接口。优化目录按候选 ID 和后端继续细分，分别面向 x86_64、AArch64 和 RVA23。各后端所需指令扩展见 [源码目录说明](vendor/README.md)。

## 许可证

PQForge 自有代码采用 [Apache License 2.0](LICENSE)。随仓库提供的第三方源码保留各自作者声明；来源和授权状态见 [源码目录说明](vendor/README.md)、候选目录内的来源清单与授权说明。
