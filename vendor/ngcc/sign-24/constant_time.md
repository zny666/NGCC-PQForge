# 常数时间审查：24 Sigurd

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementations/Reference_Implementation/Sigurd-128/SIG_AlgorithmInstance.c`。其他实例和优化实现尚未证明源码等价。这是源码层面的初查，并非常数时间认证。

秘密数据：见证/私钥，以及各证明的随机带（公开前）。公开数据：验证密钥、消息、Fiat–Shamir 挑战和打开的转录。

- 分支/循环追踪：`Implementations/Reference_Implementation/Sigurd-128/SIG_AlgorithmInstance.c:158`；`sig_pack_y_bits` 根据从密钥重构的*公开伴随式*分支；这是公开值控制流，不列为问题。
- 长期秘密分支：每次签名重建公开状态，并按 `e_bits[col]` 条件更新 `y_bits`（`Reference_Implementation/Sigurd-128/sig_core.c:567,589–592`）。三个参考及优化目录均有相同构造。LK-PQC-Hunter 报告，在仅控制秘密密钥变量的条件下，callgrind 行计数存在可重复差异。源码层面缺陷记录为 `sign-24-3`；尚未展示外部计时/缓存信道或恢复。
- 查表：GF(2^16) 乘法在操作数为零时提前返回，否则用操作数索引含 2^16 个表项的对数/指数表（`Reference_Implementation/Sigurd-128/sig_core.c:184–201`、`rsencode.c:116–124`；优化版 `sig_core.c` 和 `rsencode.c` 使用相同查表）。证明器将其用于嵌入的见证及每签名掩码（`sig_core.c:267`，经 `:1503` 的 `Compute_YE_Raw` 和 `:1523` 的 `Initial_Computation_Prover_Raw`；`:946–947` 的 `RS_encode`）。`random_e` 用 `rnd % 6u` 在秘密种子派生索引处存储（`sig_core.c:477`），`embed_e_raw` 按 `e` 分支（`:493`）。尚未开展缓存测量。除法/取余：此次源码初查不能证明其他此类操作不存在或编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：秘密依赖的状态重建分支记录为低危实现问题 `sign-24-3`。要确认可观测信道或更严重后果，仍需针对具体编译器和架构开展计时及缓存测试。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。
