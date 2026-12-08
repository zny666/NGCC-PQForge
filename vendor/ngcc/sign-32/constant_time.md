# 常数时间审查：32 UVW

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementations/Reference_Implementation/UVW-512/SIG_AlgorithmInstance.c`。其他实例和优化实现尚未证明源码等价。这是源码层面的初查，并非常数时间认证。

秘密数据：结构化码陷门、私有置换和解码随机数。公开数据：验证密钥、消息伴随式及最终签名。

- 分支/循环追踪：`Implementations/Reference_Implementation/UVW-512/SIG_AlgorithmInstance.c:154`；`row_reduce_to_identity` 选择秘密 `H_1` 中首个非零主元；它仅由密钥生成（`try_build_keypair` 第 242 行，由 `sig_keygen` 第 345 行调用）和无调用者的 `rebuild_full_keypair`（第 437 行）到达。签名路径上的首个非零主元搜索位于 `gauss.c:17-22`（`gauss_jordan_elimination`），由 `dec_z` 和 `dec_xy`（`uvw.c:188,275`）经 `inverse_matrix` 对秘密 `H_z` 和 `H_x + H_y` 的随机列子集调用。`dec_z` 及 `dec_xy` 的首个循环在子矩阵奇异时重试（`uvw.c:152-193`、`:251-289`），`dec_xy` 的第二个循环重复直至权重等于 `w`（`uvw.c:291-354`）；三个循环均为无迭代界限的 `while (true)`。
- 查表与除法/取余：此次源码初查不能证明这些操作不存在，也不能证明编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：此次代表性源码初查未形成新的漏洞报告。要确认常数时间行为或可利用的泄漏，仍需针对具体编译器和架构开展计时及缓存测试。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。
