# 常数时间审计：hash-16

[English](constant_time-en.md)

范围：已归档的参考实现，固定摘要参数和固定消息长度。消息内容与中间状态视为秘密；依赖长度的分组数量已记录，但不作为候选特有漏洞。2026-11-17 将消息标记为未定义，在 Valgrind 下运行了所有四个实例的参考和优化 AVX2 代码（GCC 15、Clang 21，`-O0`、`-O2`、`-Os` 和 `-O3`）：未发现秘密相关分支或地址。AVX-512 路径仅经代码阅读。本轮不包含微架构测量。

参考入口：`LLH/Implementations and Test_Vectors/LLH_C/API_CryptHash/Implementations/Reference_Implementation/LLH-1024/CryptHash_AlgorithmInstance.c:50`。

在固定长度的源码检查中，所选代表性核心未发现直接依赖秘密的分支、表索引或可变延迟的除法/取余。仍有基于公开参数和消息长度的分派；此为静态审查，不能证明跨编译器或架构的常数时间性质。

状态：静态检查未确认问题。参见所引源码行；仅凭这一结果不能推断完整的密钥恢复或伪造攻击。
