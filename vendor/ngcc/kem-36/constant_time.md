# 常数时间审查：kem-36 TRIKE

[English](constant_time-en.md)

范围：代表性参考实例 `Implementations and Test_Vectors/Implementations/Reference_Implementation/TRIKE-9/src/KEM_AlgorithmInstance.c`；本次源码审查未认证其他级别、优化副本或编译后的机器码。

秘密相关值：解封装私钥、恢复的消息/错误状态、拒绝秘密和共享秘密。公开值：公钥、密文和编码长度。解码器结果是否公开，需要独立判断；密文输入公开并不意味着解码结果也公开。

- 源码追踪：`Implementations and Test_Vectors/Implementations/Reference_Implementation/TRIKE-9/src/KEM_AlgorithmInstance.c:347`： 第 331–333 行从私钥复制秘密 `h0/h1/h2` 索引，并传给 `decode`；第 355 行的后续错误向量比较调用 `compare_vec`（第 131–134 行），使用的是 `memcmp`，而非全长度掩码比较；仅将比较结果扩展为第 357–360 行应用的字节掩码。解码器根据私有支撑位置索引伴随式（`kem-36-6`）。已有 `kem-36-1` 是独立的功能性失败。

- 分支、索引访问及除法/取余：此次初查仅对上文追踪的操作数分类。公开种子的拒绝采样和固定除数运算不列为泄漏；其他泄漏是否不存在尚未得到证明。

评估：解码器的地址对秘密支撑的依赖，以及 `memcmp` 比较，已记录于 `kem-36-6`；此次代表性路径未形成其他侧信道报告。采样和编译器输出仍待审查。

复现方式是在引用位置检查源码及数据流。远程计时结论需要重复测试：保持公开输入相同，改变秘密状态，并设置独立的公开值对照组。
