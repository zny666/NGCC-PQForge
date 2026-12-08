# 常数时间审查：17 OPS-SIG

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementations and Test_Vectors/Implementations/Reference_Implementation/OPSsig-512/sign.c`。其他实例和优化实现尚未证明源码等价。这是源码层面的初查，并非常数时间认证。

秘密数据：签名密钥多项式/基、每次签名的掩码及采样器状态。公开数据：验证密钥、算法参数、消息和序列化签名。

- 分支/循环追踪：`Implementations and Test_Vectors/Implementations/Reference_Implementation/OPSsig-512/sign.c:131`；`evaluate_cs1_cs2_early_check_ops512` 控制签名响应的提前拒绝；源码呈现可变路径，尚未证明密钥泄漏。其中 `mult.c:59-69` 按每个挑战系数分支，并按挑战支撑集决定的偏移读取秘密表 `s1_table`/`s2_table`（`evaluate_ct0_ops512`、`mult.c:132-142` 对 `t0` 表作相同操作）；`mult.c:85-88` 在 `w0'` 或 `z` 首个超界系数处返回；此时的挑战属于仍可能被拒绝的尝试。
- 密钥生成：`sign.c:45-46` 通过 `poly_uniform_eta`/`rej_eta`（`poly.c:166-222`）采样 `s1`、`s2`；这些函数拒绝从秘密种子 `rhoprime` 扩展的流中的半字节，补充次数依赖数据。
- 查表与除法/取余：此次源码初查不能证明这些操作不存在，也不能证明编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：此次代表性源码初查未形成新的漏洞报告。要确认常数时间行为或可利用的泄漏，仍需针对具体编译器和架构开展计时及缓存测试。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。

提示值的后续检查：`sign.c:142-147` 在私有签名中间值上调用 `polyveck_make_hint`，计数超过 `OMEGA` 时拒绝；`rounding.c:36-52` 的 `make_hint`/`use_hint` 检查依赖数值。已接受签名公开其提示值，但被拒绝尝试的轨迹不在输出中。是否由此泄露超出公开转录的可利用谓词，尚未测试。
