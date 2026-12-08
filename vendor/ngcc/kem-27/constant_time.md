# 常量时间审查 — kem-27 NTRE

[English](constant_time-en.md)

范围：代表性参考实例 `Implementations/Reference_Implementation/NTRE-256/KEM_AlgorithmInstance.c`；本次源码审查不为其他安全级别、优化副本或编译后的机器码提供认证。

含秘密的值：私有解封装密钥、恢复的消息/错误状态、拒绝秘密与共享秘密。公开值：公钥、密文与编码长度。解码器的结果不会仅因其密文输入公开就自动成为公开值。

- 源码追踪：`Implementations/Reference_Implementation/NTRE-256/KEM_AlgorithmInstance.c:189` — `cpapke_dec` 产生依赖秘密的消息材料。随后比较形成 `fail`，API 在第 211 行返回它，因此有效位已显式公开。
- 分支、索引访问与除法/取余：本轮初查仅分类上述已追踪操作数。公开种子的拒绝采样与固定除数算术不视为泄漏；尚未证明不存在其他泄漏。

评估：本代表性路径没有新增提升为正式报告的侧信道问题。底层解码、采样与编译器输出仍待审计。

复现方式是在所引位置进行源码/数据流检查。远程计时结论需要保持公开输入相同、改变秘密状态的重复测试，以及独立的公开值对照。

体积优化构建跟进：私钥解密会执行 `center_mod_q`（`src/poly.c:7`，内联到 `:79` 的 `poly_msg_mod2_to_bytes`），`freeze_u12`（`src/poly.c:17`，内联到 `:25` 的 `poly_tobytes`）可能处理 FO 重加密值。GCC `-Os` 在这些位置生成硬件除法；所审查的 `-O2` 构建没有。数据流与解封装相关，但尚未建立计时区分器或共享秘密恢复。

消息相关采样器：`poly_cbd1_prime`（`src/poly.c:61-77`）用 `beta0 ? … : 0` 选择每个系数，其中 `beta0` 是消息位。`cpapke_enc` 调用它（`KEM_AlgorithmInstance.c:69`），来自 `kem_enc` 对新消息的调用（第 151 行），以及 `kem_dec` 重加密时对解密消息的调用（第 203 行）。GCC 15.2.0 在参考 Makefile 的 `-O2 -std=c99` 下将选择编译为 `test $0x1,%dl; je`，即依据消息位的条件分支。已登记为 kem-27-2。
