# 常量时间审查 — kem-29 Polar-KEM

[English](constant_time-en.md)

范围：代表性参考实例 `Submission_Package/Implementations/Reference_Implementation/PolarKEM-256/KEM_AlgorithmInstance.c`；本次源码审查不为其他安全级别、优化副本或编译后的机器码提供认证。

含秘密的值：私有解封装密钥、恢复的消息/错误状态、拒绝秘密与共享秘密。公开值：公钥、密文与编码长度。解码器的结果不会仅因其密文输入公开就自动成为公开值。

- 源码追踪：`Submission_Package/Implementations/Reference_Implementation/PolarKEM-256/KEM_AlgorithmInstance.c:170` — `polarkem_dec` 结果控制第 171–182 行的公开返回码；包装层不是额外的隐藏计时通道。
- 误差采样：`Submission_Package/Implementations/Reference_Implementation/PolarKEM-256/polarkem_ct.c:119` — `polarkem_error_vector` 将消息 `mu` 派生的每个 2 位 XOF 输出，通过 `if`/`else if` 链映射为误差系数（第 119–125 行）。`polarkem_build_ciphertext` 在 `polarkem_enc` 和 `polarkem_dec` 的重加密中调用它（第 355 行，`polarkem_core.c:64`、`:97`）。GCC 15.2.0 在 Makefile 的 `-O2 -std=c99` 下为 `two_bits == 1u` 测试生成条件跳转。
- 分支、索引访问与除法/取余：本轮初查仅分类上述已追踪操作数。公开种子的拒绝采样与固定除数算术不视为泄漏；尚未证明不存在其他泄漏。

评估：本代表性路径没有新增提升为正式报告的侧信道问题。底层解码、采样与编译器输出仍待审计。

复现方式是在所引位置进行源码/数据流检查。远程计时结论需要保持公开输入相同、改变秘密状态的重复测试，以及独立的公开值对照。
