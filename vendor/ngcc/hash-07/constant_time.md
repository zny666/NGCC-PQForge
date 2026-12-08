# 常数时间审计：hash-07

[English](constant_time-en.md)

范围：已归档的参考实现，固定摘要参数和固定消息长度。消息内容与中间状态视为秘密；依赖长度的分组数量已记录，但不作为候选特有漏洞。本轮不包含微架构测量。2026-11-17 纳入了优化实现和附加实现：它们采用无查找表的直线式 64 位字运算。

参考入口：`Dragon/Implementations and Test_vector/Dragon-ARM/Implementations/Reference_Implementation/Dragon-1024/CryptHash_AlgorithmInstance.c:94`。

XOF 的 `copy_bits_msb` 辅助函数在 C 源码中根据每个挤出输出比特分支（`Dragon-x86/Implementations/Reference_Implementation/Dragon-XOF-256/CryptHash_AlgorithmInstance.c:101`），GCC `-O2` 在所检查的 x86 参考变体中将其编译为 `cmovne`。Clang 则不同：Clang 21 的 `-O2` 在 x86-64 上保留 `bt`/`jae`，在 AArch64 上保留 `tbz`；GitHub 问题也报告 Apple Clang 17 有相同行为。登记为 `hash-07-1`（侧信道）。

2026-11-17 的污点检查在 Valgrind memcheck 下将消息标记为未定义，并杂凑从 0 到 3,000 位的 17 种长度。固定输出的参考和优化构建在 GCC 15、Clang 21 的 `-O0` 和 `-O2` 下均未报告秘密相关分支或地址。XOF 构建在 Clang 的两种优化等级和 GCC `-O0` 下均只报告一处，即 `copy_bits_msb`；GCC `-O2` 无相关告警。

随后在 256 位 XOF 上测量该信道：GCC `-O0` 下，一次调用的指令数严格等于一个常数减去输出汉明重量的两倍；GCC `-O0` 和 Clang `-O2` 下，耗时与该重量相关，而 GCC `-O2` 下无此相关性。由于已测得泄漏信道，`hash-07-1` 评级为中等。

状态：Clang 构建和未优化 GCC 构建存在 `hash-07-1`（中等）；无其他问题。参见所引源码行；仅凭这一结果不能推断完整的密钥恢复或伪造攻击。
