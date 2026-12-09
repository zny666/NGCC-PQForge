# 参考实现性能

[English](README-en.md)

本目录对应 [vendor/ngcc](../../vendor/ngcc) 的参考源码，CSV 按实测目标分开。每份完整 CSV 覆盖全部 119 个候选，使用 `Reference_Implementation / reference`。

| 测量目标 | 实测环境 | 结果 |
|---|---|---|
| AArch64 | Apple M4 Pro / macOS，单线程、未硬绑核 | [CSV](aarch64/comparison.csv) · [说明](aarch64/README.md) |
| x86_64 | 待实测 | 采集后放入 `x86_64/` |
| RVA23（K3 实测） | SpacemiT K3，RVA23U64 子集、VLEN=256，cpu2 @2.2 GHz | [CSV](rva23/comparison.csv) · [说明](rva23/README.md) |

参考结果包含全部参数的成功、排除与受限状态。优化实现及同接口 scalar 对照见 [性能入口](../README.md)，名称与候选编号见 [候选索引](../../vendor/CANDIDATES.md)。
