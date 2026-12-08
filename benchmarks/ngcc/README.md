# 参考实现性能

[English](README-en.md)

本目录对应 [vendor/ngcc](../../vendor/ngcc) 的参考源码，表格按实测目标分开。每张表覆盖全部 119 个候选，使用 `Reference_Implementation / reference`。

| 测量目标 | 实测环境 | 结果 |
|---|---|---|
| AArch64 | Apple M4 Pro / macOS，单线程、未硬绑核 | [对比表](aarch64/COMPARISON.md) · [CSV](aarch64/comparison.csv) |
| x86_64 | 待实测 | 采集后放入 `x86_64/` |
| RVA23 | 待目标配置验证和实测 | 采集后放入 `rva23/` |

参考结果包含全部参数的成功、排除与受限状态。优化实现及同接口 scalar 对照见 [性能入口](../README.md)，名称与候选编号见 [候选索引](../../vendor/CANDIDATES.md)。
