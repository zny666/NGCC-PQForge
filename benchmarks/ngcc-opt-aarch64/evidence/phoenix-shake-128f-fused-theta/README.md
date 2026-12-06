# Phoenix-SHAKE-128f AArch64 优化证据

完整 API 耗时均值降低 18.701545%，中位数降低 18.754181%；每侧 30×3，共90样本。

独立普通 O2 重建、完整密钥、签名与随机数状态对比、整数模型、100组生成 KAT、汇编 ABI 检查均通过。

[原始样本](raw/) · [验收与统计](parent-review.json) · [重建核验](campaign/parent-verification.json)

生成 KAT 的完整文件逐字节一致；未声称与官方向量一致。ASan/UBSan覆盖试验中的C验证程序；汇编另以边界和ABI测试验证。
