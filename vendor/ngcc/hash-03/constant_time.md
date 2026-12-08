# 常数时间审计：hash-03

[English](constant_time-en.md)

范围：已归档的参考实现，固定摘要参数和固定消息长度。消息内容与中间状态视为秘密；依赖长度的分组数量已记录，但不作为候选特有漏洞。本轮不包含其他优化实现及微架构测量。

参考入口：`C Hash/Implementations/Reference_Implementation/CHash_1024/CryptHash_AlgorithmInstance.c:585`。

核心代码包含 `SBOX[s[k] & 0x0f]`（`CryptHash_AlgorithmInstance.c:127,144`）。这是对 16 字节表的秘密相关地址访问。共用一条缓存行并不能证明常数时间行为：可能存在缓存行内部的地址信道，而且对齐方式和目标架构会影响结果。未建立候选特有的观测或消息恢复信道，因此此项仍是尚未升级为正式问题的线索，而非小表的豁免理由。

状态：线索/未报告。参见所引源码行；仅凭这一结果不能推断完整的密钥恢复或伪造攻击。
