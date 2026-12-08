# 常数时间审查：29 Tins

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementations/Reference_Implementation/Tins512/ff_arith.c`（由 `SIG_TINS512.c:212` 调用）。其他实例和优化实现尚未证明源码等价。这是源码层面的初查，并非常数时间认证。

秘密数据：从秘密种子扩展的签名见证 `alpha,beta`、其派生域元素及未公开的 MPC 随机带。公开数据：验证密钥、消息、挑战和打开的转录。

- 分支/循环追踪：`Implementations/Reference_Implementation/Tins512/ff_arith.c:552`；`fe_inv` 循环至秘密派生的多项式余式次数为零，并在第 583 行用秘密派生域系数索引 `z_inv`。
- 见证位分支：`fe_f2_inner`（`ff_arith.c:653`）按见证向量 `alpha` 和 `beta` 的各位分支；它在签名时秘密扩展（`SIG_TINS512.c:192,202,206,210`）、密钥生成（`SIG_TINS512.c:88,98,102,106`）及 `ComputePoly`（`bavc_commit.c:452,456,460,464`）中调用。`ff12b_cond_add`（`ff_arith.c:292`）在 `CommitPoly`（`bavc_commit.c:395–396`）中按各叶份额位 `alpha_rnd`/`beta_rnd` 分支。
- 查表与除法/取余：此次源码初查不能证明这些操作不存在，也不能证明编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：源码已确认秘密依赖循环与查表。已有 sign-29-1 无需侧信道访问就能暴露完整见证；未证明独立影响时，不宜另行形成报告。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。
