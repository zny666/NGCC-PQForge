# 常数时间审计：hash-11

[English](constant_time-en.md)

范围：已归档的参考实现，固定摘要参数和固定消息长度。消息内容与中间状态视为秘密；依赖长度的分组数量已记录，但不作为候选特有漏洞。本轮不包含其他优化实现及微架构测量。

参考入口：`Garnet/Implementations/API_CryptHash/Implementations/Reference_Implementation/Garnet/CryptHash_Garnet.c:24`。

AES T 表以状态字节为索引（`Garnet_1024.c:278-281`；`Garnet_512.c:322-325`）。GF 约减辅助函数还以状态比特索引含两项的表（`Garnet_512_512.c:356,382`）。1 KiB 的 T 表跨越多条缓存行。问题：hash-11-1。

状态：源码确认的问题。参见所引源码行；仅凭这一结果不能推断完整的密钥恢复或伪造攻击。
