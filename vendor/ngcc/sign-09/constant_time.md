# 常数时间审查：09 DOVE

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementations/Digital_Signature-DOVE-x86-reference_implementation/API_PKC/Implementations/Reference_Implementation/DOVE_classic_ref/SIG_AlgorithmInstance.c`。其他实例和优化实现尚未证明源码等价。这是源码层面的初查，并非常数时间认证。

秘密数据：陷门/主种子、隐藏的中央映射，以及签名时的醋变量/求解器状态。公开数据：验证密钥、消息和最终签名。

- 分支/循环追踪：`Implementations/Digital_Signature-DOVE-x86-reference_implementation/API_PKC/Implementations/Reference_Implementation/DOVE_classic_ref/SIG_AlgorithmInstance.c:337`；签名器对隐藏密钥派生的线性系统调用 `matrix_solve` 后重试；其 UOV 高斯消元使用掩码条件加法，因此包装层的重试是主要计时问题。
- 查表与除法/取余：此次源码初查不能证明这些操作不存在，也不能证明编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：此次代表性源码初查未形成新的漏洞报告。要确认常数时间行为或可利用的泄漏，仍需针对具体编译器和架构开展计时及缓存测试。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。
