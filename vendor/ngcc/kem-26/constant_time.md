# 常量时间审查 — kem-26 NSS-HQC

[English](constant_time-en.md)

范围：代表性参考实例 `Implementations and Test_Vectors/Implementations/Reference_Implementation/HQC-128/nss_hqc_core.c`；四个参考级别的 `nss_hqc_core.c` 相同，各 `Optimized_Implementation/HQC-*` 目录与对应参考目录相同。本次源码审查不为编译后的机器码提供认证。

含秘密的值：私有解封装密钥、恢复的消息/错误状态、拒绝秘密与共享秘密。公开值：公钥、密文与编码长度。解码器的结果不会仅因其密文输入公开就自动成为公开值。

- 源码追踪：`Implementations and Test_Vectors/Implementations/Reference_Implementation/HQC-128/nss_hqc_core.c:565` — `pke_decrypt` 在第 814–820 行重新展开持久种子。固定重量采样器生成秘密派生随机索引 `j`，在第 565–568 行访问 `perm[j]`，并可能在第 553–563 行重复抽取 XOF 输出。其地址与工作轨迹依赖秘密。第 1049–1057 行的 FO 选择采用掩码，但 API 也返回有效性。
- 分支、索引访问与除法/取余：同文件中 `ring_mul_by_sparse`（第 585–604 行）对两个操作数的每一位分支，并写入 `i + j`；`pke_decrypt`（第 857 行）和密钥生成（第 948 行）以 `y` 调用它，`pke_encrypt`（第 725、752 行）以 `r2` 调用它，而解封装在第 1040 行再次执行后者。采样器用秘密派生被除数和公开除数计算 `u % range`（第 565 行），并在 `perm[i]` 处置位（第 571–573 行）。解封装在掩码选择前，根据 `pke_decrypt` 结果在第 1024–1026 行分支。公开种子的拒绝采样与固定除数算术不视为泄漏；尚未证明不存在其他泄漏。

评估：源码已确认秘密索引访问与抽取循环。实测缓存/计时证据和密钥恢复分析仍待完成；这不是常量时间认证。

复现方式是在所引位置进行源码/数据流检查。远程计时结论需要保持公开输入相同、改变秘密状态的重复测试，以及独立的公开值对照。
