# kem-33 QUBE：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-33` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560881000828928.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：QUBE
- 测量的实现版本：参考实现
- 参数集：`qube-128`, `qube-192`, `qube-256`, `qube-384`, `qube-512`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 频率 | 固定 2.71 GHz（调速器为 performance，最低 = 最高），关闭 boost，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 测量活动开始 / 结束（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

## 3. 功能测试（KAT）

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-33/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `qube-128` | harness-default | MISMATCH [1] |
| `qube-192` | harness-default | NOKAT [1] |
| `qube-256` | harness-default | MISMATCH [1] |
| `qube-384` | harness-default | MISMATCH [1] |
| `qube-512` | harness-default | MISMATCH [1] |

[1] 参考源码逐字节复现其源码树内的 KAT 文件，但顶层 Test_Vectors 在四个等级使用优化实现的密钥与密文尺寸，且未提交顶层 qube-192 向量（kem-33/README.md、pseudocode.md）。这些实例仍被计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `qube-128` | keygen | 551.6 k | 205 µs | 4.89e+03 | 205 µs | 14535 (5 × 2907) |
| `qube-128` | enc | 600.8 k | 223 µs | 4.49e+03 | 223 µs | 13560 (5 × 2712) |
| `qube-128` | dec | 1.03 M | 381 µs | 2.62e+03 | 379 µs | 8255 (5 × 1651) |
| `qube-192` | keygen | 1.25 M | 466 µs | 2.15e+03 | 462 µs | 6410 (5 × 1282) |
| `qube-192` | enc | 1.32 M | 489 µs | 2.04e+03 | 489 µs | 6340 (5 × 1268) |
| `qube-192` | dec | 2.36 M | 877 µs | 1.14e+03 | 876 µs | 3585 (5 × 717) |
| `qube-256` | keygen | 2.55 M | 947 µs | 1.06e+03 | 947 µs | 3250 (5 × 650) |
| `qube-256` | enc | 2.60 M | 965 µs | 1.04e+03 | 962 µs | 3340 (5 × 668) |
| `qube-256` | dec | 4.78 M | 1.77 ms | 563 | 1.78 ms | 1785 (5 × 357) |
| `qube-384` | keygen | 6.15 M | 2.28 ms | 438 | 2.28 ms | 1355 (5 × 271) |
| `qube-384` | enc | 6.26 M | 2.32 ms | 430 | 2.31 ms | 1340 (5 × 268) |
| `qube-384` | dec | 11.10 M | 4.12 ms | 243 | 4.11 ms | 760 (5 × 152) |
| `qube-512` | keygen | 16.78 M | 6.23 ms | 161 | 6.22 ms | 490 (5 × 98) |
| `qube-512` | enc | 16.76 M | 6.22 ms | 161 | 6.21 ms | 510 (5 × 102) |
| `qube-512` | dec | 25.27 M | 9.38 ms | 107 | 9.37 ms | 340 (5 × 68) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `qube-128` | keygen | 37348 | 1436 KiB | 3552 KiB |
| `qube-128` | enc | 37348 | 1460 KiB | 1536 KiB |
| `qube-128` | dec | 37348 | 1468 KiB | 1548 KiB |
| `qube-192` | keygen | 38996 | 1448 KiB | 1572 KiB |
| `qube-192` | enc | 38996 | 3508 KiB | 3572 KiB |
| `qube-192` | dec | 38996 | 1516 KiB | 1604 KiB |
| `qube-256` | keygen | 39132 | 1460 KiB | 1604 KiB |
| `qube-256` | enc | 39132 | 1552 KiB | 1636 KiB |
| `qube-256` | dec | 39132 | 1572 KiB | 1648 KiB |
| `qube-384` | keygen | 39020 | 1492 KiB | 1712 KiB |
| `qube-384` | enc | 39020 | 3716 KiB | 3780 KiB |
| `qube-384` | dec | 39020 | 1740 KiB | 1824 KiB |
| `qube-512` | keygen | 39420 | 3468 KiB | 3680 KiB |
| `qube-512` | enc | 39420 | 1872 KiB | 1940 KiB |
| `qube-512` | dec | 39420 | 3848 KiB | 3912 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `qube-128` | 3294 | 3326 | 3287 | 16 |
| `qube-192` | 6364 | 6412 | 6362 | 24 |
| `qube-256` | 10446 | 10510 | 10423 | 32 |
| `qube-384` | 20738 | 20834 | 20633 | 48 |
| `qube-512` | 34028 | 34156 | 33846 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `qube-128` | keygen | 57% | 1.6% | drng 2, pseudoXOF 7.07, sm3hash 1 |
| `qube-128` | enc | 62% | 1.4% | drng 2, pseudoXOF 7, sm3hash 2 |
| `qube-128` | dec | 52% | 0.0% | pseudoXOF 11, sm3hash 4 |
| `qube-192` | keygen | 50% | 0.7% | drng 2, pseudoXOF 8, pseudohash 1 |
| `qube-192` | enc | 57% | 0.7% | drng 2, pseudoXOF 8, pseudohash 1, sm3hash 1 |
| `qube-192` | dec | 45% | 0.0% | pseudoXOF 13, pseudohash 1, sm3hash 3 |
| `qube-256` | keygen | 49% | 0.3% | drng 2, pseudoXOF 9, pseudohash 1 |
| `qube-256` | enc | 55% | 0.3% | drng 2, pseudoXOF 8.57, pseudohash 1, sm3hash 1 |
| `qube-256` | dec | 40% | 0.0% | pseudoXOF 14, pseudohash 1, sm3hash 3 |
| `qube-384` | keygen | 41% | 0.2% | drng 2, pseudoXOF 10, pseudohash 1 |
| `qube-384` | enc | 51% | 0.2% | drng 2, pseudoXOF 9, pseudohash 2 |
| `qube-384` | dec | 44% | 0.0% | pseudoXOF 15, pseudohash 4 |
| `qube-512` | keygen | 54% | 0.1% | drng 2, pseudoXOF 10, pseudohash 1 |
| `qube-512` | enc | 63% | 0.1% | drng 2, pseudoXOF 10, pseudohash 2 |
| `qube-512` | dec | 53% | 0.0% | pseudoXOF 17, pseudohash 4 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `qube-128` | KAT 日志（sha256 `430d6f37988fdac0…`） | `kat/kem-33/qube-128.log` |
| `qube-128` | 解封装计时 | `records/kem-33/qube-128__dec.json` |
| `qube-128` | 封装计时 | `records/kem-33/qube-128__enc.json` |
| `qube-128` | 密钥生成计时 | `records/kem-33/qube-128__keygen.json` |
| `qube-128` | 解封装哈希剖析 | `profile/kem-33/qube-128__dec.json` |
| `qube-128` | 封装哈希剖析 | `profile/kem-33/qube-128__enc.json` |
| `qube-128` | 密钥生成哈希剖析 | `profile/kem-33/qube-128__keygen.json` |
| `qube-192` | KAT 日志（sha256 `8e39d7098e70e062…`） | `kat/kem-33/qube-192.log` |
| `qube-192` | 解封装计时 | `records/kem-33/qube-192__dec.json` |
| `qube-192` | 封装计时 | `records/kem-33/qube-192__enc.json` |
| `qube-192` | 密钥生成计时 | `records/kem-33/qube-192__keygen.json` |
| `qube-192` | 解封装哈希剖析 | `profile/kem-33/qube-192__dec.json` |
| `qube-192` | 封装哈希剖析 | `profile/kem-33/qube-192__enc.json` |
| `qube-192` | 密钥生成哈希剖析 | `profile/kem-33/qube-192__keygen.json` |
| `qube-256` | KAT 日志（sha256 `8572024e2a5eee13…`） | `kat/kem-33/qube-256.log` |
| `qube-256` | 解封装计时 | `records/kem-33/qube-256__dec.json` |
| `qube-256` | 封装计时 | `records/kem-33/qube-256__enc.json` |
| `qube-256` | 密钥生成计时 | `records/kem-33/qube-256__keygen.json` |
| `qube-256` | 解封装哈希剖析 | `profile/kem-33/qube-256__dec.json` |
| `qube-256` | 封装哈希剖析 | `profile/kem-33/qube-256__enc.json` |
| `qube-256` | 密钥生成哈希剖析 | `profile/kem-33/qube-256__keygen.json` |
| `qube-384` | KAT 日志（sha256 `f55f27e3a733b7ae…`） | `kat/kem-33/qube-384.log` |
| `qube-384` | 解封装计时 | `records/kem-33/qube-384__dec.json` |
| `qube-384` | 封装计时 | `records/kem-33/qube-384__enc.json` |
| `qube-384` | 密钥生成计时 | `records/kem-33/qube-384__keygen.json` |
| `qube-384` | 解封装哈希剖析 | `profile/kem-33/qube-384__dec.json` |
| `qube-384` | 封装哈希剖析 | `profile/kem-33/qube-384__enc.json` |
| `qube-384` | 密钥生成哈希剖析 | `profile/kem-33/qube-384__keygen.json` |
| `qube-512` | KAT 日志（sha256 `8447864d076f8758…`） | `kat/kem-33/qube-512.log` |
| `qube-512` | 解封装计时 | `records/kem-33/qube-512__dec.json` |
| `qube-512` | 封装计时 | `records/kem-33/qube-512__enc.json` |
| `qube-512` | 密钥生成计时 | `records/kem-33/qube-512__keygen.json` |
| `qube-512` | 解封装哈希剖析 | `profile/kem-33/qube-512__dec.json` |
| `qube-512` | 封装哈希剖析 | `profile/kem-33/qube-512__enc.json` |
| `qube-512` | 密钥生成哈希剖析 | `profile/kem-33/qube-512__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
