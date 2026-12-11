# 参考实现基准

[English](README-en.md)

本目录对应 [vendor/ngcc](../../vendor/ngcc) 的参考源码，CSV 按实测目标分开。每份完整 CSV 覆盖全部 119 个候选，使用 `Reference_Implementation / reference`。

| 测量目标 | 实测环境 | 结果 |
|---|---|---|
| AArch64 | Apple M4 Pro / macOS，单线程、未硬绑核 | [CSV](aarch64/comparison.csv) · [说明](aarch64/README.md) |
| x86_64 | 待实测 | 采集后放入 `x86_64/` |
| RVA23（K3 实测） | SpacemiT K3，RVA23U64 子集、VLEN=256，cpu2 @2.2 GHz | [CSV](rva23/comparison.csv) · [说明](rva23/README.md) |

参考结果包含全部参数的成功、排除与受限状态。优化实现及同接口 scalar 对照见 [性能入口](../README.md)，名称与候选编号见 [候选索引](../../vendor/CANDIDATES.md)。


## 参考内存与尺寸

参考内存目录按目标分开：[AArch64](memory/aarch64/README.md) · [RVA23](memory/rva23/README.md)，
保存模块峰值、操作级数据、尺寸与可重建样本。
合并大表（[AArch64](../ngcc-opt-aarch64/memory/comparison.csv) · [RVA23](../ngcc-opt-rva23/memory/comparison.csv)）对齐两侧实现；
[测量说明](../../docs/zh/memory-collection.md) 提供字段口径与采集命令。
两个目标使用不同操作系统分配器，绝对字节数不可跨目标直接比较。
