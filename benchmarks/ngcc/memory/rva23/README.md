# rva23 参考内存基准

[English](README-en.md) · [测量与复现](../../../../docs/zh/memory-collection.md) · [合并大表](../../../ngcc-opt-rva23/memory/comparison.csv)

本目录记录 589 个参考模块，其中 580 个完成全部案例与三种模式。
合并表覆盖 589 个参考配置，包含两侧内存、差值、案例数、状态、声明尺寸与实际长度范围。
当前 1083/1092 个实现配置完整通过，完整配对 503 组，超时 0 个。
采集平台为 Linux riscv64，glibc 分配器；不同目标的操作系统分配器不同，绝对字节数不可跨目标直接比较。

| 文件 | 内容 |
|---|---|
| [modules.csv](modules.csv) | 本侧模块的内存峰值、案例数和状态 |
| [operations.csv](operations.csv) | 本侧 API 操作的堆工作空间、存活堆与栈水位 |
| [samples.json](samples.json) | 本侧可重建的模式、案例、操作与尺寸记录 |
| [sizes.csv](sizes.csv) | 本侧声明尺寸与实际长度范围 |


[优化与对比目录](../../../ngcc-opt-rva23/memory/README.md) · [参考时间基准](../../rva23/README.md)

字节字段单位为 byte；降低比例使用 0–100 的百分数。空白表示缺测或不适用，已测零保留为 0。
每配置默认三个案例，个别极慢的仅参考配置记一个案例（见 environment.json），native、heap、stack 分别采集；差值和降低比例按完整配对计算。
