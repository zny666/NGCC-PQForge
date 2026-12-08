# 常数时间审查：04 CEDRUS-alpha

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementations/Reference_Implementation/CEDRUSALPHA-384f/sign.c`。八个实例仅在 `params.h`、`params/` 头文件、`SIG_AlgorithmInstance.h` 和 Makefile 上不同；优化目录与参考目录仅在 Makefile（编译器选项）上不同。这是源码层面的初查，并非常数时间认证。

秘密数据：SK 种子/PRF 种子及未公开的树节点值。公开数据：验证密钥、消息，以及纳入签名后的索引和路径。

- 分支/循环追踪：`Implementations/Reference_Implementation/CEDRUSALPHA-384f/sign.c:154`；可见的 `i + 1 < SPX_D` 分支遍历固定的公开树高，该分支本身不表明秘密依赖。
- 查表与除法/取余：此次源码初查不能证明这些操作不存在，也不能证明编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：此次代表性源码初查未形成新的漏洞报告。要确认常数时间行为或可利用的泄漏，仍需针对具体编译器和架构开展计时及缓存测试。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。
