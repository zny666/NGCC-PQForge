# 优化实现性能

优化结果按实际测量架构独立成表。每张表包含 SIMD 实现及同接口的 scalar 对照，native 与 EVP 分开展示，加速比按均值计算。

| 架构 | 实测环境 | 结果 |
|---|---|---|
| ARM64 | Apple M4 Pro / macOS | [Scloud+ NEON 对比](arm64/COMPARISON.md) · [CSV](arm64/comparison.csv) |
| x86_64 | 尚未采集 | 待该架构实测后生成独立表 |
| RISC-V | 尚未采集 | 待该架构实现可用并实测后生成独立表 |

Frost 当前仅提供 scalar，采样保存在[样本与证据](../results/final/performance.json)中。全部候选的参考 baseline 见[主表](../COMPARISON.md)。
