# 常数时间审查：19 Phoenix

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementations and Test_Vectors/Implementations/Reference_Implementation/Phoenix-SM3-256f/sign.c`。其他实例和优化实现尚未证明源码等价。这是源码层面的初查，并非常数时间认证。

秘密数据：SK 种子/PRF 种子及未公开的树节点值。公开数据：验证密钥、消息，以及纳入签名后的索引和路径。

- 分支/循环追踪：`Implementations and Test_Vectors/Implementations/Reference_Implementation/Phoenix-SM3-256f/sign.c:189`；签名长度/计数器检查涉及消息派生的 TFORS 路径；此位置不能证明私钥泄漏。
- 查表与除法/取余：此次源码初查不能证明这些操作不存在，也不能证明编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：此次代表性源码初查未形成新的漏洞报告。要确认常数时间行为或可利用的泄漏，仍需针对具体编译器和架构开展计时及缓存测试。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。
