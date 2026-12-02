# 性能结果

按实现范围与实测目标组织结果，目录与 `vendor/` 的源码分类对应。参考源码可跨平台构建，参考性能按实际测量目标分别保存。

```text
benchmarks/
  ngcc/                       参考实现性能
    aarch64/                  本机参考表与 CSV
  ngcc-opt-aarch64/            AArch64 优化与同接口 scalar 对照
  ngcc-opt-x86_64/             x86_64 优化目标，待实测
  ngcc-opt-rva23/              RVA23 优化目标，待实现和实测
  data/
    aarch64/                  本机原始样本、证据与数据质量说明
```

| 查看内容 | 入口 | 对应源码 |
|---|---|---|
| 全部 119 个候选的 AArch64 参考结果 | [对比表](ngcc/aarch64/COMPARISON.md) · [CSV](ngcc/aarch64/comparison.csv) | [vendor/ngcc](../vendor/ngcc/) |
| Scloud+ AArch64 NEON 与 scalar 对照 | [对比表](ngcc-opt-aarch64/COMPARISON.md) · [CSV](ngcc-opt-aarch64/comparison.csv) | [vendor/ngcc-opt-aarch64](../vendor/ngcc-opt-aarch64/) |
| x86_64 优化状态 | [说明](ngcc-opt-x86_64/README.md) | [vendor/ngcc-opt-x86_64](../vendor/ngcc-opt-x86_64/) |
| RVA23 优化状态 | [说明](ngcc-opt-rva23/README.md) | [vendor/ngcc-opt-rva23](../vendor/ngcc-opt-rva23/) |
| 原始样本与测量证据 | [数据说明](data/aarch64/README.md) · [JSON](data/aarch64/performance.json) · [数据质量](data/aarch64/data-quality.md) | — |

算法名称与编号见 [全部候选索引](../vendor/CANDIDATES.md)，测量与生成命令见 [采集说明](../docs/performance-collection.md)。

当前实测环境为 Apple M4 Pro/macOS，AArch64，单线程、未硬绑核。参考表包含 589 个参考参数条目：580 项成功、5 项排除、4 项官方受限。优化表包含 Scloud+ 的 20 个 scalar/NEON、native/EVP 组合；Frost 标量集成采样保留在数据中。

表格耗时为“均值 / 中位数”，单位 ms；CSV 保留全部操作统计、样本数、后端、接口及计时精度，耗时单位 µs。同接口、同参数、同环境的 scalar 才用于计算优化加速比。

`data/aarch64/performance.json` 是当前本机表格的唯一数据源，确认后的样本直接覆盖对应条目。数据按实测目标分开，CPU、系统和测量条件保留在证据中。新增目标实测后，放入对应 `data/<target>/`，再生成其参考与优化表。RVA23 发布需要明确的 RVA23U64 配置证据。

重新生成当前本机表格：

```sh
python3 tools/generate_performance_comparison.py
```

采样运行目录、计划、完整日志及失效测量保存在系统临时目录或工作区外缓存中。
