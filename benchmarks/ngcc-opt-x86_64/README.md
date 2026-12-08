# x86_64 优化性能

[English](<README-en.md>)

对应 [vendor/ngcc-opt-x86_64](../../vendor/ngcc-opt-x86_64) 的优化源码，算法内核性能待该目标实测；全部候选按同一口径接入。

采集后在本目录生成 `COMPARISON.md` 和 `comparison.csv`，并保留同环境、同参数、同接口 scalar 对照。原始样本放入 `../data/x86_64/`，参考 API 结果放入 `../ngcc/x86_64/`。

候选名称与编号见 [完整索引](../../vendor/CANDIDATES.md)，现有结果见 [性能入口](../README.md)。
