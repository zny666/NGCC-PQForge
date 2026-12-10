# 性能采集与发布

[English](../en/performance-collection.md) · [文档目录](../README.md) · [贡献与维护](update-rule.md)

参考数据使用 `Reference_Implementation / reference`，采用优化结果按目标架构独立保存。KEM 分别测 keygen、encaps、decaps；签名测 keygen、sign、verify；KEX 测各轮和完整协议；哈希测完整 API。完整流程与组件数据分别说明范围。

## 采集入口

先按 [构建](build.md) 编译。入口读取 `generated/selection.json`、程序和模块；安装前缀读取 `share/pqforge/selection.json`、`bin/` 和 `lib/pqforge/modules/`。选中模块缺失时报错，残留的未选中模块不采集。

```sh
python3 tools/performance.py baseline --id kem-01 \
  --build-dir /tmp/pqforge-ngcc
python3 tools/performance.py baseline --id kem-01 \
  --parameter Aigis-enc1 --samples 10 --build-dir /tmp/pqforge-ngcc
python3 tools/performance.py selected --build-dir /tmp/pqforge-build --samples 30
python3 tools/performance.py selected --build-dir /tmp/pqforge-build --backend scalar
python3 tools/performance.py optimized --build-dir /tmp/pqforge-build
python3 tools/performance.py selected --build-dir /tmp/pqforge-build --api evp
python3 tools/performance.py selected --build-dir /tmp/pqforge-install --samples 3
python3 tools/performance.py baseline --id kem-01 \
  --build-dir /tmp/pqforge-ngcc --modules /tmp/pqforge-modules \
  --output /tmp/pqforge-baseline
```

`baseline` 测参考 API，`optimized` 测 SIMD 及实际存在的 scalar 对照，`selected` 测当前构建的实际后端，可用 `--backend` 过滤，包含已构建的 asm。省略 `--id` 时按当前选择采集。`--parameter` 精确匹配参数名，参考模块可省略 `lib` 与扩展名。

`--modules` 覆盖参考模块包路径，并使用其选择范围。`modules.json` 绑定架构、来源和模块摘要；无选择范围的旧包要求完整候选覆盖，显式 `--id` 可缩小范围。混合构建请求 EVP 时，参考模块继续使用参考 API，原生集成模块使用 EVP。Provider 未构建时 native 和 reference 仍可用。

## 样本与计时

常规入口默认每参数 30 次。参考 `--samples auto` 至少 3 次、最多 30 次，完成至少 3 次后，采样阶段墙钟达到 15 秒便停止。一次慢操作可能超过该预算。签名和哈希消息为 56 字节。独立配对工具可以使用其他样本和预热策略，按各自记录解读。

常规入口先暖机，再采集并检查正确性。单操作计时不包含模块加载、播种、正确性比较和结果写出；密钥生成包含算法自身的分配与随机调用。KEX 的 `complete_protocol` 包含双方操作和协议组织开销。优先使用 `CLOCK_MONOTONIC_RAW`，记录实际计时器与分辨率。

Linux 可用 `--cpu 2` 绑核，macOS 不支持显式绑核。Apple M4 Pro 的已发布测量未硬绑核，频率、温度和缓存未固定。常见并行库的线程环境设为 1；单线程成功汇总要求实际单线程执行。

输出默认写到系统临时目录。`performance.json` 保存样本与来源/模块摘要，`comparison.csv` 保存成功操作统计，`statuses.csv` 保存失败、排除与受限状态。每参数完成后保存检查点，恢复时保留已完成样本；新采集使用新目录。

macOS 入口使用临时 `caffeinate -i` 阻止空闲睡眠。跨强制睡眠的参数测量会从暖机重测，连续三次中断记为 `interrupted_by_sleep`，运行时保持开盖。

## 数据与统计

各平台入口见 [benchmarks](../../benchmarks/README.md)。参考数据源为 `benchmarks/data/<target>/performance.json`，参考 CSV 位于 `benchmarks/ngcc/<target>/comparison.csv`，优化 CSV 位于 `benchmarks/ngcc-opt-<target>/comparison.csv`。性能排除项由 `metadata/ngcc/performance-policy.json` 定义。

CSV 保存均值、中位数、P95、样本标准差、最小值、最大值和样本数，耗时单位 µs。未测量值留空，独立实验参数使用独立名称。部分长耗时参数采用较少样本，部分测量重复固定输入案例，按实际 N 和算法 evidence 解读 P95。

极短操作可能受计时分辨率限制而测得零值；保留实际记录与状态。负数或非有限数无效。配对 CPU 计时范围与精度见 [数据质量](../../benchmarks/data/aarch64/data-quality.md)。

[`overview.csv`](../../benchmarks/overview.csv) 按候选、参数、接口与操作对齐各平台参考均值和采用优化均值。`best_us` 是采用实现的均值，`speedup` 为同平台参考均值除以采用均值。不同采集批次的总览倍数与同输入配对改动收益分别解读；字段说明见 [overview.md](../../benchmarks/overview.md)。

估算 cycles = µs × GHz × 1000，四舍五入到整数。ARM 使用假定的性能核 4.5 GHz，RVA23 使用记录的 2.2 GHz；x86_64 尚无已发布实测数据。频率与依据见 [配置](../../benchmarks/overview-frequencies.json)。

`end_to_end` 对 KEM 汇总三项操作，对签名汇总三项操作，对 KEX 直接取 `complete_protocol`，对哈希取 `hash`。已有完整流程值时直接使用，避免重复相加。

## 发布与生成

```sh
python3 tools/publish_benchmark_results.py \
  --source /tmp/pqforge-performance --output /tmp/pqforge-publication
python3 tools/generate_performance_comparison.py
python3 tools/generate_optimized_comparison.py
python3 tools/check_evidence_size.py
```

参考导出器核对状态与选择范围，参考 CSV 生成器要求全候选参考覆盖，并生成同目录的精简双语 README。局部测试结果导出到缓存查看；发布完整 CSV 时使用完整候选集的参考记录。确认后的参考记录直接覆盖对应参数，采用优化数据独立保存。

RVA23 环境须记录 `isa_profile`；K3 等子集平台使用 `RVA23U64-subset`，附完整 `isa_actual` 与 `isa_deviations`。平台要求见 [优化](optimization.md#rva23-与-k3)。

优化发布保存当前采用源码、每参数一套最终性能数据和必要说明。各算法 evidence 仅保留中文版 `README.md` 与英文版 `README-en.md`，两版及所有参数和子目录合计最多 100,000 字节。完整样本、构建记录、源码快照、日志、二进制和未采纳尝试保存在工作区外缓存。生成优化数据及 CI 均检查证据大小；实际验证范围以对应算法说明为准。


## 内存与尺寸采集

[内存与尺寸合并大表](../../benchmarks/ngcc-opt-aarch64/memory/comparison.csv) 由独立的模式样本生成。
`tools/memory.py` 使用 native、heap、stack 三种新进程测量三个案例；
`tools/generate_memory_comparison.py` 从两侧 `memory/samples.json` 重建内存和尺寸 CSV。
完整命令、计量单位和预算规则见 [内存采集说明](memory-collection.md)。
