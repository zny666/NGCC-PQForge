# 常量时间审查 — kem-25 NEV

[English](constant_time-en.md)

范围：代表性参考实例 `Implementations/Reference_Implementation/NEV-R1/kat_test/KEM_AlgorithmInstance.c`；本次源码审查不为其他安全级别、优化副本或编译后的机器码提供认证。

含秘密的值：私有解封装密钥、恢复的消息/错误状态、拒绝秘密与共享秘密。公开值：公钥、密文与编码长度。解码器的结果不会仅因其密文输入公开就自动成为公开值。

- 源码追踪：`Implementations/Reference_Implementation/NEV-R1/cca.c:47` — `ow_pke_dec` 产生私有消息；`verify` 设置 `fail`，第 48–51 行据此分支并返回它。该有效位已经是显式 API 结果，因此此处计时信号不是额外的隐藏预言机。
- 采样：`Implementations/Reference_Implementation/NEV-R1/sample.c:93` — `ternary3`（第 87–106 行）对每个 PRG 输出字节按 `x < 243` 分支，符合规范算法 13 第 6 行；字节由经哈希的密钥生成种子或加密随机币 ρ 展开。`poly_bias3_ternary`（第 198–219 行）仅在 `ETA_F`、`ETA_G` 或 `ETA_R` 为 9（`params.h`）时调用它：PARAMS 6（NEV-R3）的 f、g、r，以及 PARAMS 10–12（NEV-C1/C2/C3）的 r。代表性 NEV-R1 参数（PARAMS 4）不调用它。
- 分支、索引访问与除法/取余：本轮初查仅分类上述已追踪操作数。公开种子的拒绝采样与固定除数算术不视为泄漏；尚未证明不存在其他泄漏。

评估：本代表性路径没有新增提升为正式报告的侧信道问题。底层解码、采样与编译器输出仍待审计。

复现方式是在所引位置进行源码/数据流检查。远程计时结论需要保持公开输入相同、改变秘密状态的重复测试，以及独立的公开值对照。
