# NGCC 第 1 轮复现测试框架

[English](<UPSTREAM-README-en.md>)

本页保留上游项目的目录与历史说明。PQForge 当前入口：[源码与来源](../README.md) · [性能结果](../../benchmarks/README.md) · [贡献与维护](../../docs/zh/update-rule.md)。下文的 `performance/` 等路径属于上游布局。

为 <https://ngcc.dev> 发布的发现提供构建工具和可运行复现程序。对于包含**参考实现**的候选，直接从提交方源码为每个参数集编译一个共享库，像官方 `KAT_*.c` 生成器一样通过官方 ICCS API 驱动。运行时发现由候选本地复现程序或 `tools/ngcc_attack` 检查；其他发现采用静态检查或有记录的源码审查。

本仓库包含所需候选参考源码及 FEILIAN RTL 证据源码。不运行任何候选 Makefile、CMake 脚本、其他提交脚本或预编译二进制。每个 `<id>/Makefile` 显式列出源码，以固定标志编译（见 `api/README.md` 的“每个候选 Makefile 遵循的规则”）。

全部 119 个提交包的软件源码和头文件，包括优化/AVX2 和 ARM 变体，保留原始路径以供独立性能评估 (`performance/README.md`)：每候选 `<id>/perf_<system>.md` 报告在固定频率主机测得，原始证据在 `performance/data/<system>/`，与安全发现分开。十一月补充测量了两台基准机器上的 ML-KEM、ML-DSA 和 XOF 输出速度。Arm 结果 (`performance/supplement/summary_arm_1.md`) · x86 结果 (`performance/supplement/summary_x86_1.md`)

本仓库与 NICCS 无隶属关系。`SOURCE_ARCHIVES.md` 记录所含源码来源的官方提交归档。

## 快速开始

```sh
make -C api harness                  # bin/ngcc_kat, the KAT harness
make tools                           # generic runtime witness programs
make -C kem-01 && make -C sign-07    # <id>/lib/lib<instance>.so
make -C kem-01 test                  # reproduce the submitted KATs (kat.sha256)
tools/reproduce.sh                   # run every reproducer and its controls
tools/reproduce.sh kem-01            # or one candidate
tools/reproduce.sh kem-13            # DKEM's three runtime findings, all parameter sets
make design-audit                    # static specification/parameter findings
make check-vulnerabilities           # validate all stable vulnerability IDs
make check-reference-data            # validate all specs and parameter records
make check-publishable-files          # exclude ZIPs, full vectors, IP paperwork
```

`make -j8 all test` 构建并对全部纳入候选执行 KAT 测试。库构建后运行 `make reproduce`。基本依赖为 gcc、GNU make、Python 3、CMake、`pdftotext`；部分候选 Makefile 还需要 GMP 或 OpenSSL 开发库。完整复现套件还需要 clang（kem-06 ASan 检查）、NumPy 和 SciPy（Python 证据程序）、SageMath（kex-08-1、sign-15-4、kem-09-2）。FEILIAN `hash-10-2` RTL 证据程序需要 Verilator 和 C++ 编译器。sign-15-4 优化构建需要支持 AVX2 的 CPU。若干证据程序通过网络获取单独发布并固定提交的材料：sign-10-2、sign-16-2、sign-18-5、sign-25-3、kem-06-1 密文扩展、kem-30-1、kem-35-1、kex-06-2、sign-21-1、sign-22-4、sign-28-1/-2。kem-09-2 和 kem-18-2 估算需要其报告记录的固定 lattice-estimator 检出版本。sign-18-5 证据程序只加载此框架构建的 Origami 库，需要 Python SM3 支持。

依赖网络的证据程序无法获取固定材料时报告 `SKIP`。约十分钟的 `sign-28-2` 填充扫描默认不进入未过滤运行；使用 `tools/reproduce.sh sign-28` 或设置 `NGCC_SLOW=1` 纳入它。

默认 Python 缺少 NumPy 或 Sage 时，将证据程序指向适当环境，例如：

```sh
AMOEBA_PYTHON=/path/to/sage/bin/python \
NIIKE_PYTHON=/path/to/sage/bin/python \
NGCC_SAGE_PYTHON=/path/to/sage/bin/python \
  tools/reproduce.sh
```

QUBE 参考树与提交的顶层 KAT 文件有已记录的不匹配：预计 `make -C kem-33 test` 报告四项 `MISMATCH` 和一项 `NOKAT`。见 `kem-33/README.md`；这不影响独立的 `kem-33-1` 证据程序。

## 布局

```
api/            KAT harness (bin/ngcc_kat), link shim, generic make rules; api/README.md
tools/          ngcc_attack.c reproducer, reproduce.sh runner; tools/README.md
performance/    benchmark campaign, reports, published evidence, source importer
security/       vulnerability inventory, focused validators and crash-safe witnesses
data/           machine-readable parameters, candidate metadata and spec provenance
<id>/           specification and extracted pseudocode/parameters for every candidate;
                constant_time.md source review for every candidate;
                fixing_cost.md estimate of what repairing its Critical findings
                costs in size and speed, with fixing_cost_*.py helpers where a
                figure needs a script (rules in security/FIXING_COST_ANALYSIS.md,
                helpers listed in security/FIXING_COST_HELPERS.md);
                included reference sources and a Makefile where needed by this harness,
                kat.sha256 manifest, and patches/ where shipped source cannot
                compile as-is; kex-02, kex-05, sign-03 and kem-29 also have
                candidate-local reproducer source
downloads.csv   candidate list with archive URLs from niccs.org.cn
download.sh     optional: fetch original archives into orig/<id>/orig.zip
extract.sh      optional: unpack an original archive for provenance checks
SOURCE_ARCHIVES.md  archive sizes and SHA-256 digests for included candidates
```

候选编号（`sign-NN`、`kem-NN`、`kex-NN`、`hash-NN`）遵循官方第 1 轮列表。每个候选均有提交规范及可读的算法和参数表提取稿。每个提交实现实例也列入 `data/parameters.csv`。保留每个提交包的软件源码和头文件，但没有 Makefile 的目录尚非构建目标。检查原始包中的非源码材料时，使用 `IDS=<id> ./download.sh`；打开 ZIP 前按 `SOURCE_ARCHIVES.md` 校验。可选的完整提取命令 `./extract.sh <id>` 可能生成被忽略的本地向量和文档。

不纳入提交的测试向量文件：紧凑 `kat.sha256` 清单让 `make test` 将新生成向量与全部必需参考摘要比较，无需保留数 GB 文本文件。原始 ZIP 和其他大型包材料可在本地保存以核查来源，但被 Git 忽略。添加文件前运行 `make check-publishable-files`；它检查已跟踪文件及 Git 通常会添加的文件，同时允许候选规范和性能指南。

每个已发布问题在 `security/vulnerabilities.csv` 中以稳定 `xxx-yy-z` ID 标识。验证字段区分运行时证据、静态检查、两者均覆盖的发现，以及未声称具有低成本自动证据的审查发现。公开报告正文维护于 <https://ngcc.dev/reports/>；此框架不携带不完整报告副本。

`api/drng.c`、`api/auxfunc.c`、`api/API_PKC` 和 `api/API_CryptHash` 树是未修改的官方 NICCS API 包文件；框架为未附带自身副本的实例目录链接官方 DRNG。
