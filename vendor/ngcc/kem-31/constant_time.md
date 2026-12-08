# 常数时间审查：kem-31 QIMEN-PIKE

[English](constant_time-en.md)

范围：代表性参考实例 `Implementations/Implementations/src/ngcc/common/KEM_AlgorithmInstance.c`；本次源码审查未认证其他级别、优化副本或编译后的机器码。

秘密相关值：解封装私钥、恢复的消息/错误状态、拒绝秘密和共享秘密。公开值：公钥、密文和编码长度。解码器结果是否公开，需要独立判断；密文输入公开并不意味着解码结果也公开。

- 源码追踪：`Implementations/Implementations/src/ngcc/common/KEM_AlgorithmInstance.c:227`： 解封装包装层根据私钥解密结果分支，随后在第 250 行根据 `is_valid` 分支。已有 `kem-31-1` 记录了更强的无效密文中止问题。

- 分支、索引访问及除法/取余：此次初查仅对上文追踪的操作数分类。公开种子的拒绝采样和固定除数运算不列为泄漏；其他泄漏是否不存在尚未得到证明。

评估：此次代表性路径检查未形成新的侧信道报告。底层解码、采样和编译器输出仍待审查。

复现方式是在引用位置检查源码及数据流。远程计时结论需要重复测试：保持公开输入相同，改变秘密状态，并设置独立的公开值对照组。

算术后续检查：`src/pike/ref/pikex_compressed/pike_compressed.c:832-875` 中的 `decrypt` 例程读取长期私有值 `deg`、`alpha`、`beta` 和 `iota`，再对这些值的乘积调用 `ibz_invmod`/`ibz_mod`。参考 `intbig` 后端转而调用 GMP `mpz_invert`/`mpz_mod`（`src/intbig/ref/generic/intbig.c:317,928`）。这些运算对于秘密操作数并非常数时间。同源计算的耗时可能掩盖其工作量；尚未展示可用于恢复的计时判定条件或共享秘密提取。因此这仍是未升级为报告的线索，与已报告的无效密文断言问题分开记录。

阶梯后续检查：`lucas_sequence`（`src/gf/ref/gfx/fp2.c:317-359`；优化副本在 `fp2.c:650`）对每个指数位在第 342 行执行 `if (bit == 1)`。两个分支均在公共乘法之后执行一次复制、一次平方和一次减法，因此该位选择分支与操作数，而非运算次数。`encrypt` 在公开 `Pairing_value` 上以 `t1·t2 mod D` 为指数调用它，再对结果散列以生成消息掩码（`pike_compressed.c:789-796`）；`decrypt` 则以长期 `deg` 与 `iota` 构造的 `d` 为指数调用它（`pike_compressed.c:865-875,996,1005`）。此项依据源码检查记录为 kem-31-5，尚未采集轨迹。
