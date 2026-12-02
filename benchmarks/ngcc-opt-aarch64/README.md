# AArch64 优化性能

对应 [vendor/ngcc-opt-aarch64](../../vendor/ngcc-opt-aarch64/) 的优化源码。当前实测为 Apple M4 Pro/macOS 上 Scloud+（`kem-35`）的 NEON 后端。

查看 [对比表](COMPARISON.md) 和 [CSV](comparison.csv)。5 组参数分别包含 native/EVP 接口的 scalar 与 NEON，共 20 个条目、60 个操作统计；加速比使用同接口 scalar 均值除以 NEON 均值。

全部候选的参考 API 结果见 [AArch64 参考表](../ngcc/aarch64/COMPARISON.md)。原始样本与测量条件见 [数据说明](../data/aarch64/README.md)，候选编号见 [名称索引](../../vendor/CANDIDATES.md)。
