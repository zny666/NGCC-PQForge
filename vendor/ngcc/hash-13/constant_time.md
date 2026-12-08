# 常数时间审计：hash-13

[English](constant_time-en.md)

范围：已归档的参考实现，固定摘要参数和固定消息长度。消息内容与中间状态视为秘密；依赖长度的分组数量已记录，但不作为候选特有漏洞。本轮不包含其他优化实现及微架构测量。

参考入口：`Juzi/Implementations/Implementation/Reference_Implementation/JuziHash-1024/CryptHash_AlgorithmInstance.c:312`。

固定长度源码检查在 `juzi_sbox8` 中发现 `JUZI_S4[r0]`、`JUZI_S4[r1]` 和 `JUZI_S4[r2]`（`CryptHash_AlgorithmInstance.c:86,95-97`）：所有索引均由秘密状态导出。这与 hash-03 属于同类小表问题。占一条缓存行的表并不会自动免受行内观测，但未建立候选特有的观测或消息恢复信道。基于公开参数和消息长度的分派属于另一类路径；此为静态审查，不能证明跨编译器或架构的常数时间性质。

状态：以秘密索引访问小表的线索，尚无已展示的攻击。参见所引源码行；仅凭这一结果不能推断完整的原像攻击。
