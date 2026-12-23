# PQForge

[English](README-en.md)

[中文 / English 文档](docs/README.md)

后量子密码算法库，提供算法源码、统一 C 接口、功能验证、时间与内存测评、尺寸数据及 OpenSSL 3 Provider。

## 论文

本仓库是以下论文的公开制品：

> Ningyue Zhang, Chenghao Chen, Yubo Zhao, Zhiliang An, Dawu Gu, Chi Zhang, and Pei Cao.
> **PQForge: Unified Implementation, Benchmarking, and Optimization of NGCC Post-Quantum Candidates on ARM and RISC-V.**
> Cryptology ePrint Archive, Paper 2026/3496, 2026.
> <https://eprint.iacr.org/2026/3496> · 短链 <https://ia.cr/2026/3496>

论文中每一张已发表表格都由本仓库的 CSV 经已提交脚本生成；论文附录 A 列出全部 576 个
已发表参数集在两个平台上的优化前后时间与加速比。

```bibtex
@misc{cryptoeprint:2026/3496,
  author       = {Ningyue Zhang and Chenghao Chen and Yubo Zhao and Zhiliang An and Dawu Gu and Chi Zhang and Pei Cao},
  title        = {{PQForge}: Unified Implementation, Benchmarking, and Optimization of {NGCC} Post-Quantum Candidates on {ARM} and {RISC}-V},
  howpublished = {Cryptology {ePrint} Archive, Paper 2026/3496},
  year         = {2026},
  url          = {https://eprint.iacr.org/2026/3496}
}
```

<!-- memory-data:start -->
<!-- memory-data:aarch64:start -->
## 内存与尺寸数据（AArch64）

仓库提供 AArch64 参考和优化实现的内存与尺寸实测数据（macOS ARM64，Apple 区分配器）。
**[合并大表](benchmarks/ngcc-opt-aarch64/memory/comparison.csv)** 覆盖 589 个参考配置，
同一行列出两侧堆工作空间、存活堆、栈水位、RSS、差值、案例数、状态，以及声明尺寸与实际长度范围。
当前 1158/1173 个实现配置完整通过，578 组完整配对，超时 0 个。
每配置三个案例，最多四个测试子进程；具体测量口径见 [内存采集说明](docs/zh/memory-collection.md)。

[参考内存目录](benchmarks/ngcc/memory/aarch64/README.md) · [优化与对比目录](benchmarks/ngcc-opt-aarch64/memory/README.md)
<!-- memory-data:aarch64:end -->

<!-- memory-data:rva23:start -->
## 内存与尺寸数据（RVA23）

仓库提供 RVA23 参考和优化实现的内存与尺寸实测数据（Linux riscv64，glibc 分配器）。
**[合并大表](benchmarks/ngcc-opt-rva23/memory/comparison.csv)** 覆盖 589 个参考配置，
同一行列出两侧堆工作空间、存活堆、栈水位、RSS、差值、案例数、状态，以及声明尺寸与实际长度范围。
当前 1083/1092 个实现配置完整通过，503 组完整配对，超时 0 个。
子进程按核绑定并行采集；每配置三个案例，个别极慢的仅参考配置记一个案例；具体测量口径见 [内存采集说明](docs/zh/memory-collection.md)。
AArch64 与 RVA23 数据来自不同操作系统分配器，绝对字节数不可跨目标直接比较。

[参考内存目录](benchmarks/ngcc/memory/rva23/README.md) · [优化与对比目录](benchmarks/ngcc-opt-rva23/memory/README.md)
<!-- memory-data:rva23:end -->
<!-- memory-data:end -->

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
| KEM | 41 | 41 | 100.00% |
| KEX | 9 | 9 | 100.00% |
| Sign | 34 | 33 | 97.06% |
| 合计 | 119 | 118 | 99.16% |

**RISC-V（RVA23）**

| 类别 | 候选总数 | 已有优化实现 | 覆盖率 |
|---|---:|---:|---:|
| Hash | 35 | 30 | 85.71% |
| KEM | 41 | 39 | 95.12% |
| KEX | 9 | 8 | 88.89% |
| Sign | 34 | 27 | 79.41% |
| 合计 | 119 | 104 | 87.39% |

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
| 性能测试与数据 | **[三平台 Overview](benchmarks/overview.csv)**（[字段说明](benchmarks/overview.md)）、[AArch64 优化完整 CSV](benchmarks/ngcc-opt-aarch64/comparison.csv)、[全部 119 个候选参考 CSV](benchmarks/ngcc/aarch64/comparison.csv)、[性能目录入口](benchmarks/README.md)、[采集说明](docs/zh/performance-collection.md) |
| 内存与尺寸数据 | **[合并大表](benchmarks/ngcc-opt-aarch64/memory/comparison.csv)** · [参考目录](benchmarks/ngcc/memory/aarch64/README.md) · [优化与对比目录](benchmarks/ngcc-opt-aarch64/memory/README.md) · [测量说明](docs/zh/memory-collection.md) |
| 实现与后端设计 | [架构说明](docs/zh/architecture.md) |
| 按需构建 | [候选、参数与后端裁剪](docs/zh/build.md#选择候选参数与后端) |
| 提交代码、算法优化与维护仓库 | [仓库更新与贡献规则](docs/zh/update-rule.md) |

干净检出已完成 119 个候选、589 个模块的编译验收；框架回归 15/15、安装后的全部模块加载、六组选定流程及独立 C 消费程序通过。摘要见 [源码交付验收](tests/results/source-delivery.json)。

**[AArch64 优化完整 CSV](benchmarks/ngcc-opt-aarch64/comparison.csv)** 收录 118 个候选、576 个参数、2262 行实测操作统计。[AArch64 参考 CSV](benchmarks/ngcc/aarch64/comparison.csv) 使用 `Reference_Implementation / reference`，涵盖全部 119 个候选、589 个参考参数条目：580 项成功、5 项排除、4 项官方受限，共 15,472 个成功样本。优化结果与参考数据分别保存。

[三平台 Overview](benchmarks/overview.csv)按候选、参数和操作对齐各平台的参考均值与采用实现均值。具体优化的收益以算法说明中的同轮配对结果为准；Overview 的历史参考基线与配对测量的采样条件可能不同。

完成快速开始中的构建后，用以下命令采集新结果，默认每参数 30 次，输出 JSON 原始样本、CSV 操作统计和状态表：

```sh
python3 tools/performance.py baseline --id kem-01
python3 tools/performance.py baseline --samples auto
```

`baseline` 不填 `--id` 即测全部参考候选。输出默认位于系统临时目录，完整参数与发布表生成见[采集说明](docs/zh/performance-collection.md)。

## 仓库内容

`docs/` 按 `zh/` 与 `en/` 分目录保存中英文文档。其他目录中的 Markdown 默认文件为中文版，同目录的 `*-en.md` 为英文版；两版提供语言切换链接。

仓库保留可运行源码、必要构建与测试工具、使用文档、最新验证证据和正式时间、内存与尺寸结果。排查草稿、一次性修复试验、完整运行日志、本机环境记录和失效测量保存在工作区外的本地缓存。算法来源、冻结 KAT 及复现实验必需的输入随源码保留。

`src/core/` 负责通用对象、调度和接口。优化目录按候选 ID 和后端继续细分，分别面向 x86_64、AArch64 和 RVA23。各后端所需指令扩展见 [源码目录说明](vendor/README.md)。

## 许可证

PQForge 自有代码采用 [Apache License 2.0](LICENSE)。随仓库提供的第三方源码保留各自作者声明；来源和授权状态见 [源码目录说明](vendor/README.md)、候选目录内的来源清单与授权说明。
