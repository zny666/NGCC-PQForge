# AArch64 优化结果汇总

[完整性能表](COMPARISON.md) · [完整 CSV](comparison.csv) · [参考性能表](../ngcc/aarch64/COMPARISON.md)

当前发布覆盖 114 个候选、567 个参数、2228 行操作统计。每个参数保留当前采用实现的一套最终数据，均值、中位数与实际样本数均可在完整表中查看。

| 类别 | 已测候选 | 已测参数 |
|---|---:|---:|
| KEM | 40 | 186 |
| 签名 | 33 | 191 |
| 哈希 | 33 | 135 |
| 密钥交换 | 8 | 55 |
| 合计 | 114 | 567 |

重点算法最近采用改动的完整流程收益如下。百分比为各项改动相对于其此前采用实现的耗时下降，不能相加作为累计收益。

| 算法参数 | 当前采用改动 | 均值下降 | 中位数下降 |
|---|---|---:|---:|
| Aigis-Enc+ Enc1 | 八路 NEON 正逆 NTT | 4.28% | 3.11% |
| Aigis-Enc+ Enc2 | 八路 NEON 正逆 NTT | 5.52% | 5.71% |
| Aigis-Enc+ Enc3 | 八路 NEON 正逆 NTT | 5.05% | 6.52% |
| Aigis-Sig+ Sig2 | NEON 四路 SM3 转置 | 9.11% | 5.81% |
| Aigis-Sig+ Sig3 | 稀疏累加循环展开 | 4.21% | 3.61% |
| Scloud+ AES-128 | 限定行尾初始化 | 4.12% | 3.10% |
| Scloud+ AES-192 | 限定行尾初始化 | 4.11% | 3.47% |
| Scloud+ AES-256 | 限定行尾初始化 | 2.98% | 4.91% |
| Scloud+ AES-384 | 限定行尾初始化 | 3.04% | 3.15% |
| Scloud+ AES-512 | 限定行尾初始化 | 6.04% | 6.02% |
| PolarLAC-256 | 四系数乘法 | 14.97% | 20.34% |
| PolarLAC-512 | NEON 正逆 NTT | 1.38% | 1.78% |
| PolarLAC-512-Star | NEON 正逆 NTT | 2.47% | 2.11% |
| COMPASS-KEM-512 | NEON 拒绝采样 | 5.42% | 6.16% |
| COMPASS-SIG-128 | NEON 范数检查 | 2.43% | 4.29% |
| COMPASS-SIG-384 | NEON 拒绝采样 | 3.41% | 2.46% |

测量环境、采样范围与 KAT 限制见 [数据说明](README.md)。下一批国内团队候选优先考虑 NEV、ZEN、BiT，随后复用算术到 NEV-AKE；依据见 [优化筛选](../../docs/domestic-optimization-screening.md)。UVW 与 UVW-KEM 已排除后续测试和采样。

本次按用户要求停止额外 API、ABI、KAT 验证；Chinith Karatsuba、TRINE、QIMEN-PIKE 与 QingLuan 采用参数的最终源码确认构建及模块加载成功，候选实现的完整流程性能采集已完成。既有验证记录保留，本次发布不声明完整功能验证通过。慢参数正式统计每侧 9 次；TRINE-512-Balanced 使用前两轮每侧 6 次，第三轮中止记录保留但不纳入统计。逐参数样本数见 CSV。 [本次优化结果](../../docs/priority-optimization.md)。

QIMEN-PIKE 与 QingLuan 本轮各参数每侧采集 90 次，分为 3 批、每批 30 次，每批每侧预热 1 次。构建后仅通过 open/info/close 读取元数据；按用户要求停止额外 API、ABI、KAT 与模型验证。候选完整流程已经完成性能采集，本轮发布不声明完整功能验证通过。
