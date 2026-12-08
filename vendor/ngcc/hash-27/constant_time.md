# 常数时间审计：hash-27

[English](constant_time-en.md)

范围：已归档的参考实现，固定摘要参数和固定消息长度。消息内容与中间状态视为秘密；依赖长度的分组数量已记录，但不作为候选特有漏洞。本轮不包含其他优化实现及微架构测量。

参考入口：`Vedak/Implementations/Reference_Implementation/Vedak-1024/CryptHash_AlgorithmInstance.c:310`。

`apply_S` 对每个字，以八个由状态导出的字节索引读取 256 字节的 `S_BOX_8`（Vedak-512 的 `CryptHash_AlgorithmInstance.c:57,167-180`；Vedak-768/1024 的 `:165-178`），产生缓存行相关地址。另外，`set_bit_msb_first` 对每个输入比特执行 `if (bit)`（Vedak-512 的 `:160-164,276`），但 GCC `-O2` 将该路径编译为 `cmovne` 和固定地址的加载/存储。问题 hash-27-1 依据 S 盒，而非这一分支。

状态：源码确认的问题。参见所引源码行；仅凭这一结果不能推断完整的密钥恢复或伪造攻击。
