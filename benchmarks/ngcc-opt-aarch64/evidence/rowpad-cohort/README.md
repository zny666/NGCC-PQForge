# Scloud+ 行尾初始化交付

| 参数 | 完整 KEM 均值下降 | 中位数下降 | 源码与完整证据 |
|---|---:|---:|---|
| AES-128 | 4.12% | 3.10% | [证据](../scloudplus-128-aes-packed10-rowpad/README.md) |
| AES-192 | 4.11% | 3.47% | [证据](../scloudplus-192-aes-packed10-rowpad/README.md) |

收益相对于此前接受实现。最终两参数配置采用新构建和新测量，
每侧 90 个样本、三批轮换、单线程，主表直接替换对应数据。
完整协议、作者 KAT、密钥与 RNG、内存、ABI、干净构建和实际主树验证通过。
源码、三轮原始样本、前序接受证据、真实编译依赖与 KAT 完整保留。
全量汇总覆盖 119 个候选、589 个参考参数，552 个参数有优化测量与配对证据。

[Scloud+ 选择与 COMPASS 未采用尝试](../rowpad-roundhalf-attempts/README.md)
保存全部原始样本和首次失败记录。UVW / UVW-KEM 没有进行新增测试。
summary.json 绑定正式发布、尝试归档、最终表与全量核验结果。
