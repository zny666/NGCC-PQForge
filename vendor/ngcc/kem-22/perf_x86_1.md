# kem-22 Mithril：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-22` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560862650748928.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：Mithril
- 测量的实现版本：优化实现（AVX2）、参考实现
- 参数集：`Mithril-128`, `Mithril-128-avx2`, `Mithril-256`, `Mithril-256-avx2`, `Mithril-512`, `Mithril-512-avx2`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-22/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `Mithril-128` | 指南 | PASS |
| `Mithril-128-avx2` | guide-performance | PASS |
| `Mithril-256` | 指南 | PASS |
| `Mithril-256-avx2` | guide-performance | PASS |
| `Mithril-512` | 指南 | PASS |
| `Mithril-512-avx2` | guide-performance | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `Mithril-128` | keygen | 340.6 k | 163 µs | 6.13e+03 | 163 µs | 28495 (5 × 5699) |
| `Mithril-128` | enc | 376.6 k | 180 µs | 5.54e+03 | 180 µs | 27000 (5 × 5400) |
| `Mithril-128` | dec | 408.2 k | 196 µs | 5.11e+03 | 196 µs | 24760 (5 × 4952) |
| `Mithril-128-avx2` | keygen | 160.4 k | 76.6 µs | 1.3e+04 | 76.6 µs | 50425 (5 × 10085) |
| `Mithril-128-avx2` | enc | 160.5 k | 76.7 µs | 1.3e+04 | 76.7 µs | 60470 (5 × 12094) |
| `Mithril-128-avx2` | dec | 160.3 k | 76.6 µs | 1.31e+04 | 76.6 µs | 60805 (5 × 12161) |
| `Mithril-256` | keygen | 865.5 k | 415 µs | 2.41e+03 | 415 µs | 11800 (5 × 2360) |
| `Mithril-256` | enc | 994.3 k | 477 µs | 2.1e+03 | 477 µs | 9625 (5 × 1925) |
| `Mithril-256` | dec | 1.12 M | 537 µs | 1.86e+03 | 537 µs | 9235 (5 × 1847) |
| `Mithril-256-avx2` | keygen | 272.4 k | 130 µs | 7.68e+03 | 130 µs | 33930 (5 × 6786) |
| `Mithril-256-avx2` | enc | 269.0 k | 129 µs | 7.78e+03 | 129 µs | 37185 (5 × 7437) |
| `Mithril-256-avx2` | dec | 275.3 k | 132 µs | 7.6e+03 | 132 µs | 36525 (5 × 7305) |
| `Mithril-512` | keygen | 2.66 M | 1.27 ms | 786 | 1.27 ms | 3955 (5 × 791) |
| `Mithril-512` | enc | 3.16 M | 1.51 ms | 661 | 1.51 ms | 3190 (5 × 638) |
| `Mithril-512` | dec | 3.66 M | 1.75 ms | 571 | 1.75 ms | 2830 (5 × 566) |
| `Mithril-512-avx2` | keygen | 560.5 k | 268 µs | 3.73e+03 | 268 µs | 17225 (5 × 3445) |
| `Mithril-512-avx2` | enc | 576.9 k | 276 µs | 3.63e+03 | 276 µs | 17705 (5 × 3541) |
| `Mithril-512-avx2` | dec | 610.7 k | 292 µs | 3.43e+03 | 292 µs | 16730 (5 × 3346) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Mithril-128` | keygen | 32401 | 1712 KiB | 1784 KiB |
| `Mithril-128` | enc | 32401 | 1696 KiB | 1760 KiB |
| `Mithril-128` | dec | 32401 | 1692 KiB | 1756 KiB |
| `Mithril-128-avx2` | keygen | 64741 | 1728 KiB | 1836 KiB |
| `Mithril-128-avx2` | enc | 64741 | 1736 KiB | 1844 KiB |
| `Mithril-128-avx2` | dec | 64741 | 1720 KiB | 1844 KiB |
| `Mithril-256` | keygen | 33105 | 1696 KiB | 1796 KiB |
| `Mithril-256` | enc | 33105 | 1704 KiB | 1768 KiB |
| `Mithril-256` | dec | 33105 | 1716 KiB | 1800 KiB |
| `Mithril-256-avx2` | keygen | 70881 | 1744 KiB | 1840 KiB |
| `Mithril-256-avx2` | enc | 70881 | 1776 KiB | 1848 KiB |
| `Mithril-256-avx2` | dec | 70881 | 1772 KiB | 1836 KiB |
| `Mithril-512` | keygen | 32865 | 1700 KiB | 1828 KiB |
| `Mithril-512` | enc | 32865 | 1712 KiB | 1840 KiB |
| `Mithril-512` | dec | 32865 | 1744 KiB | 1812 KiB |
| `Mithril-512-avx2` | keygen | 73289 | 1740 KiB | 1876 KiB |
| `Mithril-512-avx2` | enc | 73289 | 1800 KiB | 1904 KiB |
| `Mithril-512-avx2` | dec | 73289 | 1820 KiB | 1908 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `Mithril-128` | 944 | 1136 | 928 | 16 |
| `Mithril-128-avx2` | 944 | 1136 | 928 | 16 |
| `Mithril-256` | 1648 | 2000 | 1680 | 32 |
| `Mithril-256-avx2` | 1648 | 2000 | 1680 | 32 |
| `Mithril-512` | 3056 | 3728 | 3504 | 64 |
| `Mithril-512-avx2` | 3056 | 3728 | 3504 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `Mithril-128` | keygen | 40% | 4.9% | drng 3, pseudoXOF 7 |
| `Mithril-128` | enc | 38% | 1.3% | drng 1, pseudoXOF 8 |
| `Mithril-128` | dec | 35% | 0.0% | pseudoXOF 8 |
| `Mithril-256` | keygen | 28% | 1.9% | drng 3, pseudoXOF 11 |
| `Mithril-256` | enc | 25% | 0.5% | drng 1, pseudoXOF 12 |
| `Mithril-256` | dec | 23% | 0.0% | pseudoXOF 12 |
| `Mithril-512` | keygen | 20% | 0.7% | drng 3, pseudoXOF 19 |
| `Mithril-512` | enc | 17% | 0.2% | drng 1, pseudoXOF 20 |
| `Mithril-512` | dec | 15% | 0.0% | pseudoXOF 20 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Mithril-128` | KAT 日志（sha256 `3a88a33a0c5b5bac…`） | `kat/kem-22/Mithril-128.log` |
| `Mithril-128` | 解封装计时 | `records/kem-22/Mithril-128__dec.json` |
| `Mithril-128` | 封装计时 | `records/kem-22/Mithril-128__enc.json` |
| `Mithril-128` | 密钥生成计时 | `records/kem-22/Mithril-128__keygen.json` |
| `Mithril-128` | 解封装哈希剖析 | `profile/kem-22/Mithril-128__dec.json` |
| `Mithril-128` | 封装哈希剖析 | `profile/kem-22/Mithril-128__enc.json` |
| `Mithril-128` | 密钥生成哈希剖析 | `profile/kem-22/Mithril-128__keygen.json` |
| `Mithril-128-avx2` | KAT 日志（sha256 `9ff90ed4d8b9d11f…`） | `kat/kem-22/Mithril-128-avx2.log` |
| `Mithril-128-avx2` | 解封装计时 | `records/kem-22/Mithril-128-avx2__dec.json` |
| `Mithril-128-avx2` | 封装计时 | `records/kem-22/Mithril-128-avx2__enc.json` |
| `Mithril-128-avx2` | 密钥生成计时 | `records/kem-22/Mithril-128-avx2__keygen.json` |
| `Mithril-256` | KAT 日志（sha256 `6618fcf364f6ef34…`） | `kat/kem-22/Mithril-256.log` |
| `Mithril-256` | 解封装计时 | `records/kem-22/Mithril-256__dec.json` |
| `Mithril-256` | 封装计时 | `records/kem-22/Mithril-256__enc.json` |
| `Mithril-256` | 密钥生成计时 | `records/kem-22/Mithril-256__keygen.json` |
| `Mithril-256` | 解封装哈希剖析 | `profile/kem-22/Mithril-256__dec.json` |
| `Mithril-256` | 封装哈希剖析 | `profile/kem-22/Mithril-256__enc.json` |
| `Mithril-256` | 密钥生成哈希剖析 | `profile/kem-22/Mithril-256__keygen.json` |
| `Mithril-256-avx2` | KAT 日志（sha256 `7522a8f004213a5c…`） | `kat/kem-22/Mithril-256-avx2.log` |
| `Mithril-256-avx2` | 解封装计时 | `records/kem-22/Mithril-256-avx2__dec.json` |
| `Mithril-256-avx2` | 封装计时 | `records/kem-22/Mithril-256-avx2__enc.json` |
| `Mithril-256-avx2` | 密钥生成计时 | `records/kem-22/Mithril-256-avx2__keygen.json` |
| `Mithril-512` | KAT 日志（sha256 `9ba8ea80c538090a…`） | `kat/kem-22/Mithril-512.log` |
| `Mithril-512` | 解封装计时 | `records/kem-22/Mithril-512__dec.json` |
| `Mithril-512` | 封装计时 | `records/kem-22/Mithril-512__enc.json` |
| `Mithril-512` | 密钥生成计时 | `records/kem-22/Mithril-512__keygen.json` |
| `Mithril-512` | 解封装哈希剖析 | `profile/kem-22/Mithril-512__dec.json` |
| `Mithril-512` | 封装哈希剖析 | `profile/kem-22/Mithril-512__enc.json` |
| `Mithril-512` | 密钥生成哈希剖析 | `profile/kem-22/Mithril-512__keygen.json` |
| `Mithril-512-avx2` | KAT 日志（sha256 `13f02d381ca0ee94…`） | `kat/kem-22/Mithril-512-avx2.log` |
| `Mithril-512-avx2` | 解封装计时 | `records/kem-22/Mithril-512-avx2__dec.json` |
| `Mithril-512-avx2` | 封装计时 | `records/kem-22/Mithril-512-avx2__enc.json` |
| `Mithril-512-avx2` | 密钥生成计时 | `records/kem-22/Mithril-512-avx2__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
