# 常量时间审查 — kem-28 OAEP-NTRU

[English](constant_time-en.md)

范围：代表性参考实例 `Implementations/Reference_Implementation/OAEP-NTRU-648/KEM_AlgorithmInstance.c`；本次源码审查不为其他安全级别、优化副本或编译后的机器码提供认证。

含秘密的值：私有解封装密钥、恢复的消息/错误状态、拒绝秘密与共享秘密。公开值：公钥、密文与编码长度。解码器的结果不会仅因其密文输入公开就自动成为公开值。

- 源码追踪：`Implementations/Reference_Implementation/OAEP-NTRU-648/KEM_AlgorithmInstance.c:190` — 解封装累加器包含私有解密/检查结果，在第 209 行作为 `fail` 返回。`fail` 是 `int8_t`，将 0/1 范围检查与 `poly_sotp_inv` 结果同标签字节上的 `ct[i] ^ sigma[i]`（第 202 行）按位或，因此返回值是标签差异的逐字节按位或，而非单个有效位；第 205 行的 `memcpy(ss, …)` 无论 `fail` 为何均在返回前复制派生密钥（kem-28-2）。
- 分支、索引访问与除法/取余：本轮初查仅分类上述已追踪操作数。公开种子的拒绝采样与固定除数算术不视为泄漏；尚未证明不存在其他泄漏。

评估：本代表性路径没有新增提升为正式报告的侧信道问题。底层解码、采样与编译器输出仍待审计。

复现方式是在所引位置进行源码/数据流检查。远程计时结论需要保持公开输入相同、改变秘密状态的重复测试，以及独立的公开值对照。
