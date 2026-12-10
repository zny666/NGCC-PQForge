# 内存与尺寸测评

[English](../en/memory-collection.md) · [文档目录](../README.md)

PQForge 提供 AArch64 参考与优化实现的内存和尺寸数据。**[合并大表](../../benchmarks/ngcc-opt-aarch64/memory/comparison.csv)**
按模块路径对齐配置，同一行包含两侧内存峰值、差值、案例数、状态、声明容量及实际长度范围。
当前覆盖与完整配对数由 [参考目录](../../benchmarks/ngcc/memory/aarch64/README.md) 和
[优化与对比目录](../../benchmarks/ngcc-opt-aarch64/memory/README.md) 自动汇总。

## 数据与目录

内存数据沿用参考实现和目标架构的基准层级。AArch64 的路径如下：

```text
benchmarks/
  ngcc/memory/aarch64/
    README.md、README-en.md
    modules.csv、operations.csv、sizes.csv、samples.json
  ngcc-opt-aarch64/memory/
    README.md、README-en.md
    modules.csv、operations.csv、samples.json、environment.json
    comparison.csv、sizes.csv、statuses.csv、summary.csv、candidates.csv、fields.csv
```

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

本批次源码固定为 [e112f59](https://github.com/zny666/NGCC-PQForge/tree/e112f59bd602de5db7d0344be467ef1b423d9a0c)，
环境为 Apple M4 Pro / macOS ARM64。每个实现配置使用三个固定种子与消息案例，消息长度为 56 byte。
native、heap、stack 三种模式分别启动新进程，同一案例的公开输出校验值需跨模式一致。
每次流程还执行共享秘密比较、验签或哈希验证。

采集器默认且最多同时运行四个测试子进程，并通过环境变量限制常见数值库线程。
历史首批使用五个进程，后续调整为四个；环境文件保留实际设置。
每个成功模式立即写入检查点，慢配置补测复用身份摘要一致的有效记录。
最终样本直接合并到原配置行，主表保留全覆盖状态与有效观察数。

## 指标与尺寸

CSV 字节字段使用 byte。合并表的 `reference_` 和 `optimized_` 前缀区分两侧实现。
模块路径是配置标识；少数模块返回相同参数名，合并键包含实现和模块路径。

* `heap_workspace_peak_bytes`：一次 API 调用中新分配、同时存活的申请字节峰值，包含其依赖库分配。调用前已有输入输出缓冲区归入进程存活堆。
* `heap_live_peak_bytes`：整个进程被拦截到的存活申请字节峰值，包含框架及已有缓冲区。追踪范围为标准分配接口，直接 mmap、显式 malloc zone、自定义分配器和分配器管理开销在其范围之外。
* `stack_touched_peak_bytes`：128 MiB 私有 pthread 栈的实际改写水位，包含 API 包装函数，并保留 128-byte red zone 底限。未改写的栈预留空间会影响该方法识别栈深度的能力。
* `rss_peak_bytes`：native 新进程的 Darwin `ru_maxrss`，覆盖模块加载、框架、输入输出、完整流程和验证。每配置保留三次原生观察的最小值、中位数与最大值。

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
python3 tools/check_documentation.py --source-root .
```

生成器读取两侧 `memory/samples.json` 和优化侧 `memory/environment.json`，重建 CSV、
两侧目录说明及首页内存覆盖数字。链接检查器检查仓库文档中的本地路径和标题锚点。

从原始采集缓存导入时，目录需直接包含 `raw-measurements.json`、`declared-sizes.csv`、
`environment.json` 和 `excluded-and-restricted.json`，再提供同版本候选清单：

```sh
python3 tools/generate_memory_comparison.py --archive /path/to/cache \
  --inventory vendor/ngcc/inventory.json --output-root . --target aarch64
```

## 构建、校准与采集

需要 macOS ARM64、Apple Clang、CMake、Python 3.9+，以及官方构建器需要的 OpenSSL 3、GMP、MPFR。
构建和采集按阶段执行：

```sh
python3 tools/memory.py build --repo . --cache /path/outside-repo \
  --workers 4 --openssl-root /opt/homebrew/opt/openssl@3
python3 tools/memory.py calibrate --cache /path/outside-repo
python3 tools/memory.py sizes --cache /path/outside-repo
python3 tools/memory.py collect --cache /path/outside-repo \
  --workers 4 --cases 3 --timeout 35 --scope-file /path/to/scope.json
```

可用 `--build-dir`、`--reference-modules`、`--optimized-modules`、`--runner`、`--heap-library`
复用已有构建。`sizes` 读取模块元数据。子进程工作目录为缓存目录，默认缓存位于系统临时目录。

续跑核对模块、runner、堆探针 SHA256 和案例数；身份变化要求使用新缓存。
预算变化保留有效观察并记录预算历史。失败和超时用 `--retry-failed` 继续未完成模式。
采集器检查模式／案例唯一性、身份、操作结果、追踪溢出及跨模式输出一致性。

## 慢配置预算

慢配置的每案例、每模式单进程预算根据对应实现的 ARM 性能表推导。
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
