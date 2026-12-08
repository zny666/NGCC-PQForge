# 常量时间审查 — kem-21 MAMBA-Viper

[English](constant_time-en.md)

范围：代表性参考实例 `Implementations/Reference_Implementation/MAMBA-Viper-128/kem.c`；本次源码审查不为其他安全级别、优化副本或编译后的机器码提供认证。

含秘密的值：私有解封装密钥、恢复的消息/错误状态、拒绝秘密与共享秘密。公开值：公钥、密文与编码长度。解码器的结果不会仅因其密文输入公开就自动成为公开值。

- 源码追踪：`Implementations/Reference_Implementation/MAMBA-Viper-128/kem.c:55` — 解封装将私钥和公开密文传给 `viper_pke_dec`，随后在第 62 行使用基于掩码的 `cmov` 实现隐式拒绝。所引包装层未显示秘密相关分支。`API_PKC/Native_Implementation` 中的 `kem.c` 副本则在第 61 行的 `memcpy` 内用 `ok ? kr : z` 选择。
- 分支、索引访问与除法/取余：本轮初查仅分类上述已追踪操作数。公开种子的拒绝采样与固定除数算术不视为泄漏；尚未证明不存在其他泄漏。`viper_pke_dec` 与 `viper_reencrypt_check` 调用 `viper_e8.c` 中的 E8 编解码器，其中 `e8_unrank`（第 55-69 行）、`e8_rank`（第 72-89 行）及 `d8_candidate`（第 141-156 行）依据消息标签、解码余数及舍入奇偶性循环和分支，并用这些值的累加和索引 `e8_count_cache`；gcc 15.2.0 在 Makefile 的 `-O2 -std=c99` 下保留了 `viper_e8.c:60`、`:78` 和 `:141` 的条件跳转。在 Viper-128（η=2）中，`viper_sample_secret` 用秘密种子展开得到的索引读取 `cbd2_lut`（`viper.c:429-430`）。

评估：本代表性路径没有新增提升为正式报告的侧信道问题。底层解码、采样与编译器输出仍待审计。

复现方式是在所引位置进行源码/数据流检查。远程计时结论需要保持公开输入相同、改变秘密状态的重复测试，以及独立的公开值对照。
