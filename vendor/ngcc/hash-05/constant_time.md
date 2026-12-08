# 常数时间审计：hash-05

[English](constant_time-en.md)

范围：已归档的参考实现，固定摘要参数和固定消息长度。消息内容与中间状态视为秘密；依赖长度的分组数量已记录，但不作为候选特有漏洞。本轮不包含其他优化实现及微架构测量。

参考入口：`uHash/Implementations/3 实现代码/Implementations/Reference_Implementation/uHash-1024/CryptHash_AlgorithmInstance.c:1057`。

`RoundFunction` 将演进中的状态与轮密钥异或后，加载 `S[X[i]]` 和 `S[Y[i]]`（`CryptHash_AlgorithmInstance.c:173-174`）；`S` 是 256 字节表（`:36`）。这些秘密相关的查表地址可以选择不同缓存行。问题：hash-05-1。

状态：源码确认的问题。参见所引源码行；仅凭这一结果不能推断完整的密钥恢复或伪造攻击。
