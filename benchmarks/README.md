# 性能结果

按实现范围与实测目标组织结果，目录与 `vendor/` 的源码分类对应。参考源码可跨平台构建，参考性能按实际测量目标分别保存。

```text
benchmarks/
  ngcc/                       参考实现性能
    aarch64/                  本机参考表与 CSV
  ngcc-opt-aarch64/            AArch64 算法内核优化实测结果
  ngcc-opt-x86_64/             x86_64 优化目标，待实测
  ngcc-opt-rva23/              RVA23 优化目标，待实现和实测
  data/
    aarch64/                  本机原始样本、证据与数据质量说明
```

| 查看内容 | 入口 | 对应源码 |
|---|---|---|
| 全部 119 个候选的 AArch64 参考结果 | [对比表](ngcc/aarch64/COMPARISON.md) · [CSV](ngcc/aarch64/comparison.csv) | [vendor/ngcc](../vendor/ngcc/) |
| AArch64 优化实测结果 | [完整 CSV](ngcc-opt-aarch64/comparison.csv) · [说明](ngcc-opt-aarch64/README.md) | [vendor/ngcc-opt-aarch64](../vendor/ngcc-opt-aarch64/) |
| x86_64 优化状态 | [说明](ngcc-opt-x86_64/README.md) | [vendor/ngcc-opt-x86_64](../vendor/ngcc-opt-x86_64/) |
| RVA23 优化状态 | [说明](ngcc-opt-rva23/README.md) | [vendor/ngcc-opt-rva23](../vendor/ngcc-opt-rva23/) |
| 原始样本与测量证据 | [数据说明](data/aarch64/README.md) · [JSON](data/aarch64/performance.json) · [数据质量](data/aarch64/data-quality.md) | — |

算法名称与编号见 [全部候选索引](../vendor/CANDIDATES.md)，测量与生成命令见 [采集说明](../docs/performance-collection.md)。

参考数据使用 `Reference_Implementation / reference`，实测环境为 Apple M4 Pro/macOS，AArch64，单线程、未硬绑核。包含 589 个参考参数条目：580 项成功、5 项排除、4 项官方受限，共 15,472 个成功样本。独立保存的 [AArch64 优化完整 CSV](ngcc-opt-aarch64/comparison.csv) 包含 114 个候选、552 个参数、2168 行实测操作统计；部分长耗时档位为限时降采样测量（5 个样本 × 1 个批次）。

表格耗时为“均值 / 中位数”，单位 ms；CSV 保留全部操作统计、样本数、后端、接口及计时精度，耗时单位 µs。

`data/aarch64/performance.json` 是当前参考表的唯一数据源，只保留参考实现样本及其统计和证据。确认后的样本直接覆盖对应条目。数据按实测目标分开，CPU、系统和测量条件保留在证据中。新增目标实测后，放入对应 `data/<target>/`，再生成其参考表。RVA23 发布需要明确的 RVA23U64 配置证据。

重新生成本机参考表，保留已有优化 CSV 与说明：

```sh
python3 tools/generate_performance_comparison.py
```

采样运行目录、计划、完整日志及失效测量保存在系统临时目录或工作区外缓存中。
