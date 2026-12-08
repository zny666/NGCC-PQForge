# 常数时间审查：20 Qingluan

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementations and Test_Vectors/Implementations/Reference_Implementation/QingLuan-256/src/sign.c`。其他实例和优化实现尚未证明源码等价。这是源码层面的初查，并非常数时间认证。

秘密数据：见证/私钥，以及各证明的随机带（公开前）。公开数据：验证密钥、消息、Fiat–Shamir 挑战和打开的转录。

- 分支/循环追踪：`Implementations and Test_Vectors/Implementations/Reference_Implementation/QingLuan-256/src/sign.c:129`；`chall2[i]` 分支取决于 Fiat–Shamir 挑战；挑战在转录中公开，因此这是公开值控制流。
- 查表与除法/取余：此次源码初查不能证明这些操作不存在，也不能证明编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：此次代表性源码初查未形成新的漏洞报告。要确认常数时间行为或可利用的泄漏，仍需针对具体编译器和架构开展计时及缓存测试。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。
