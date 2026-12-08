# 常数时间审查：12 Galas

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementations/Reference_Implementation/Galas-256F/ngcc/SIG_AlgorithmInstance.c`。其他实例和优化实现尚未证明源码等价。这是源码层面的初查，并非常数时间认证。

秘密数据：见证/私钥，以及各证明的随机带（公开前）。公开数据：验证密钥、消息、Fiat–Shamir 挑战和打开的转录。

- 分支/循环追踪：`Implementations/Reference_Implementation/Galas-256F/ngcc/SIG_AlgorithmInstance.c:326`；`galas_constraints_eval` 检查私有见证，但其返回属于错误路径；后续挑战磨取分支由转录派生。
- 秘密依赖的域运算：每次 `sig_sign` 在私钥上求值 `galas_owf_eval`（`ngcc/SIG_AlgorithmInstance.c:282`），并调用 `build_galas_witness`（`:318`）；两者都运行 `galas_apply_lin_map`，前者还在密钥派生域元素上运行 `gf_inv`（`galas/owf.c:56,61,98–100,114`）。参考 `gf_mul` 跳过第二操作数中的每个零位（`galas/gf2n.c:110`），`gf_sqr` 按操作数各位分支（`:130`），`gf_reduce_wide` 按乘积每个高位分支（`:89`），`gf_inv` 在零值处提前返回（`:149`）。`galas/gf2n.c` 在八个参考目录中相同；优化目录未检查。这是源码层面的观察，尚未测量。
- 查表与除法/取余：此次源码初查不能证明这些操作不存在，也不能证明编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：此次代表性源码初查未形成新的漏洞报告。要确认常数时间行为或可利用的泄漏，仍需针对具体编译器和架构开展计时及缓存测试。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。
