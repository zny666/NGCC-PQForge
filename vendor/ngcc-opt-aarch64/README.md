# AArch64 优化源码

[English](README-en.md)

本目录按 NGCC 候选 ID 保存 AArch64 优化源码；候选编号、算法名称和源码入口见[完整索引](../CANDIDATES.md)。

各候选的 `implementation.json` 定义参数覆盖、汇编输入、源码替换和所需指令扩展。公共算法、参数、KAT 与适配接口复用 `../ngcc/<候选 ID>/` 的参考实现。构建方法与平台约束见[优化接入说明](../../docs/zh/optimization.md)。

AArch64 是目标执行架构；各实现分别声明 AdvSIMD、AES、SHA 等扩展要求。SVE/SVE2 实现另需说明向量长度要求。

实测环境、完整性能数据与逐算法验证范围见[AArch64 优化性能](../../benchmarks/ngcc-opt-aarch64/README.md)和对应 evidence。
