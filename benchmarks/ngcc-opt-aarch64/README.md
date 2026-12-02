# AArch64 算法内核优化性能

对应 [vendor/ngcc-opt-aarch64](../../vendor/ngcc-opt-aarch64/) 的优化源码。[comparison.csv](comparison.csv) 当前仅保留表头，数据行数为 0；算法内核对比结果待实测。

后续结果应明确实际算法参数、后端和测量范围，并使用同环境的参考实现对照。当前全部候选的参考结果见 [AArch64 参考表](../ngcc/aarch64/COMPARISON.md)；测量证据见 [数据说明](../data/aarch64/README.md)，候选编号见 [名称索引](../../vendor/CANDIDATES.md)。

全部候选按同一口径接入，既有集成接口采样不作为算法内核优化结果。
