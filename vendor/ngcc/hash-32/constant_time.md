# 常数时间审计：hash-32

[English](constant_time-en.md)

范围：已归档的参考实现，固定摘要参数和固定消息长度。消息内容与中间状态视为秘密；依赖长度的分组数量已记录，但不作为候选特有漏洞。本轮不包含其他优化实现及微架构测量。

参考入口：`ZC-EDMC/Implementations/Implementations/Reference_Implementation/ZC-EDMC-1280-1024/CryptHash_AlgorithmInstance.c:103`。

包装层逐字节吸收完整分组（`CryptHash_AlgorithmInstance.c:128-132`）。其比特追加辅助函数仅根据固定的域/填充比特分支（`:53-68,158-187`），不依赖消息数据；所包含的 `ZuD1280-plain.c:77-92` 根据公开的字节数量循环。该路径未发现秘密相关查表或除法。其他变体尚未证明为常数时间。

状态：静态检查未确认问题。参见所引源码行；仅凭这一结果不能推断完整的密钥恢复或伪造攻击。
