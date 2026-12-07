# 性能结果

[三平台 Overview](overview.md) · [Overview CSV](overview.csv)：前 7 列标识，随后各平台 5 列为参考均值 µs、当前采用优化均值 µs、优化倍数、参考估算 cycles、优化估算 cycles。估算公式为 µs × GHz × 1000，频率及依据见 [配置](overview-frequencies.json)；ARM 按假定 4.5 GHz、RVA23 按记录的 2.2 GHz 估算。x86_64 尚未实测，保留空列。

按实现范围与实测目标组织结果，目录与 `vendor/` 的源码分类对应。参考源码可跨平台构建，参考性能按实际测量目标分别保存。

```text
benchmarks/
  overview.md                 三平台完整总览
  overview.csv                三平台总览 CSV（22 列，含估算 cycles）
  overview-frequencies.json   cycle 估算频率及依据
  ngcc/                       参考实现性能
    aarch64/                  本机参考表与 CSV
    rva23/                    SpacemiT K3 实测参考表与 CSV
  ngcc-opt-aarch64/            AArch64 算法内核优化实测结果
  ngcc-opt-x86_64/             x86_64 优化目标，待实测
  ngcc-opt-rva23/              RVA23 优化实测结果
  data/
    aarch64/                  本机原始样本、证据与数据质量说明
    rva23/                    K3 原始样本、合并报告、构建收据与数据质量说明
```

| 查看内容 | 入口 | 对应源码 |
|---|---|---|
| 全部 119 个候选的 AArch64 参考结果 | [对比表](ngcc/aarch64/COMPARISON.md) · [CSV](ngcc/aarch64/comparison.csv) | [vendor/ngcc](../vendor/ngcc/) |
| 全部 119 个候选的 RISC-V（K3）参考结果 | [对比表](ngcc/rva23/COMPARISON.md) · [CSV](ngcc/rva23/comparison.csv) | [vendor/ngcc](../vendor/ngcc/) |
| AArch64 优化实测结果 | [完整表](ngcc-opt-aarch64/COMPARISON.md) · [CSV](ngcc-opt-aarch64/comparison.csv) · [说明](ngcc-opt-aarch64/README.md) | [vendor/ngcc-opt-aarch64](../vendor/ngcc-opt-aarch64/) |
| x86_64 优化状态 | [说明](ngcc-opt-x86_64/README.md) | [vendor/ngcc-opt-x86_64](../vendor/ngcc-opt-x86_64/) |
| RVA23 优化实测结果 | [完整表](ngcc-opt-rva23/COMPARISON.md) · [CSV](ngcc-opt-rva23/comparison.csv) · [说明](ngcc-opt-rva23/README.md) | [vendor/ngcc-opt-rva23](../vendor/ngcc-opt-rva23/) |
| 原始样本与测量证据 | AArch64：[数据说明](data/aarch64/README.md) · [JSON](data/aarch64/performance.json) · [数据质量](data/aarch64/data-quality.md)；K3：[JSON](data/rva23/performance.json) · [数据质量](data/rva23/data-quality.md) | — |

算法名称与编号见 [全部候选索引](../vendor/CANDIDATES.md)，测量与生成命令见 [采集说明](../docs/performance-collection.md)。

参考数据使用 `Reference_Implementation / reference`。AArch64 实测环境为 Apple M4 Pro/macOS，单线程、未硬绑核，共 15,472 个成功样本。RISC-V 参考基线实测于 2× SpacemiT K3（VLEN=256，绑核 cpu2 @2.2GHz，gcc 15.2 原生构建，`CLOCK_MONOTONIC_RAW` 1 ns），共 13,549 个成功样本；两数据集均覆盖 589 个参考参数条目：580 项成功、5 项排除、4 项官方受限。独立保存的 [AArch64 优化完整 CSV](ngcc-opt-aarch64/comparison.csv) 包含 114 个候选、567 个参数、2228 行实测操作统计；部分长耗时档位为限时降采样测量（5 个样本 × 1 个批次）。

表格耗时为“均值 / 中位数”，单位 ms；CSV 保留全部操作统计、样本数、后端、接口及计时精度，耗时单位 µs。

`data/aarch64/performance.json` 与 `data/rva23/performance.json` 分别是各自参考表的唯一数据源，只保留参考实现样本及其统计和证据。确认后的样本直接覆盖对应条目。数据按实测目标分开，CPU、系统和测量条件保留在证据中。新增目标实测后，放入对应 `data/<target>/`，再生成其参考表。RVA23 发布需要明确的 RVA23U64 配置证据；实测平台为其子集（如 K3）时须记录 `isa_profile: RVA23U64-subset` 及完整 ISA 字符串与差异清单。

重新生成本机参考表，保留已有优化 CSV 与说明：

```sh
python3 tools/generate_performance_comparison.py
```

优化展示表通过 `python3 tools/generate_optimized_comparison.py` 从最终 CSV 生成。优化发布保留采用源码、最终性能表和必要说明；采样运行目录、计划、日志、未采纳尝试、源码快照、系统头文件副本和前序归档保存在工作区外缓存中。

本次按用户要求停止额外 API、ABI、KAT 验证；Chinith Karatsuba、TRINE、QIMEN-PIKE 与 QingLuan 采用参数的最终源码确认构建及模块加载成功，候选实现的完整流程性能采集已完成。既有验证记录保留，本次发布不声明完整功能验证通过。慢参数正式统计每侧 9 次；TRINE-512-Balanced 使用前两轮每侧 6 次，第三轮中止记录保留但不纳入统计。逐参数样本数见 CSV。 [本次优化结果](../docs/priority-optimization.md)。

QIMEN-PIKE 与 QingLuan 本轮各参数每侧采集 90 次，分为 3 批、每批 30 次，每批每侧预热 1 次。构建后仅通过 open/info/close 读取元数据；按用户要求停止额外 API、ABI、KAT 与模型验证。候选完整流程已经完成性能采集，本轮发布不声明完整功能验证通过。
