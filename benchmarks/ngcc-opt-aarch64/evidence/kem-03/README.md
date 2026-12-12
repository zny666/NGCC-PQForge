# BAG-Loong（kem-03）优化说明

[English](README-en.md) · [最终 CSV](../../comparison.csv)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| BAG-Loong-128 | 1.83x | 90 |
| BAG-Loong-256 | 1.68x | 90 |
| BAG-Loong-384 | 5.55x | 15 |
| BAG-Loong-512 | 11.05x | 15 |

在既有 PMULL 有限域与 SM3 汇编基础上，83/97 位元素随机展开直接零填充并装入两字表示；逻辑向量按字节反转和拼接代替逐位访问。编码保留任意位偏移和边界位，截短缓冲区、长度溢出与重叠存储回退到原有逐位路径，保留部分写入和错误语义。公有对象的 XOF 保留原有最坏情况分配与采样上限，先生成首个 g 候选与 h 所需前缀，重试时按几何增量扩展；h 始终紧随成功的 g 候选读取。XOF 输出长度不进入哈希消息，因此前缀、游标和输出保持一致。

| 参数 | 增量均值提升 | 增量中位数提升 | 每侧样本数 |
| --- | ---: | ---: | ---: |
| BAG-Loong-384 | 3.462× | 3.656× | 15 |
| BAG-Loong-512 | 4.478× | 4.628× | 15 |

本次采用源码：[glue/BAG-Loong-384/loong_pke.c](../../../../vendor/ngcc-opt-aarch64/kem-03/glue/BAG-Loong-384/loong_pke.c) · [glue/BAG-Loong-512/loong_pke.c](../../../../vendor/ngcc-opt-aarch64/kem-03/glue/BAG-Loong-512/loong_pke.c) · [glue/field_pmull.inc](../../../../vendor/ngcc-opt-aarch64/kem-03/glue/field_pmull.inc)。

倍数相对上一轮已采用的 AArch64 实现。Apple M4 Pro/macOS，单线程、未绑核；每侧 3 批 × 5 样本交替执行，正式测量串行，消息 56 字节。端到端为同一样本三项 API 耗时之和。CSV 为 µs，cycle 按 4.5 GHz 估算。

新增 ASan/UBSan 对照共 18490 例，覆盖任意位偏移、截短、溢出、重叠、随机读取游标，以及强制 0/1/4/100 次重试和 1024 次耗尽。

完整 API 对照 24 例通过，比较输出字节、长度、状态码、DRNG 与篡改输入；2 个参数的完整 KAT 均通过，按提交清单规则核验规范化 SHA-256，并保存原始文件 SHA-256。


源码、模块与原始样本均绑定 SHA-256；详细证据保存在工作区外 `<cache>/pqforge-arm-optimization/bag-dove-ctl-deep/`: `confirmation/kem-03/<parameter>/receipt.json`, `optimized/kem-03/kem-03.build.json`, `baseline.json`, `api-diff.json`, `kat.json`.
