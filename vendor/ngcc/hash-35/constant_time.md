# 常数时间审计：hash-35

[English](constant_time-en.md)

范围：已归档的参考实现，固定摘要参数和固定消息长度。消息内容与中间状态视为秘密；依赖长度的分组数量已记录，但不作为候选特有漏洞。本轮不包含其他优化实现及微架构测量。

参考入口：`Wish/Implementations/Reference_Implementation/Wish1024_reference/CryptHash_AlgorithmInstance.c:16`。

`SubBytes` 以秘密状态索引 256 字节的 `S_Box`（`wish.c:96-99`）；`GF_Mul` 的循环边界和分支依赖状态（`wish.c:86-91`）。每次置换都会到达这两处。问题：hash-35-1。

状态：源码确认的问题。参见所引源码行；仅凭这一结果不能推断完整的密钥恢复或伪造攻击。
