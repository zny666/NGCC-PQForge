# 常数时间审查：30 TRINE

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementations/Reference_Implementation/TRINE-128-ShortSig/iccs/SIG_AlgorithmInstance.c`。六个实例仅在 `params.h` 上不同，每个优化目录与其参考目录逐文件相同（`diff -rq`）。这是源码层面的初查，并非常数时间认证。

秘密数据：见证/私钥，以及各证明的随机带（公开前）。公开数据：验证密钥、消息、Fiat–Shamir 挑战和打开的转录。

- 分支/循环追踪：`Implementations/Reference_Implementation/TRINE-128-ShortSig/iccs/SIG_AlgorithmInstance.c:98`；API 包装层检查签名返回码。在 `crypto_sign` 内，`r` 个轮承诺分别由 `trine_derive_round_commitment_vartime` 派生（`trine.c:373`，定义在第 138 行）；该函数在 `corank1_cal_vartime` 中重新采样轮向量 `a`，直至秩检查通过（`corank1.c:37-52`），随后对其运行 `canonical_form_vartime`（`canonical.c:340`）；对每个非基准挑战，通过 `trine_expand_secret_matrix_pair_vartime`（`trine.c:414`）重新扩展秘密矩阵并求逆，该函数采样至可逆（`util.c:117-136`），并调用 `pmod_mat_inv_vartime`（`trine_expand.c:207`）。秩、可逆性和求逆例程背后的消元核心搜索首个非零主元并跳过零因子（`matrixelim.c:49-56,76-77`）。`GF_inv`（`field.c:3`）使用固定公开指数 `TRINE_q - 2` 进行幂运算。
- 查表与除法/取余：此次源码初查不能证明这些操作不存在，也不能证明编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：此次代表性源码初查未形成新的漏洞报告。要确认常数时间行为或可利用的泄漏，仍需针对具体编译器和架构开展计时及缓存测试。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。
