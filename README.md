# PQForge

[English](README-en.md)

[中文 / English 文档](docs/README.md)

NGCC 全部 119 个候选算法的参考实现与优化实现，提供统一 C 接口、已知答案验证，以及三个架构上的时间、内存与尺寸实测数据。

## 论文

本仓库是以下论文的制品：

> Ningyue Zhang, Chenghao Chen, Yubo Zhao, Zhiliang An, Dawu Gu, Chi Zhang, and Pei Cao.
> **PQForge: Unified Implementation, Benchmarking, and Optimization of NGCC Post-Quantum Candidates on ARM and RISC-V.**
> Cryptology ePrint Archive, Paper 2026/3496, 2026.
> <https://eprint.iacr.org/2026/3496>

```bibtex
@misc{cryptoeprint:2026/3496,
  author       = {Ningyue Zhang and Chenghao Chen and Yubo Zhao and Zhiliang An and Dawu Gu and Chi Zhang and Pei Cao},
  title        = {{PQForge}: Unified Implementation, Benchmarking, and Optimization of {NGCC} Post-Quantum Candidates on {ARM} and {RISC}-V},
  howpublished = {Cryptology {ePrint} Archive, Paper 2026/3496},
  year         = {2026},
  url          = {https://eprint.iacr.org/2026/3496}
}
```

论文中的每张表都由本仓库的 CSV 经已提交脚本生成；附录 A 列出全部 576 个已发表参数集的优化前后时间与加速比。

## 覆盖范围

优化工作面向 AArch64 与 RVA23；x86-64 目录已接入，目前有 1 个优化候选。

| 平台 | 哈希 | KEM | KEX | 签名 | 合计 |
|---|---:|---:|---:|---:|---:|
| x86-64 | 0/35 | 1/41 | 0/9 | 0/34 | **1/119** |
| AArch64 | 35/35 | 41/41 | 9/9 | 33/34 | **118/119** |
| RVA23 | 30/35 | 39/41 | 8/9 | 27/34 | **104/119** |

表中为各类别下已集成优化源码的候选数 / 该类别候选总数。

## 快速开始

安装编译器、Python 3.9+、CMake、OpenSSL 3 与 GMP；macOS ARM64 还需 MPFR。详见[构建指南](docs/zh/build.md)。

```sh
python3 tools/build_ngcc.py --source vendor/ngcc --output /tmp/pqforge-ngcc-build
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel 4
ctest --test-dir build --output-on-failure
build/pqforge ngcc list vendor/ngcc
build/pqforge ngcc test vendor/ngcc/kem-01/lib/libAigis-enc1.so
```

算法源码随仓库提供，清单保留源码 commit、作者声明与输入摘要；见 [vendor](vendor/README.md)。

## 数据与文档

| 主题 | 入口 |
|---|---|
| 候选名称与目录 ID | [全部 119 个候选](vendor/CANDIDATES.md) |
| 参考源码 | `vendor/ngcc/`；适配层在各候选的 `pqforge/` 目录 |
| 优化源码 | `vendor/ngcc-opt-x86_64/`、`vendor/ngcc-opt-aarch64/`、`vendor/ngcc-opt-rva23/` |
| 优化方法与证据 | [AArch64 算法说明](benchmarks/ngcc-opt-aarch64/evidence)，按候选 ID 组织 |
| C 接口与失败语义 | [接口约定](docs/zh/api.md)、[NGCC 接口](docs/zh/ngcc.md) |
| 示例 | [C 示例](examples/kem.c)、[OpenSSL EVP 示例](examples/evp.c) |
| OpenSSL Provider | [集成指南](docs/zh/provider.md)，覆盖 Scloud+ 与 Frost |
| KAT 与功能测试 | `tests/`、[KAT 策略](docs/zh/ngcc.md#验证与-kat) |
| 性能数据（时间） | [三平台总览](benchmarks/overview.csv)（[字段说明](benchmarks/overview.md)）、[性能索引](benchmarks/README.md)、[采集指南](docs/zh/performance-collection.md) |
| 内存与尺寸数据 | AArch64：[合并大表](benchmarks/ngcc-opt-aarch64/memory/comparison.csv)、[参考数据](benchmarks/ngcc/memory/aarch64/README.md)、[优化数据](benchmarks/ngcc-opt-aarch64/memory/README.md) · RVA23：[合并大表](benchmarks/ngcc-opt-rva23/memory/comparison.csv)、[参考数据](benchmarks/ngcc/memory/rva23/README.md)、[优化数据](benchmarks/ngcc-opt-rva23/memory/README.md) · [测量方法](docs/zh/memory-collection.md) |
| 架构与设计 | [架构指南](docs/zh/architecture.md) |
| 选择性构建 | [候选、参数与后端选择](docs/zh/build.md#选择候选参数与后端) |
| 参与贡献 | [更新与贡献规则](docs/zh/update-rule.md) |

干净检出可构建 119 个候选、589 个模块，通过 15/15 框架回归，加载全部已安装模块，并运行 6 个选定工作流与一个独立 C 消费者。见[验收摘要](tests/results/source-delivery.json)。

采集新的时间数据：

```sh
python3 tools/performance.py baseline --id kem-01
python3 tools/performance.py baseline --samples auto
```

默认输出到系统临时目录。[采集指南](docs/zh/performance-collection.md) 说明全部选项与发表表格的生成方式。

<!-- memory-data:start -->
<!-- memory-data:aarch64:start -->
## 内存与尺寸数据（AArch64）

参考与优化实现的堆工作区、活堆、栈水位与常驻集实测（macOS ARM64，Apple 区分配器），1158/1173 个配置完整，578 组配对。

[合并大表](benchmarks/ngcc-opt-aarch64/memory/comparison.csv) · [参考数据](benchmarks/ngcc/memory/aarch64/README.md) · [优化数据与对比](benchmarks/ngcc-opt-aarch64/memory/README.md) · [测量方法](docs/zh/memory-collection.md)
<!-- memory-data:aarch64:end -->

<!-- memory-data:rva23:start -->
## 内存与尺寸数据（RVA23）

参考与优化实现的堆工作区、活堆、栈水位与常驻集实测（Linux riscv64，glibc 分配器），1083/1092 个配置完整，503 组配对。

[合并大表](benchmarks/ngcc-opt-rva23/memory/comparison.csv) · [参考数据](benchmarks/ngcc/memory/rva23/README.md) · [优化数据与对比](benchmarks/ngcc-opt-rva23/memory/README.md) · [测量方法](docs/zh/memory-collection.md)
<!-- memory-data:rva23:end -->
<!-- memory-data:end -->

## 仓库结构

`docs/` 下 `zh/` 与 `en/` 分别存放中英文文档。其余目录中，默认 Markdown 文件为中文，对应的 `*-en.md` 为英文。

仓库保留可运行源码、必要的构建与测试工具、使用文档、当前验证证据，以及已发表的时间、内存与尺寸结果。草稿、一次性实验、完整执行日志与无效测量留在工作区之外的本地缓存中。算法来源、冻结的 KAT 与复现所需输入随源码保留。

`src/core/` 处理公共对象、分发与接口。优化目录按候选 ID 与后端细分。各后端所需的指令扩展见[源码目录指南](vendor/README.md)。

## 许可证

PQForge 自有代码采用 [Apache License 2.0](LICENSE)。随附的第三方源码保留其作者声明。见[源码目录指南](vendor/README.md)与各候选目录下的来源清单。
