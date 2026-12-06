# 重点算法尝试记录

保存 Scloud+ 两次筛选、Compass 签名 NTT 层融合、PolarLAC 三元采样、
Compass 签名矩阵乘加的初始构建失败和修正后完整测量。
逐参数判定、三方原始样本、API 与 KAT 检查、源码和构建记录见 decision.json。
最终采用的 Scloud+ 数据和源码另有独立发布包。

index.json 将原始相对路径映射到 SHA256；objects/<SHA256>.gz 保存完整原始内容。
相同源码和 KAT 按内容去重，解压后校验 SHA256 即可恢复。
未通过采纳门槛的候选保留原始数据，主性能表继续使用已采用实现。
