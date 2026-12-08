# 常数时间审查：kem-37 TriQ-KEM

[English](constant_time-en.md)

范围：代表性参考实例 `Implementations/Reference_Implementation/TriQ-KEM-128/src/ref/vector.c`；本次源码审查未认证其他级别、优化副本或编译后的机器码。

秘密相关值：解封装私钥、恢复的消息/错误状态、拒绝秘密和共享秘密。公开值：公钥、密文和编码长度。解码器结果是否公开，需要独立判断；密文输入公开并不意味着解码结果也公开。

- 源码追踪：`Implementations/Reference_Implementation/TriQ-KEM-128/src/ref/vector.c:69`： 固定重量采样器在每次解封装中重新扩展秘密 PKE 种子；拒绝/重复循环和 XOF 获取次数依赖该种子，与 TriQ-KEX 一样。

- 分支、索引访问及除法/取余：此次初查仅对上文追踪的操作数分类。公开种子的拒绝采样和固定除数运算不列为泄漏；其他泄漏是否不存在尚未得到证明。

评估：已确认执行工作量依赖秘密种子：`reproduce_ct_sampler.c` 观察到两个种子分别需要一次和多次 XOF 获取。这未证明完整密钥恢复。

复现方式是在引用位置检查源码及数据流。远程计时结论需要重复测试：保持公开输入相同，改变秘密状态，并设置独立的公开值对照组。

解封装还会重新加密恢复的消息：`src/common/kem.c:192-200` 从私钥恢复的 `m_prime` 派生 `theta_prime`，随后 `src/ref/triq_pke.c:113-115` 调用由秘密派生的有界密度及固定重量采样器（`src/ref/vector.c:244-253`）。此路径与重新扩展持久私有种子不同。[Guo 等人的 HQC/BIKE 机制](https://eprint.iacr.org/2021/1485.pdf) 使其成为密钥恢复线索，但尚未展示 TriQ 专用的预言机或提取过程。
