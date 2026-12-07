# PQForge

后量子密码算法库，提供算法源码、统一 C 接口、功能验证、性能采集及 OpenSSL 3 Provider。

仓库包含 119 个 NGCC 候选的参考实现，以及 Scloud+、MAMBA-Frost 的集成后端。Scloud+ 支持 scalar / NEON / AVX2；Frost 当前提供 scalar。OpenSSL Provider 当前覆盖 Scloud+ 和 Frost，其余候选通过 `pqf_ngcc_*` 接口调用。

## 快速开始

安装编译器、Python 3.9+、CMake、OpenSSL 3 和 GMP；macOS ARM64 另需 MPFR。完整依赖见 [构建说明](docs/build.md)。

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
| C 接口及失败语义 | [API 契约](docs/api.md)、[NGCC 接口](docs/ngcc.md) |
| 调用示例 | [C 示例](examples/kem.c)、[OpenSSL EVP 示例](examples/evp.c) |
| OpenSSL Provider | [集成说明](docs/provider.md) |
| 功能验证与 KAT | `tests/`、`tools/test_ngcc.py`、`tools/test_ngcc_kats.py`、[KAT 口径](docs/ngcc-kat-policy.md) |
| 性能测试与数据 | **[AArch64 优化完整 CSV](benchmarks/ngcc-opt-aarch64/comparison.csv)**、[全部 119 个候选参考表](benchmarks/ngcc/aarch64/COMPARISON.md)、[性能目录入口](benchmarks/README.md)、[采集说明](docs/performance-collection.md) |
| 实现与后端设计 | [架构说明](docs/architecture.md) |
| 按需构建 | [候选、参数与后端裁剪](docs/build-selection.md) |

干净检出已完成 119 个候选、589 个模块的编译验收；框架回归 15/15、安装后的全部模块加载、六组选定流程及独立 C 消费程序通过。摘要见 [源码交付验收](tests/results/source-delivery.json)。

逐参数完整验证仍有待完成项：当前记录为 582 个 KAT PASS、四个官方 Phoenix-SM3 宽输出参数受限、三个 UVW 参数的完整验证待收齐。四个独立 Phoenix 实验实例使用独立名称和本地 KAT，安全等级待评估。最新逐参数证据见 [验证记录](tests/results/ngcc/verification.json)；这些状态与“可编译、可加载”的验收分别记录。

**[AArch64 优化完整 CSV](benchmarks/ngcc-opt-aarch64/comparison.csv)** 收录 114 个候选、567 个参数、2228 行实测操作统计。[AArch64 参考表](benchmarks/ngcc/aarch64/COMPARISON.md) 使用 `Reference_Implementation / reference`，涵盖全部 119 个候选、589 个参考参数条目：580 项成功、5 项排除、4 项官方受限，共 15,472 个成功样本。优化结果与参考数据分别保存。Apple M4 Pro/macOS 的测量口径为单线程、未硬绑核，完整 KAT 覆盖按独立验证记录追踪。

Scloud+、PolarLAC、COMPASS-KEM 和 COMPASS-SIG 的最新优化已更新主表；
COMPASS 四路摘要转置在独立复测中使 KEM 完整流程均值降低 2.26%–4.88%，
签名完整流程均值降低 2.44%–4.63%。
逐参数收益、源码和验证证据见[优化结果入口](benchmarks/ngcc-opt-aarch64/README.md)。

完成快速开始中的构建后，用以下命令采集新结果，默认每参数 30 次，输出 JSON 原始样本、CSV 操作统计和状态表：

```sh
python3 tools/performance.py baseline --id kem-01
python3 tools/performance.py baseline --samples auto
```

`baseline` 不填 `--id` 即测全部参考候选。输出默认位于系统临时目录，完整参数与发布表生成见[采集说明](docs/performance-collection.md)。

UVW 签名仅要求源码随仓库提供、统一接口可调用并保留现有正常流程验证；其 128/256/512 三参数已通过 native API 流程。UVW 不采集原始性能基线，也不开展性能优化，性能状态记为 `excluded`。完整 KAT 的待完成记录保持原有状态，不作为其他候选性能与优化的前置条件。

TRINE-512 的 Balanced、ShortSig 两组参数已完成优化性能采集，分别采用每侧 6、9 次正式样本。

## 仓库内容

仓库保留可运行源码、必要构建与测试工具、使用文档、最新验证证据和正式性能结果。排查草稿、一次性修复试验、完整运行日志、本机环境记录和失效测量保存在工作区外的本地缓存。算法来源、冻结 KAT 及复现实验必需的输入随源码保留。

`src/core/` 负责通用对象、调度和接口。Scloud+ 与 Frost 的算法及适配代码统一归入 `vendor/ngcc/kem-35/`、`vendor/ngcc/kem-20/`；优化目录按候选 ID 和后端继续细分。本机目标为 AArch64，RISC-V 选定 RVA23，目前 RVA23 优化实现待开发。各后端所需指令扩展见 [源码目录说明](vendor/README.md)。

## 许可证

PQForge 自有代码采用 [Apache License 2.0](LICENSE)。随仓库提供的第三方源码保留各自作者声明；来源和授权状态见 [源码目录说明](vendor/README.md)、候选目录内的来源清单与授权说明。

本次按用户要求停止额外 API、ABI、KAT 验证；Chinith Karatsuba、TRINE、QIMEN-PIKE 与 QingLuan 采用参数的最终源码确认构建及模块加载成功，候选实现的完整流程性能采集已完成。既有验证记录保留，本次发布不声明完整功能验证通过。慢参数正式统计每侧 9 次；TRINE-512-Balanced 使用前两轮每侧 6 次，第三轮中止记录保留但不纳入统计。逐参数样本数见 CSV。 [本次优化结果](docs/priority-optimization.md)。

QIMEN-PIKE 与 QingLuan 本轮各参数每侧采集 90 次，分为 3 批、每批 30 次，每批每侧预热 1 次。构建后仅通过 open/info/close 读取元数据；按用户要求停止额外 API、ABI、KAT 与模型验证。候选完整流程已经完成性能采集，本轮发布不声明完整功能验证通过。
