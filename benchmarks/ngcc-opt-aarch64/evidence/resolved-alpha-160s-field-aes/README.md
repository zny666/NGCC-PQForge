# ReSolveD-alpha-160s AArch64 优化证据

完整 API 耗时均值降低 95.184690%，中位数降低 95.254579%；每侧 30×3，共90样本。

在所选小签名参数中复用已有 PMULL 有限域运算与 AES 指令实现；PRG 四通道共享扩展密钥，TCCR 保留原始两块构造与前馈。逐参数使用原始头文件，保留原有 SM3、随机数、密钥及签名编码。

独立普通 O2 重建、完整密钥、签名与随机数状态对比、整数模型、100组生成 KAT、汇编 ABI 检查均通过。

[原始样本](raw/) · [验收与统计](parent-review.json) · [重建核验](campaign/parent-verification.json)

生成 KAT 的完整文件逐字节一致；未声称与官方向量一致。独立 Python 整数模型与普通动态库未作 sanitizer 声明；边界、别名和 ABI 另行验证。
