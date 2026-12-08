# 常数时间审查：kem-39 Weaver

[English](constant_time-en.md)

范围：代表性参考实例 `Implementations/Reference_Implementation/WeaverKEM-256/indcpa.c`；本次源码审查未认证其他级别、优化副本或编译后的机器码。

秘密相关值：解封装私钥、恢复的消息/错误状态、拒绝秘密和共享秘密。公开值：公钥、密文和编码长度。解码器结果是否公开，需要独立判断；密文输入公开并不意味着解码结果也公开。

- 源码追踪：`Implementations/Reference_Implementation/WeaverKEM-256/indcpa.c:195-203`： 此处的 XOF 拒绝循环扩展公开矩阵种子（q = 7681 时编译 Lemire 变体；第 161–183 行的变体仅为 q = 3329 的 WeaverKEM-128 编译）。即使迭代次数变化，也不构成秘密值泄漏。

- 分支、索引访问及除法/取余：此次初查仅对上文追踪的操作数分类。公开种子的拒绝采样和固定除数运算不列为泄漏；其他泄漏是否不存在尚未得到证明。

评估：解封装在源码层面存在依赖秘密的分支和地址，记录为 kem-39-7。`poly_tomsg` 在重新加密检查前，对含噪消息执行 BCH 解码：`bch_low.c:80,90,98` 使用伴随式派生值索引对数/反对数表，`:191` 根据 `tmp > elp->deg` 分支，`:438`（`decode_bch_low_nibbles`；WeaverKEM-128/-512 使用的 `decode_bch_low` 对应 `:320`）在错误位置存储每项修正。提升采样器以加密随机币为密钥生成 PRF 输出，再根据 `t[j] < BUCKET_SZ[r[ctr]]`（`poly_invq.c:76`）接受样本；WeaverKEM-256/-512 的 `popcount_u32`（`cbd.c:24-31`）在秘密 CBD 半部上执行 `while(x)` 循环。优化源码树中的 `bch_low.c` 和 `poly_invq.c` 完全相同，其 `cbd.c` 仍调用 `popcount_u32`，因为构建文件均未定义 `WEAVER_USE_AVX_CBD`。尚未展示密钥恢复；编译器输出仍待审查。

复现方式是在引用位置检查源码及数据流。远程计时结论需要重复测试：保持公开输入相同，改变秘密状态，并设置独立的公开值对照组。

体积优化构建后续检查：`poly_tomsg`（`msgenc.c:143`）解码由私钥派生的多项式；`poly_compress`（`msgenc.c:237`）与 `polyvec_compress`（`polyvec.c:258`）可能处理恢复消息的 FO 重新加密。GCC `-Os` 在这些位置生成硬件除法，而所审查的 `-O2` 构建未生成。类似 KyberSlash 的位置构成线索，尚未证实 Weaver 密钥恢复预言机。
