# 常数时间审计：hash-04

[English](constant_time-en.md)

范围：已归档的参考实现，固定摘要参数和固定消息长度。消息内容与中间状态视为秘密；依赖长度的分组数量已记录，但不作为候选特有漏洞。本轮不包含其他优化实现及微架构测量。

参考入口：`CHAMP/Implementations and Test_Vectors/API_CryptHash/Implementations/Reference_Implementation/CHAMP-1024/CryptHash_AlgorithmInstance.c:289`。

吸收循环直接以 `msg[i]` 索引含 256 项的矩阵表（`CryptHash_AlgorithmInstance.c:308`）；有限域约减和求逆分派也根据状态分支（`:186,195,328-331`）。表项跨越多条缓存行。问题：hash-04-5。

状态：源码确认的问题。参见所引源码行；仅凭这一结果不能推断完整的密钥恢复或伪造攻击。
