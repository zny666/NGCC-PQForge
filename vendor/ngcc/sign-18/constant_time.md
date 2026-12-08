# 常数时间审查：18 Origami

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementations and Test_Vectors/Implementations/Reference_Implementation/Origami-256/origami_ref.c`。`origami_ref.c` 在四个实例中逐字节相同，实例仅在 `origami_params.h`、`SIG_AlgorithmInstance.h` 和 Makefile 上不同；优化版 `origami_opt.c` 与 `origami_ref.c` 逐字节相同，优化目录其余部分仅在 Makefile 上不同。这是源码层面的初查，并非常数时间认证。

秘密数据：陷门/主种子、隐藏的中央映射，以及签名时的醋变量/求解器状态。公开数据：验证密钥、消息和最终签名。

- 分支/循环追踪：`Implementations and Test_Vectors/Implementations/Reference_Implementation/Origami-256/origami_ref.c:636`；`solve_rect_random` 根据隐藏区域矩阵元素分支选择主元；第 659 行的跳行和第 798 行的重试增加了其他秘密依赖路径。
- 查表与除法/取余：此次源码初查不能证明这些操作不存在，也不能证明编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：源码已确认秘密依赖路径；实现甚至提供可选的区域尝试次数统计。尚未展示完整密钥恢复或签名伪造侧信道。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。

查表/索引的后续检查：`origami_gf.h:25,32-37` 用秘密索引表实现 GF 乘法和求逆；签名在秘密中央映射系数及求解器数值上使用 `gf_mult`（如 `origami_ref.c:400,599-601,653-661`）。另外，`origami_ref.c:421-426` 从私有 `rho` 派生 `w_vars`，`:798-800` 写入 `secret_y[w_vars[i]]`。这些访问不能仅由公开消息或最终签名决定。尚未展示缓存/地址观测或 EUF-CMA 伪造；独立的源码层面问题为 `sign-18-4`。
