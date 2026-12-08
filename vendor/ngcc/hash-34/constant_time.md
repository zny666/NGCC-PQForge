# 常数时间审计：hash-34

[English](constant_time-en.md)

范围：已归档的参考实现，固定摘要参数和固定消息长度。消息内容与中间状态视为秘密；依赖长度的分组数量已记录，但不作为候选特有漏洞。本轮不包含其他优化实现及微架构测量。

参考入口：`WChain/Implementations and Test_Vectors/Implementations/Reference_Implementation/WChain-V1-512/CryptHash_AlgorithmInstance.c:4`。

在固定长度的源码检查中，所选代表性核心未发现直接依赖秘密的分支、表索引或可变延迟的除法/取余。仍有基于公开参数和消息长度的分派；此为静态审查，不能证明跨编译器或架构的常数时间性质。

状态：静态检查未确认问题。参见所引源码行；仅凭这一结果不能推断完整的密钥恢复或伪造攻击。
