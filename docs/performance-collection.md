# 性能采集

参考数据使用 `Reference_Implementation / reference`，覆盖全部 119 个候选；[AArch64 优化完整 CSV](../benchmarks/ngcc-opt-aarch64/comparison.csv) 独立保存算法内核实测结果。按算法参数分别记录：KEM 测密钥生成、封装和解封装；签名测密钥生成、签名和验签；KEX 测各轮及完整协议；哈希测调用耗时和吞吐。

每个实例先暖机，再采集独立样本并检查正确性。计时范围为 API 操作，加载、缓冲区分配、播种、正确性比较及结果落盘位于操作计时外。KEX 的 `complete_protocol` 包含双方和协议组织开销。优先使用 `CLOCK_MONOTONIC_RAW`，不可用时使用 `CLOCK_MONOTONIC`；原始记录保存实际计时器及分辨率。

## 采集入口

先按 [构建说明](build.md) 编译参考模块和框架。入口读取构建目录中的 `generated/selection.json`、程序与 `modules/`；`--build-dir` 也可指向安装前缀，自动读取 `share/pqforge/selection.json`、`bin/` 与 `lib/pqforge/modules/`。旧构建没有选择文件时，参考模块回退到 `vendor/ngcc/`。

```sh
# Aigis-Enc+（kem-01）的全部参考参数
python3 tools/performance.py baseline --id kem-01
# 指定参数与样本数
python3 tools/performance.py baseline --id kem-01 --parameter Aigis-enc1 --samples 10
# 当前构建选择的全部参考参数
python3 tools/performance.py baseline --samples auto
# 当前构建的全部后端（包含 scalar-only，以及 reference + 集成后端混合构建）
python3 tools/performance.py selected --build-dir /tmp/pqforge-build --samples 30
# 仅测选中的 NEON；scalar 同时构建时也可单独过滤
python3 tools/performance.py selected --build-dir /tmp/pqforge-build --backend neon
# SIMD 性能入口：包含实际可用的 scalar 对照，单独构建 SIMD 时仍可采集
python3 tools/performance.py optimized --build-dir /tmp/pqforge-build
# 测集成后端的 EVP API（需要构建 Provider）
python3 tools/performance.py selected --build-dir /tmp/pqforge-build --api evp
# 安装后的构建同样可用
python3 tools/performance.py selected --build-dir /tmp/pqforge-install --samples 3
# 自定义构建、模块与输出目录
python3 tools/performance.py baseline --id kem-01 \
  --build-dir /tmp/pqforge-build --modules /tmp/pqforge-modules \
  --output /tmp/pqforge-baseline
```

算法名称与编号见 [候选索引](../vendor/CANDIDATES.md)。`--id` 省略时采集当前选择；`--parameter` 精确匹配模块名，可省略 `lib` 和扩展名，集成后端也接受 `128-aes` 等程序参数名。`--modules` 覆盖参考包路径，并采用该包的选择范围。CMake 和 `build_ngcc.py --module-output` 自动生成 `modules.json`，执行前核验架构、源码 pin、模块摘要及选中参数覆盖；目录中残留的未选中模块不采集。没有选择范围的旧模块包仍要求覆盖全部候选，显式 `--id` 可缩小范围。选中模块缺失时立即报错。

`baseline` 采集参考 API；`optimized` 采集 SIMD 及实际存在的 scalar 对照；`selected` 采集当前构建的全部实际后端，可加 `--backend reference|scalar|neon|avx2`。混合构建使用 `--api evp` 时，参考模块继续使用参考 API，集成模块使用 EVP。关闭 Provider 后 native 和 reference 采集继续可用；显式请求 EVP 会提示先构建 Provider。批量入口 `benchmark_all.py` 的 `--provider-path` 为可选项，自动发现 Provider 后增加 EVP 任务，未发现时只安排 native 与 reference；检查点恢复核对任务范围和运行库摘要。

默认每参数采集 30 次。参考参数使用 `auto` 时至少 3 次、最多 30 次；至少完成 3 次后，采样阶段墙钟时间达到 15 秒便停止。预算包含阶段内校验和落盘，暖机不计入；一次完整慢操作可能超过预算。签名与哈希消息为 56 字节。

Linux 可加 `--cpu 2` 严格绑核；macOS 显式请求绑核时会报错。当前 Apple M4 Pro/macOS 实测为单线程、未硬绑核，核心隔离、缓存、频率与温度未固定。常见并行库的线程环境设为 1，观察到多线程的结果不进入单线程成功汇总。

输出默认写到系统临时目录，开始时打印路径。`performance.json` 保留样本与源码/二进制摘要，`comparison.csv` 保存成功操作统计，`statuses.csv` 保存失败与排除项。每参数完成后保存检查点；中断后恢复暂停任务并保留已完成样本。重新采集使用新目录，整次命令以非零退出码报告操作失败。

macOS 采集使用临时 `caffeinate -i` 阻止空闲睡眠。强制睡眠通过连续时钟与 uptime 时钟差检测；跨睡眠的本次参数测量作废，从暖机重测，最多三次。三次均中断的参数记为 `interrupted_by_sleep`。运行期间保持开盖。

## 当前数据与统计

ARM 的 baseline 表和 opt 表均提供 `mean_cycles_estimated`、`median_cycles_estimated` 两列，按共享频率配置的假定 4.5 GHz 估算。对应 µs 按 6 位小数计算后取整，浏览版明确标注“估算”；原始耗时和样本数保留。RISC-V 独立表保留原有格式。

[三平台 Overview](../benchmarks/overview.md) 和 [Overview CSV](../benchmarks/overview.csv) 按候选、参数、接口与操作对齐原始参考均值及当前采用优化均值，单位 µs。前 7 列标识后为 ARM、RVA23、x86_64 各 5 列：baseline_us、best_us、speedup、baseline_cycles_estimated、best_cycles_estimated。倍数为同平台参考均值除以采用优化均值；未测量值留空。估算 cycles = µs × GHz × 1000，四舍五入到整数，频率及依据见 [配置](../benchmarks/overview-frequencies.json)。ARM 采用假定的性能核 4.5 GHz，RVA23 采用记录的 2.2 GHz；x86_64 留空。正式算法采集的硬件 cycles 字段仍为 null，估算列与实测硬件周期明确区分。

[参考表](../benchmarks/ngcc/aarch64/COMPARISON.md) 保留 589 个参数条目：580 项成功、5 项排除、4 项官方受限，共 15,472 个成功样本。成功操作统计为 1,698 行，CSV 加上未测量状态共 1,707 行。

[AArch64 优化完整 CSV](../benchmarks/ngcc-opt-aarch64/comparison.csv) 收录 114 个候选、567 个参数、2228 行实测操作统计；部分长耗时档位采用 5 个样本 × 1 个批次，样本数按实测记录保留。

候选默认纳入采集；`metadata/ngcc/performance-policy.json` 仅记录例外，通过 `performance_collection` 排除候选，通过 `performance_excluded_modules` 排除个别模块。UVW 签名三参数不采集性能。TRINE-512 两组参数在参考自动采集中仍按性能策略排除，优化采集已完成，Balanced 每侧 6 次、ShortSig 每侧 9 次。参考排除项样本数为 0。

表格展示均值 / 中位数，单位 ms。CSV 保存全部操作的均值、中位数、P95、样本标准差、最大/最小值与样本数，单位 µs。未测量与受限项耗时为空。实验参数独立标识。

本机原始时钟分辨率为 42 ns，普通单调时钟为 1000 ns。极短操作可能测得 0 ns，按实际记录保留并标记计时分辨率受限；负数与非有限数视为无效。部分参数的 90 次测量重复了 30 种固定输入案例，小样本 P95 需结合 N 解读。配对 CPU 计时及其精度见 [数据质量](../benchmarks/data/aarch64/data-quality.md)。

## 发布与生成

参考数据源保留参考实现记录及相应统计和证据，优化实测结果单独保存。参考导出器核对采集目录的状态与覆盖，再筛选参考记录并保留选择范围；参考表生成器要求全部 119 个候选、589 个参考参数，拒绝子集和其他接口记录。局部性能结果可在缓存目录查看 CSV。

```sh
# 从已完成的全量采集目录导出到新的暂存目录
python3 tools/publish_benchmark_results.py \
  --source /tmp/pqforge-performance --output /tmp/pqforge-publication
# 从仓库中的唯一参考数据源重新生成表格
python3 tools/generate_performance_comparison.py
```

核对后将确认数据纳入 `benchmarks/data/<target>/`。当前输入为 `benchmarks/data/aarch64/performance.json`；生成器按证据中的实测目标输出到 `benchmarks/ngcc/<target>/`。RVA23 发布需要环境明确记录 `isa_profile: RVA23U64`；实测平台为 RVA23U64 子集（如 SpacemiT K3，缺 Zacas/Zabha/Zicclsm）时，须记录 `isa_profile: RVA23U64-subset` 并附完整 `isa_actual` 字符串与 `isa_deviations` 差异清单。

AArch64 优化实测结果位于 `benchmarks/ngcc-opt-aarch64/`，参考样本和统计独立保存。重新生成参考表时保留已有优化 CSV 与 README。优化展示表使用 `python3 tools/generate_optimized_comparison.py` 生成。

优化发布只提交当前采用源码、每参数一套最终性能数据和必要说明。未采纳尝试、前序整包证据、重复源码与系统／Clang 头文件副本、测试驱动、构建产物、逐命令日志和中间验证记录保存在工作区外缓存。验证范围按各次采用证据记录；本次按用户要求仅检查构建与加载。

仓库内证据按 `benchmarks/ngcc-opt-<target>/evidence/<候选 ID>/` 组织，每算法目录的全部文件总大小最多 **100 KB（100,000 字节）**，包含全部参数与所有子目录。可保存采用实现的验证摘要、最终配对统计、源码／模块摘要及完整证据的缓存位置；完整归档和未采纳尝试继续留在工作区外。符号链接不用于绕过限制。发布前运行 `python3 tools/check_evidence_size.py`；展示表生成和 CI 同样执行检查，超限即失败。

AArch64 的 114 个算法目录仅发布 `README.md`，按算法说明优化方法与参数源码接入，并保留已有采用记录的配对变化、样本数和验证范围。最终性能仍由 CSV 保存；原始样本、摘要和机器可读运行记录保存在工作区外缓存。

本次按用户要求停止额外 API、ABI、KAT 验证；Chinith Karatsuba、TRINE、QIMEN-PIKE 与 QingLuan 采用参数的最终源码确认构建及模块加载成功，候选实现的完整流程性能采集已完成。既有验证记录保留，本次发布不声明完整功能验证通过。慢参数正式统计每侧 9 次；TRINE-512-Balanced 使用前两轮每侧 6 次，第三轮中止记录保留但不纳入统计。逐参数样本数见 CSV。 [本次优化结果](priority-optimization.md)。

QIMEN-PIKE 与 QingLuan 本轮各参数每侧采集 90 次，分为 3 批、每批 30 次，每批每侧预热 1 次。构建后仅通过 open/info/close 读取元数据；按用户要求停止额外 API、ABI、KAT 与模型验证。候选完整流程已经完成性能采集，本轮发布不声明完整功能验证通过。
