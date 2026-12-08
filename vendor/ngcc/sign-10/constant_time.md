# 常数时间审查：10 Facto-DSA

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementations and Test_Vectors/Implementations/Reference_Implementation/Facto-DSA-512/SIG_AlgorithmInstance.c`。其他实例和优化实现尚未证明源码等价。这是源码层面的初查，并非常数时间认证。

秘密数据：陷门/主种子、隐藏的中央映射，以及签名时的醋变量/求解器状态。公开数据：验证密钥、消息和最终签名。

- 分支/循环追踪：`Implementations and Test_Vectors/Implementations/Reference_Implementation/Facto-DSA-512/SIG_AlgorithmInstance.c:1447`；递归二次求逆按秘密派生判别式是否为平方分支，且可能在第 1457 行探索第二个根。相比之下，第 142 行的 `f_pow` 在调用点使用固定公开指数。`sig_sign` 的其余部分也依赖数据：最多 `FACTO_RMAX` 次尝试（第 2000-2031 行）各自从秘密 `U` 和 `K` 构造补全多项式（`sample_completion`，第 1797 行），通过 `equal_degree_factor_power`（第 730-812 行，数据依赖栈及最多 1024 次随机分裂）分解，并使用 `poly_divmod`/`poly_gcd`（第 465-537 行，循环界限依赖多项式次数），再按因子次数进行子集和选择分裂（`split_factorisation`，第 1003-1092 行），并尝试最多 `FACTO_MAX_SCALES` 次缩放（第 2022 行）；`f_add`/`f_sub`/`f_neg`（第 110-130 行）按域元素值分支。用 gcc 15.2.0 和 `-std=c99 -O2 -DFACTODSA_SO_BUILD` 构建 `Facto-DSA-128` 后，同一密钥对同一消息的 300 次签名每次耗时在 0.17 ms 至 5.0 ms 之间。规范 §3.3 声明实现“未声称具有常数时间行为”，并将这些签名步骤列为可变时间。
- 查表与除法/取余：此次源码初查不能证明这些操作不存在，也不能证明编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：此次代表性源码初查未形成新的漏洞报告。要确认常数时间行为或可利用的泄漏，仍需针对具体编译器和架构开展计时及缓存测试。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。
