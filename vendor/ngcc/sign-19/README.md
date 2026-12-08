# Phoenix 独立宽输出实例

[English](README-en.md)

官方 `Phoenix-SM3-384f/384s/512f/512s` 的节点长度为 48 或 64 字节，参考实现的 SM3 输出仅为 32 字节。四个官方实例保持明确受限行为；独立实验实例分别使用 `Phoenix-SM3-<parameter>-PQForge-Wide-v1` 名称，不能视为官方向量兼容实现。

实验版定义 `MGF1-SM3(input, n)` 为拼接 `SM3(input || BE32(counter))` 后截取 n 字节，counter 从 0 开始。宽输出 `Expand` 为：

```text
Expand(domain, digest, n) =
  MGF1-SM3("PQForge/Phoenix/SM3Wide/v1/" || domain || BE16(n) || digest, n)
```

PRF 使用标签 `PRF`，消息随机化使用 `R`，树节点 F/H/T 使用 `THASH`。前两类摘要分别来自 SM3 与 HMAC-SM3；树节点先生成 32 字节摘要再扩展。Hmsg 与 H2 的 MGF1 计数器从 0 开始。该定义保留参数尺寸和树结构，但改变公钥、签名与 KAT。

扩展到 48/64 字节不提升底层 SM3 的安全强度，实验版的安全等级待评估，不能沿用官方 384/512 bit 声明。官方向量保留，实验版使用独立的本地 KAT。

已有检查包括每参数 129 个独立 OpenSSL 原语用例、签名往返与异常输入、独立 ASan、重复播种一致性、OpenSSL 扩展的完整确定性流程对照和每实例一条固定种子、73 字节消息的本地 KAT。执行状态及模块绑定见 [逐参数记录](../../../tests/results/ngcc/verification.json)，通用验收口径见 [NGCC](../../../docs/zh/ngcc.md)。
