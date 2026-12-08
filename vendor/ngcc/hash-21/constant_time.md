# 常数时间审计：hash-21

[English](constant_time-en.md)

范围：已归档的参考实现，固定摘要参数和固定消息长度。消息内容与中间状态视为秘密；依赖长度的分组数量已记录，但不作为候选特有漏洞。本轮不包含其他优化实现及微架构测量。

参考入口：`Neulaser/Implementations and Test_Vectors/API_CryptHash/Implementations/Reference_Implementation/Neulaser-1024/CryptHash_AlgorithmInstance.c:341`。

`nl_sbox_word` 以四个由状态导出的索引读取 256 字节 S 盒（`CryptHash_AlgorithmInstance.c:85-90`）。`nl_redp64` 计算由状态导出的 `x` 对常数 `2^32-5` 的余数（`:60-63`）；常数除数的代码生成取决于平台。问题：hash-21-3。

状态：源码确认的问题。参见所引源码行；仅凭这一结果不能推断完整的密钥恢复或伪造攻击。
