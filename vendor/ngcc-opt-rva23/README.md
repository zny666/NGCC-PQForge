# RVA23 优化源码

[English](README-en.md)

本目录按 NGCC 候选 ID 保存 RISC-V 优化覆盖；编号、算法名称和源码入口见[完整索引](../CANDIDATES.md)。公共算法、参数与适配接口复用 `../ngcc/<候选 ID>/`。

各候选的 `implementation.json` 定义参数覆盖、源码替换、汇编输入、编译器 ISA/ABI 设置与所需扩展。构建方法见[优化接入说明](../../docs/zh/optimization.md)。

实测平台 SpacemiT K3 属于 RVA23U64 子集，VLEN=256，缺少 Zacas、Zabha、Zicclsm。构建与发布须核对实际 ISA、工具链和内核要求；依赖固定向量长度的实现需明确声明。

完整性能数据、实测条件与逐算法验证范围见[RVA23 优化性能](../../benchmarks/ngcc-opt-rva23/README.md)和对应 evidence。
