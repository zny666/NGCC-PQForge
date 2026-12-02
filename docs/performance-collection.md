# 性能采集

测量按算法参数、实际后端和接口分别记录。每个实例先暖机，再执行带正确性检查的独立样本；KEM 测密钥生成、封装和解封装，签名测密钥生成、签名和验签，KEX 测各轮及完整协议，哈希测调用耗时和吞吐。

计时范围为 API 操作，加载、缓冲区分配、播种、正确性比较及结果落盘位于操作计时外。KEX 的 `complete_protocol` 包含双方和协议组织开销。优先使用 `CLOCK_MONOTONIC_RAW`，不可用时使用 `CLOCK_MONOTONIC`；原始记录保存实际计时器及分辨率。摘要提供中位数、均值、P95、标准差和实际样本数；未读取硬件周期时 `cycles` 为 null。

## 工具

推荐使用 `tools/performance.py`。先按[构建说明](build.md)编译参考模块和框架；默认读取 `build/` 中的程序和 `vendor/ngcc/*/lib/` 中的参考模块：

```sh
# 单候选的全部参考参数
python3 tools/performance.py baseline --id kem-01
# 指定参考参数、样本数
python3 tools/performance.py baseline --id kem-01 --parameter Aigis-enc1 --samples 10
# 全部参考候选；auto 对慢参数限制采样预算
python3 tools/performance.py baseline --samples auto
# 本机 SIMD 与同接口 scalar 对照
python3 tools/performance.py optimized --id kem-35
python3 tools/performance.py optimized --id kem-35 --api evp
# 自定义构建/模块目录与输出；输出目录须尚不存在
python3 tools/performance.py baseline --id kem-01 \
  --build-dir /tmp/pqforge-build --modules /tmp/pqforge-modules \
  --output /tmp/pqforge-baseline
```

入口默认每参数采样 30 次。`--id` 省略时选择全部参考候选或本机所有可用 SIMD 算法；`--parameter` 精确匹配模块名（可省略 `lib` 和扩展名），集成参数使用 `128-aes` 等名称。`--modules` 也支持带 `modules.json` 的模块包，并在执行前核验架构、源码 pin 和模块摘要。缺少参考候选时提示先构建，避免把局部结果当作全量。Linux 可加 `--cpu 2` 严格绑核，macOS 显式请求绑核时会报错。

`baseline` 只调用参考 API；`optimized` 从本机 registry 选择 NEON、AVX2 或 RVV，并采集匹配的 scalar 对照。Frost 仅标量，因此不会进入 SIMD 优化采集。EVP 默认使用 `build/ossl-modules`，可用 `--provider-path` 指定其他目录。

输出默认写到系统临时目录；命令开始时打印路径。目录中 `performance.json` 保留样本和源码/二进制摘要，`comparison.csv` 保存成功操作统计（µs），`statuses.csv` 单列失败、排除项。每参数完成后保存检查点；Ctrl+C 会恢复暂停的验证任务并保存已完成样本。当前便捷入口不续跑，重新执行时使用新目录。当前操作失败后继续处理其余参数，整次命令以非零退出码报告失败。正式发布表由已有最终数据重新生成：

```sh
python3 tools/generate_performance_comparison.py
```

生成器按实测目标写入结果：参考 baseline 放在 `benchmarks/ngcc/<target>/COMPARISON.md` 和 `comparison.csv`，优化及同接口 scalar 对照放在 `benchmarks/ngcc-opt-<target>/`；native 与 EVP 分表。本机目标使用 `aarch64`，另选定 `x86_64` 与 `rva23`。优化后端与记录的测量架构不匹配时拒绝生成；RVA23 需要测量环境明确记录 `isa_profile: RVA23U64`。

当前表格的唯一输入为 `benchmarks/data/aarch64/performance.json`。其他目标实测后可指定数据文件，生成器从测量证据选择输出目录：

```sh
python3 tools/generate_performance_comparison.py \
  --data benchmarks/data/x86_64/performance.json
```

以下工具用于需要额外构建证据或完整续跑控制的采集：

- `tools/benchmark.py`：批量测量已集成的 Scloud+/Frost native 或 EVP 接口。
- `tools/benchmark_ngcc.py`：按候选采集参考接口，可通过 Linux `--cpu` 设置并核对单 CPU affinity；不支持时明确失败。
- `tools/benchmark_all.py`：macOS 全量串行采集，逐模块校验构建摘要并保存检查点。它暂停本机 PQForge 验证任务，退出时恢复；独立 watchdog 处理监督进程意外退出。

macOS 采集期间使用临时 `caffeinate -i` 阻止空闲睡眠，退出时释放；合盖等强制睡眠仍可能发生。采集程序比较包含睡眠的连续时钟与排除睡眠的 uptime 时钟，增量超过 0.5 秒即作废当前参数本次运行，保存失效记录并从暖机重测，最多三次。三次均被睡眠中断的参数单列为 `interrupted_by_sleep`，不进入性能汇总。此前已完成的参数结果保留。测量期间需保持开盖。

全量采集使用新输出目录；原始运行目录建议放在 `/tmp` 或系统缓存中：

```sh
python3 tools/package_ngcc.py \
  --build-reports /tmp/pqforge-ngcc-build/build.json --output /tmp/pqforge-modules
python3 tools/benchmark_all.py \
  --runner "$PWD/build/pqforge-ngcc" --binary "$PWD/build/pqforge" \
  --package /tmp/pqforge-modules --build-report /tmp/pqforge-ngcc-build/build.json \
  --source-receipt vendor/ngcc/upstream.json \
  --provider-path "$PWD/build/ossl-modules" --output /tmp/pqforge-performance
```

默认固定采样为 30 次。全量 NGCC 使用 `auto`：至少 3 次、最多 30 次；在至少完成 3 次后，采样阶段墙钟时间达到 15 秒便停止。该预算包含阶段内校验和落盘，暖机不计入；一次完整慢操作可能超过预算。Scloud+/Frost 每组合 30 次，NGCC 签名和哈希消息为 56 字节。小样本 P95 需结合 N 解读。

## 当前本机条件

Apple M4 Pro/macOS 共 10 个性能核、4 个能效核。公开 affinity 接口未提供本机硬绑核，实际口径为单线程、未硬绑核，核心隔离不作断言。常见并行运行库的线程环境设为 1；采样进程线程数按 PID 匹配数据行，排除 macOS `ps -M` 的表头。短任务可能来不及观察；观察到多线程的结果不进入单线程成功汇总。

本机原始时钟分辨率为 42 ns，普通单调时钟为 1000 ns。源码范围保留全部 589 个参考模块。AArch64 参考表保留 589 个参考条目，其中 580 个成功、5 个排除、4 个官方受限；AArch64 优化表保留 20 个 Scloud+ scalar/NEON、native/EVP 组合。完整证据还包含 Frost 标量集成采样。UVW 签名三参数仅作源码和功能集成；TRINE-512 的 Balanced、ShortSig 两参数暂不测量，其他 TRINE 参数继续测量。五个排除项的性能记为 `excluded`，样本数为 0。UVW 的完整 KAT 待完成记录不阻塞其他候选性能与优化。每项单独处理，失败和受限项继续保留；实验参数独立标识。样本成功表示 API 校验通过，完整 KAT 仍按验证记录分别追踪。

候选的采集范围由 `metadata/ngcc/optimization-queue.json` 中的 `performance_collection` 决定；`performance_excluded_modules` 可按模块排除个别参数。全量工具在参数之间读取策略更新，当前操作运行至结束。被排除的参数保留状态，不执行性能命令。续跑保持测量程序、模块包、构建报告与源码收据一致；更新采集程序须提供 `--collector-update-reason`，记录采集工具新旧摘要和已有样本来源。

极短的接口或无需工作的协议步骤可能测得 0 ns。原始值按实际计时结果保留，摘要记录零值样本数；中位数为 0 时标记 `below_clock_resolution`，不解释为操作真实成本为零，也不据此认定功能失败。负数或非有限数仍视为无效计时。

## 发布数据

运行输出包含原始样本、JSON/CSV 汇总、状态表及进程恢复记录。正式仓库保留必要原始样本、统计表、环境和源码/二进制摘要；完整日志、逐次检查点、进程信息及失效测量留在本地缓存。数据入口见 [benchmarks](../benchmarks/README.md)。

`tools/publish_benchmark_results.py` 仅接受已完成且恢复了验证进程的运行目录；检查参数覆盖与原始样本摘要后导出到新的暂存目录。核对后将确认的数据纳入对应目标的 `benchmarks/data/<target>/`，重新生成表格：

```sh
python3 tools/publish_benchmark_results.py \
  --source /tmp/pqforge-performance --output /tmp/pqforge-publication
```
