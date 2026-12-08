# CreTAKE 常数时间审查

[English](<constant_time-en.md>)

范围：代表性的 `CreTAKE128/CreTAKE-K2K-ZEN128` 参考包装层及其链接的 ZEN_128 KEM（`Makefile:10`）；提交内容包含大量 K2K/K2S/S2K/S2S 组合及 PLAC/ZEN/BiT 变体，未穷尽追踪。秘密包括长期组件密钥、临时解封装密钥、恢复的 KEM 消息、使用签名时的签名秘密和会话密钥。对端公钥、传输的密文、签名、标识符和固定长度为公开值。

- `CreTAKE128/CreTAKE-K2K-ZEN128/twokem.c:107-137` 调用 `kem_dec` 并按 API 返回状态分支。在链接的 ZEN_128 API 中，`Common/primitives/kem/ZEN_128/KEM_AlgorithmInstance.c:146-151` 检查指针和长度，除此之外 `kem_dec` 返回 0（`:178`）；PLAC 包装层使用的 POLARLAC-128 API（`Common/primitives/kem/POLARLAC-128/KEM_AlgorithmInstance.c:193-215`）检查指针、长度及原语返回错误。源码追踪未证明 `twokem` 分支泄漏了公开返回失败之外的秘密值。
- `CreTAKE128/CreTAKE-K2K-ZEN128/KEX_AlgorithmInstance.c:189-205` 处理对端消息和组件解封装状态；消息及长度检查属于公开输入控制流。共享 KEM 代码使用固定参数循环；公开矩阵的拒绝采样不应误判为秘密泄漏。

在已检查路径上，未为此候选提交新报告。该多原语、多变体源码树仍需完整调用图及编译码审查；本说明不构成常数时间认证。
