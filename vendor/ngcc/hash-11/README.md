# Garnet 修复版 KAT

[English](README-en.md)

两个 1024 标签共用修复后的参考配置。修复补全整块与末尾填充块的完整状态 Davies–Meyer 前馈；原作者实现遗漏了速率部分的旧状态。

独立可移植计算路径先复现原 `Garnet_1024` 发布向量，再生成修复版本地预期。每个标签覆盖 4097 条短消息与三条 1 MiB 消息。旧的两组发布向量保留；1 GiB 与百万次循环预期未为修复版重新生成，旧预期移出当前清单，不能计为修复版已验证范围。

生成入口为 `tools/generate_garnet_repaired_kats.py`，清单绑定由 `tools/repair_garnet_local_vectors.py` 核对。实际执行状态见 [逐参数记录](../../../tests/results/ngcc/verification.json)，生成与重放的独立验收规则见 [NGCC](../../../docs/zh/ngcc.md)。
