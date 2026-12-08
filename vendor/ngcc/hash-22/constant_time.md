# 常数时间审计：hash-22

[English](constant_time-en.md)

范围：已归档的参考实现，固定摘要参数和固定消息长度。消息内容与中间状态视为秘密；依赖长度的分组数量已记录，但不作为候选特有漏洞。本轮不包含其他优化实现及微架构测量。

参考入口：`Pavelor/Implementations and Test_Vectors/API_CryptHash/Implementations/Reference_Implementation/Pavelor-1024/CryptHash_AlgorithmInstance.c:290`。

`aes_round_no_key` 对演进中的状态执行 `AES_SBOX[in[i]]` 查表（`CryptHash_AlgorithmInstance.c:77`）。末尾的不完整分组还针对消息比特调用 `xor_bit`（`:199-200`），GCC `-O2` 保留了其中的条件分支（`:177`）。问题：hash-22-1。

2026-11-17 使用参考 Pavelor-512 进行测量：对于 504 位消息，指令数严格等于一个常数加上消息中每个值为 1 的比特所对应的 7 条指令，全零消息比随机消息快约 216 个周期。无论长度是否字节对齐，不完整的末块均逐比特吸收。使用 AES 指令的优化构建在相同测试下无相关告警。由于已测得泄漏信道，hash-22-1 评级为中等；未测量查表的影响。

状态：已实测的问题。参见所引源码行；仅凭这一结果不能推断完整的密钥恢复或伪造攻击。
