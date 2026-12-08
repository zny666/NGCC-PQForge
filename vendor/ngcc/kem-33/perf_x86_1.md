# kem-33 QUBE：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-33` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560881000828928.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：QUBE
- 测量的实现版本：参考实现
- 参数集：`qube-128`, `qube-192`, `qube-256`, `qube-384`, `qube-512`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | 12th Gen Intel(R) Core(TM) i7-12700（CPU 2，单核） |
| 频率 | 最高 2.10 GHz，调速器为 performance，关闭 turbo，关闭 SMT |
| 内存 | 31788 MiB |
| 操作系统 / 内核 | Debian GNU/Linux 13 (trixie) / 6.12.107+deb13-amd64 |
| 编译器 / 构建工具 | gcc (Debian 14.2.0-19) 14.2.0 / cmake 版本 3.31.6 |
| 测量活动开始 / 结束（UTC） | 2026-09-25T10:02:21 / 2026-09-28T10:51:21 |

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
| `qube-128` | keygen | 616.9 k | 295 µs | 3.39e+03 | 295 µs | 15775 (5 × 3155) |
| `qube-128` | enc | 657.8 k | 314 µs | 3.18e+03 | 314 µs | 15475 (5 × 3095) |
| `qube-128` | dec | 1.18 M | 561 µs | 1.78e+03 | 561 µs | 8695 (5 × 1739) |
| `qube-192` | keygen | 1.41 M | 672 µs | 1.49e+03 | 672 µs | 7125 (5 × 1425) |
| `qube-192` | enc | 1.48 M | 705 µs | 1.42e+03 | 704 µs | 7035 (5 × 1407) |
| `qube-192` | dec | 2.83 M | 1.35 ms | 740 | 1.35 ms | 3500 (5 × 700) |
| `qube-256` | keygen | 2.89 M | 1.38 ms | 725 | 1.38 ms | 3510 (5 × 702) |
| `qube-256` | enc | 2.92 M | 1.4 ms | 717 | 1.4 ms | 3645 (5 × 729) |
| `qube-256` | dec | 5.95 M | 2.84 ms | 352 | 2.84 ms | 1740 (5 × 348) |
| `qube-384` | keygen | 7.21 M | 3.44 ms | 290 | 3.44 ms | 1420 (5 × 284) |
| `qube-384` | enc | 7.17 M | 3.43 ms | 292 | 3.43 ms | 1460 (5 × 292) |
| `qube-384` | dec | 13.37 M | 6.4 ms | 156 | 6.41 ms | 780 (5 × 156) |
| `qube-512` | keygen | 19.03 M | 9.09 ms | 110 | 9.09 ms | 545 (5 × 109) |
| `qube-512` | enc | 18.67 M | 8.93 ms | 112 | 8.93 ms | 560 (5 × 112) |
| `qube-512` | dec | 29.26 M | 14 ms | 71.3 | 14 ms | 360 (5 × 72) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `qube-128` | keygen | – | 1732 KiB | 1844 KiB |
| `qube-128` | enc | – | 1752 KiB | 1844 KiB |
| `qube-128` | dec | – | 1740 KiB | 1852 KiB |
| `qube-192` | keygen | – | 1720 KiB | 1864 KiB |
| `qube-192` | enc | – | 1792 KiB | 1868 KiB |
| `qube-192` | dec | – | 1784 KiB | 1860 KiB |
| `qube-256` | keygen | – | 1748 KiB | 1888 KiB |
| `qube-256` | enc | – | 1844 KiB | 1920 KiB |
| `qube-256` | dec | – | 1856 KiB | 1956 KiB |
| `qube-384` | keygen | – | 1756 KiB | 2004 KiB |
| `qube-384` | enc | – | 1976 KiB | 2068 KiB |
| `qube-384` | dec | – | 2012 KiB | 2132 KiB |
| `qube-512` | keygen | – | 1816 KiB | 2164 KiB |
| `qube-512` | enc | – | 2124 KiB | 2256 KiB |
| `qube-512` | dec | – | 2212 KiB | 2300 KiB |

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
| `qube-128` | keygen | 55% | 1.5% | drng 2, pseudoXOF 7.07, sm3hash 1 |
| `qube-128` | enc | 62% | 1.4% | drng 2, pseudoXOF 7, sm3hash 2 |
| `qube-128` | dec | 49% | 0.0% | pseudoXOF 11, sm3hash 4 |
| `qube-192` | keygen | 49% | 0.7% | drng 2, pseudoXOF 8, pseudohash 1 |
| `qube-192` | enc | 56% | 0.6% | drng 2, pseudoXOF 8, pseudohash 1, sm3hash 1 |
| `qube-192` | dec | 41% | 0.0% | pseudoXOF 13, pseudohash 1, sm3hash 3 |
| `qube-256` | keygen | 47% | 0.3% | drng 2, pseudoXOF 9, pseudohash 1 |
| `qube-256` | enc | 53% | 0.3% | drng 2, pseudoXOF 8.59, pseudohash 1, sm3hash 1 |
| `qube-256` | dec | 35% | 0.0% | pseudoXOF 14, pseudohash 1, sm3hash 3 |
| `qube-384` | keygen | 38% | 0.2% | drng 2, pseudoXOF 10, pseudohash 1 |
| `qube-384` | enc | 48% | 0.2% | drng 2, pseudoXOF 9, pseudohash 2 |
| `qube-384` | dec | 40% | 0.0% | pseudoXOF 15, pseudohash 4 |
| `qube-512` | keygen | 51% | 0.1% | drng 2, pseudoXOF 10, pseudohash 1 |
| `qube-512` | enc | 60% | 0.1% | drng 2, pseudoXOF 10, pseudohash 2 |
| `qube-512` | dec | 49% | 0.0% | pseudoXOF 17, pseudohash 4 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `qube-128` | KAT 日志（sha256 `d42d6cf140962d85…`） | `kat/kem-33/qube-128.log` |
| `qube-128` | 解封装计时 | `records/kem-33/qube-128__dec.json` |
| `qube-128` | 封装计时 | `records/kem-33/qube-128__enc.json` |
| `qube-128` | 密钥生成计时 | `records/kem-33/qube-128__keygen.json` |
| `qube-128` | 解封装哈希剖析 | `profile/kem-33/qube-128__dec.json` |
| `qube-128` | 封装哈希剖析 | `profile/kem-33/qube-128__enc.json` |
| `qube-128` | 密钥生成哈希剖析 | `profile/kem-33/qube-128__keygen.json` |
| `qube-192` | KAT 日志（sha256 `e582d4539fa49366…`） | `kat/kem-33/qube-192.log` |
| `qube-192` | 解封装计时 | `records/kem-33/qube-192__dec.json` |
| `qube-192` | 封装计时 | `records/kem-33/qube-192__enc.json` |
| `qube-192` | 密钥生成计时 | `records/kem-33/qube-192__keygen.json` |
| `qube-192` | 解封装哈希剖析 | `profile/kem-33/qube-192__dec.json` |
| `qube-192` | 封装哈希剖析 | `profile/kem-33/qube-192__enc.json` |
| `qube-192` | 密钥生成哈希剖析 | `profile/kem-33/qube-192__keygen.json` |
| `qube-256` | KAT 日志（sha256 `5ae74b28d91e7bcc…`） | `kat/kem-33/qube-256.log` |
| `qube-256` | 解封装计时 | `records/kem-33/qube-256__dec.json` |
| `qube-256` | 封装计时 | `records/kem-33/qube-256__enc.json` |
| `qube-256` | 密钥生成计时 | `records/kem-33/qube-256__keygen.json` |
| `qube-256` | 解封装哈希剖析 | `profile/kem-33/qube-256__dec.json` |
| `qube-256` | 封装哈希剖析 | `profile/kem-33/qube-256__enc.json` |
| `qube-256` | 密钥生成哈希剖析 | `profile/kem-33/qube-256__keygen.json` |
| `qube-384` | KAT 日志（sha256 `575ed37bd6a07bfb…`） | `kat/kem-33/qube-384.log` |
| `qube-384` | 解封装计时 | `records/kem-33/qube-384__dec.json` |
| `qube-384` | 封装计时 | `records/kem-33/qube-384__enc.json` |
| `qube-384` | 密钥生成计时 | `records/kem-33/qube-384__keygen.json` |
| `qube-384` | 解封装哈希剖析 | `profile/kem-33/qube-384__dec.json` |
| `qube-384` | 封装哈希剖析 | `profile/kem-33/qube-384__enc.json` |
| `qube-384` | 密钥生成哈希剖析 | `profile/kem-33/qube-384__keygen.json` |
| `qube-512` | KAT 日志（sha256 `735bd1cc5ccd2967…`） | `kat/kem-33/qube-512.log` |
| `qube-512` | 解封装计时 | `records/kem-33/qube-512__dec.json` |
| `qube-512` | 封装计时 | `records/kem-33/qube-512__enc.json` |
| `qube-512` | 密钥生成计时 | `records/kem-33/qube-512__keygen.json` |
| `qube-512` | 解封装哈希剖析 | `profile/kem-33/qube-512__dec.json` |
| `qube-512` | 封装哈希剖析 | `profile/kem-33/qube-512__enc.json` |
| `qube-512` | 密钥生成哈希剖析 | `profile/kem-33/qube-512__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
