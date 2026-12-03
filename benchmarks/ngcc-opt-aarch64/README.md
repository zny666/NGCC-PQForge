# AArch64 算法内核优化性能

对应 [vendor/ngcc-opt-aarch64](../../vendor/ngcc-opt-aarch64/) 的优化源码。[comparison.csv](comparison.csv) 当前包含 2 个已完成正式确认的候选（kem-02、kem-04，共 9 个参数、36 行操作统计）；其余候选仍待独占串行条件下的实测。

表中数据来自 Apple M4 Pro 的独占串行测量（30 个样本 × 3 个批次，前置 100 例 KAT），后端为 `AArch64_Assembly`。未达到 2.5× 门槛的条目状态记为 `below_target`，不作为达标结果。

后续结果应明确实际算法参数、后端和测量范围，并使用同环境的参考实现对照。当前全部候选的参考结果见 [AArch64 参考表](../ngcc/aarch64/COMPARISON.md)；测量证据见 [数据说明](../data/aarch64/README.md)，候选编号见 [名称索引](../../vendor/CANDIDATES.md)。

全部候选按同一口径接入，既有集成接口采样不作为算法内核优化结果。
