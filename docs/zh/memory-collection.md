# 内存与尺寸测评

[English](../en/memory-collection.md) · [文档目录](../README.md)

PQForge 提供 AArch64 与 RVA23 参考及优化实现的内存和尺寸数据。合并大表
（[AArch64](../../benchmarks/ngcc-opt-aarch64/memory/comparison.csv) · [RVA23](../../benchmarks/ngcc-opt-rva23/memory/comparison.csv)）
按模块路径对齐配置，同一行包含两侧内存峰值、差值、案例数、状态、声明容量及实际长度范围。
当前覆盖与完整配对数由各目标的 [参考目录](../../benchmarks/ngcc/memory/aarch64/README.md) 和
优化与对比目录（[AArch64](../../benchmarks/ngcc-opt-aarch64/memory/README.md) · [RVA23](../../benchmarks/ngcc-opt-rva23/memory/README.md)）自动汇总。

两个目标使用不同操作系统分配器：AArch64 为 macOS / Apple 区分配器，RVA23 为 Linux / glibc。
**绝对字节数不可跨目标直接比较**；同一目标内的参考与优化差值才有意义。

## 数据与目录

内存数据沿用参考实现和目标架构的基准层级。路径按目标 `<target>`（`aarch64` 或 `rva23`）展开：

```text
benchmarks/
  ngcc/memory/<target>/
    README.md、README-en.md
    modules.csv、operations.csv、sizes.csv、samples.json
  ngcc-opt-<target>/memory/
    README.md、README-en.md
    modules.csv、operations.csv、samples.json、environment.json
    comparison.csv、sizes.csv、statuses.csv、summary.csv、candidates.csv、fields.csv
```

下表以 AArch64 为例，RVA23 将路径中的 `aarch64` 换成 `rva23` 即可。

| 文件 | 内容 |
|---|---|
| [合并主表](../../benchmarks/ngcc-opt-aarch64/memory/comparison.csv) | 全部参考配置的两侧内存、尺寸、状态及完整配对差值 |
| [参考模块](../../benchmarks/ngcc/memory/aarch64/modules.csv) / [优化模块](../../benchmarks/ngcc-opt-aarch64/memory/modules.csv) | 本侧模块峰值、各模式案例数与失败原因 |
| [参考操作](../../benchmarks/ngcc/memory/aarch64/operations.csv) / [优化操作](../../benchmarks/ngcc-opt-aarch64/memory/operations.csv) | API 操作的堆工作空间、存活堆与栈水位 |
| [尺寸明细](../../benchmarks/ngcc-opt-aarch64/memory/sizes.csv) | 两侧全部已构建模块的声明与实际尺寸；参考目录另有本侧尺寸表 |
| [状态明细](../../benchmarks/ngcc-opt-aarch64/memory/statuses.csv) | 每个参考配置的两侧状态，含缺少优化实现占位 |
| [参考样本](../../benchmarks/ngcc/memory/aarch64/samples.json) / [优化样本](../../benchmarks/ngcc-opt-aarch64/memory/samples.json) | 可重建表格的模式、案例、操作和尺寸记录 |
| [环境与来源](../../benchmarks/ngcc-opt-aarch64/memory/environment.json) | 提交、测量方法、探针、输入摘要及慢配置预算 |
| [字段说明](../../benchmarks/ngcc-opt-aarch64/memory/fields.csv) | 字段单位、定义及空白语义 |

时间数据保存在 `benchmarks/ngcc/<target>/comparison.csv`、`benchmarks/ngcc-opt-<target>/comparison.csv`；
其参考样本保存在 `benchmarks/data/<target>/performance.json`。内存 CSV 与样本位于各侧 `memory/` 子目录。
详细日志、源码归档和构建产物保存在仓库外的采集缓存。

## 测量流程

AArch64 批次源码固定为 [e112f59](https://github.com/zny666/NGCC-PQForge/tree/e112f59bd602de5db7d0344be467ef1b423d9a0c)，
环境为 Apple M4 Pro / macOS ARM64。RVA23 批次在 SpacemiT K3（RVA23U64 子集，VLEN=256）上原生采集，
环境为 Linux riscv64 / glibc，编译器与 ISA 字符串记录在该目标的 `environment.json`。
RVA23 采集时仓库 HEAD 为 [7c4ad9f](https://github.com/zny666/NGCC-PQForge/tree/7c4ad9f3eaa1594790b02922c7dd26cb0dba8bf3)，
参考源码 pin 为 `455fed5b`；探针源码与二进制哈希见 `environment.json` 的
`probe_source_sha256`、`measurement_binary_sha256`、`heap_probe_binary_sha256`。
每个实现配置使用三个固定种子与消息案例，消息长度为 56 byte。
RVA23 批次另有 6 个**仅有参考侧**、单次流程达 183–2309 s 的配置记一个案例：
它们没有优化对照，任何配对差值都不依赖它们，而三案例三模式会各占用数小时板机时间。
逐配置的 `requested_samples` 如实记录案例数，`environment.json` 的 `collection_notes` 列出这些配置与理由。
native、heap、stack 三种模式分别启动新进程，同一案例的公开输出校验值需跨模式一致。
每次流程还执行共享秘密比较、验签或哈希验证。

采集器默认且最多同时运行四个测试子进程，并通过环境变量限制常见数值库线程。
历史首批使用五个进程，后续调整为四个；环境文件保留实际设置。
RVA23 采集可用 `--cores` 把子进程逐一绑定到指定核心，并用 `--timeout-scale` 放大墙钟预算，
使并行 contention 不会造成假超时；内存测量不要求计时精度，但绑核仍限制在同一 CPU 簇内。
每个成功模式立即写入检查点，慢配置补测复用身份摘要一致的有效记录。
最终样本直接合并到原配置行，主表保留全覆盖状态与有效观察数。

## 指标与尺寸

CSV 字节字段使用 byte。合并表的 `reference_` 和 `optimized_` 前缀区分两侧实现。
模块路径是配置标识；少数模块返回相同参数名，合并键包含实现和模块路径。

* `heap_workspace_peak_bytes`：一次 API 调用中新分配、同时存活的申请字节峰值，包含其依赖库分配。调用前已有输入输出缓冲区归入进程存活堆。
* `heap_live_peak_bytes`：整个进程被拦截到的存活申请字节峰值，包含框架及已有缓冲区。追踪范围为标准分配接口，直接 mmap、显式 malloc zone、自定义分配器和分配器管理开销在其范围之外。AArch64 用 macOS 区插桩，RVA23 用 `LD_PRELOAD` 符号插桩；glibc 内部不经 PLT 的分配（stdio 缓冲、locale 等）不在 RVA23 追踪范围内。
* `stack_touched_peak_bytes`：128 MiB 私有 pthread 栈的实际改写水位，包含 API 包装函数，并保留 128-byte red zone 底限。未改写的栈预留空间会影响该方法识别栈深度的能力。
* `rss_peak_bytes`：native 新进程的峰值常驻集，覆盖模块加载、框架、输入输出、完整流程和验证。每配置保留三次原生观察的最小值、中位数与最大值。AArch64 读 Darwin `ru_maxrss`（单位 byte）；RVA23 读 `/proc/self/status` 的 `VmHWM`（单位 kB，换算为 byte），因为 Linux `getrusage` 的 `ru_maxrss` 会跨 fork+exec 继承父进程高水位，把采集器自身内存计入子进程。

模块堆与栈峰值取各操作峰值的最大值。三种指标分别来自对应模式，RSS 统计使用 native 观察。
`delta_* = optimized-reference`，降低比例为 `100*(reference-optimized)/reference`；
两侧完整通过时计算，参考为零时降低比例留空。空白表示缺测或不适用，已观察的零保留为 0。
三案例结果描述这批输入的观测峰值；RSS 范围重叠字段描述两侧观察区间。

声明尺寸来自模块元数据，实际长度来自成功 API 返回值。签名同时列出容量上限和实际最小／最大长度；
KEX 声明公私钥为双方容量最大值，实际 A/B 密钥和每案例各轮消息向量分别记录。
Hash 使用摘要字段，KEX 的有效零长度字段保留为 0。
完整配对还逐案例检查实际长度与公开输出校验值。

## 重建表格与同步文档

只需 Python 3.9+ 标准库：

```sh
python3 tools/generate_memory_comparison.py --source-root . --output-root . --target aarch64
python3 tools/generate_memory_comparison.py --source-root . --output-root . --target rva23
python3 tools/check_documentation.py --source-root .
```

生成器读取两侧 `memory/samples.json` 和优化侧 `memory/environment.json`，重建 CSV、
两侧目录说明及首页内存覆盖数字。首页内存区块按目标分段，发布一个目标不会覆盖另一个目标的数字。
链接检查器检查仓库文档中的本地路径和标题锚点。

从原始采集缓存导入时，目录需直接包含 `raw-measurements.json`、`declared-sizes.csv`、
`environment.json` 和 `excluded-and-restricted.json`，再提供同版本候选清单：

```sh
python3 tools/generate_memory_comparison.py --archive /path/to/cache \
  --inventory metadata/ngcc/candidates.json --output-root . --target aarch64
```

## 构建、校准与采集

AArch64 需要 macOS ARM64、Apple Clang、CMake、Python 3.9+；
RVA23 需要 Linux riscv64、GCC、Python 3.9+，并在目标板上原生构建。
两侧都需要官方构建器使用的 OpenSSL 3、GMP、MPFR。
`tools/memory.py` 按宿主自动选择探针：macOS 用 `heap_darwin.c` + `stack_arm64.S`，
Linux riscv64 用 `heap_linux.c` + `stack_riscv.S`。构建和采集按阶段执行：

```sh
python3 tools/memory.py build --repo . --cache /path/outside-repo \
  --workers 4 --openssl-root /opt/homebrew/opt/openssl@3
python3 tools/memory.py calibrate --cache /path/outside-repo
python3 tools/memory.py sizes --cache /path/outside-repo
python3 tools/memory.py collect --cache /path/outside-repo \
  --workers 4 --cases 3 --timeout 35 --scope-file /path/to/scope.json
```

RVA23 复用已有核心构建与模块目录、并按核绑定并行采集的示例：

```sh
python3 tools/memory.py build --repo . --cache /path/outside-repo \
  --build-dir /path/to/core-build --skip-core --workers 4
python3 tools/memory.py calibrate --cache /path/outside-repo --cores 2 --timeout 180
python3 tools/memory.py collect --cache /path/outside-repo \
  --build-dir /path/to/core-build --workers 4 --cases 3 \
  --cores 2,3,4,5 --timeout-scale 4 --timeout 180 --commit <revision>
```

`--skip-reference`、`--skip-optimized`、`--skip-core` 分别跳过对应构建阶段。
工作副本没有 `.git` 时用 `--commit` 记录版本。

可用 `--build-dir`、`--reference-modules`、`--optimized-modules`、`--runner`、`--heap-library`
复用已有构建。`sizes` 读取模块元数据。子进程工作目录为缓存目录，默认缓存位于系统临时目录。

续跑核对模块、runner、堆探针 SHA256 和案例数；身份变化要求使用新缓存。
预算变化保留有效观察并记录预算历史。失败和超时用 `--retry-failed` 继续未完成模式。
采集器检查模式／案例唯一性、身份、操作结果、追踪溢出及跨模式输出一致性。

## 慢配置预算

慢配置的每案例、每模式单进程预算根据对应实现、对应目标的性能表推导
（`benchmarks/ngcc/<target>/comparison.csv` 与 `benchmarks/ngcc-opt-<target>/comparison.csv`）。
KEM 累计 keygen、encaps、decaps；签名累计 keygen、sign 和两次 verify；
KEX 累计 init、pass、derive。各操作使用已观察 `max_us`，缺失时依次使用 `p95_us`、`mean_us`。

原生预算为 `max(60, ceil30(3×累计秒数+30))`，堆为原生两倍，
栈为 `ceil30(1.25×原生+15)`。余量覆盖输入变化、并发负载和探针开销。
累计的操作最大值用于预算，案例数保持三个。

```sh
python3 tools/memory.py plan \
  --timing-reference benchmarks/ngcc/aarch64/comparison.csv \
  --timing-optimized benchmarks/ngcc-opt-aarch64/comparison.csv \
  --statuses benchmarks/ngcc-opt-aarch64/memory/statuses.csv \
  --plan-output /path/outside-repo/timeout-budgets.json
python3 tools/memory.py collect --cache /path/outside-repo \
  --timeout-plan /path/outside-repo/timeout-budgets.json \
  --only-plan --retry-failed --workers 4 --cases 3
```

预算 JSON 与 CSV 保留性能表 SHA256、参数别名、操作次数和三个模式的秒数。
BIKE_512 映射到 BIKE_v2_512，vdoo_512 映射到 VDOO-512。
