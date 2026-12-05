# CEDRUS 参数实测证据

本目录保存 CEDRUSC-512s、CEDRUSC-512f 与 CEDRUSALPHA-512s 的完整 API
测量统计、原始样本、构建与验证绑定。每侧采用 30 个样本 × 3 个批次，
端到端耗时为每个样本的密钥生成、签名和验签耗时之和。

[原始样本](raw.csv)、[验证与性能结果](qualification.json)、
[逐文件哈希](manifest.json)、[归档信息](archive.json)、
[归档读回验证](archive-readback.json)。

完整二进制归档保存在工作区外缓存，仓库保留其 SHA-256、大小、
逐文件哈希与读回验证结果。归档中的 CEDRUSC-512s 对应 WOTS 优化；
当前主表的该参数已采用后续 [FORS 优化](../cedrusc-fors-prefix512s/README.md)
的实测数据。
