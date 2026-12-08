# 常数时间审查：01 Aigis-Sig+

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementations/Implementations/Reference_Implementation/Aigis-Sig+-I/sign.c`。`Aigis-Sig+-II` 和 `Aigis-Sig+-III` 参考目录除 `Makefile` 外与其逐字节相同（参数集通过 `-DPARAMS` 选择）。优化实现及附加实现尚未证明源码等价。这是源码层面的初查，并非常数时间认证。

秘密数据：签名密钥多项式/基、每次签名的掩码及采样器状态。公开数据：验证密钥、算法参数、消息和序列化签名。

- 分支/循环追踪：`Implementations/Implementations/Reference_Implementation/Aigis-Sig+-I/sign.c:122`；`polyvecl_chknorm(&z, …)` 根据包含私钥多项式的响应进行分支；第 127–138 行的其他范数检查也会中止。
- 分支/表偏移追踪：`pspm.c:31-33`（`67-69`、`134-136`、`170-172` 同理）；`emulate_cs1`、`emulate_ct0` 和 `emulate_cs2` 根据每个挑战系数是否非零进行分支，并用其符号选择秘密派生表中的偏移；被拒绝尝试的挑战不包含在签名中。
- 查表与除法/取余：此次源码初查不能证明这些操作不存在，也不能证明编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：此次代表性源码初查未形成新的漏洞报告。要确认常数时间行为或可利用的泄漏，仍需针对具体编译器和架构开展计时及缓存测试。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。

提示值的后续检查：签名在 `sign.c:137` 调用 `polyveck_make_hint`；`rounding.c:86-90` 的 `make_hint` 对签名中间值进行数值检查，且 `polyveck_make_hint` 在首个提示权重超过 15 的 64 系数块处返回（`polyvec.c:376-377`）。`use_hint`（`rounding.c:92-112`）仅由验签调用（`sign.c:189`）。已接受签名中的提示值是公开的，因此需要检查控制流是否比返回的签名泄露*更多*信息，尤其是被拒绝的尝试。此处未展示差分信道或伪造，仍仅是线索。
