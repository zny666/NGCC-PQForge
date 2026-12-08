# kem-30 PolarLAC：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-30` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560872180207616.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：PolarLAC
- 测量的实现版本：参考实现
- 参数集：`POLARLAC-128`, `POLARLAC-256`, `POLARLAC-512`, `POLARLAC-512-Star`, `POLARLAC-Light`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-30/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `POLARLAC-128` | 指南 | PASS |
| `POLARLAC-256` | 指南 | PASS |
| `POLARLAC-512` | 指南 | PASS |
| `POLARLAC-512-Star` | 指南 | PASS |
| `POLARLAC-Light` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `POLARLAC-128` | keygen | 160.5 k | 76.7 µs | 1.3e+04 | 76.7 µs | 56015 (5 × 11203) |
| `POLARLAC-128` | enc | 209.2 k | 99.9 µs | 1e+04 | 99.9 µs | 46970 (5 × 9394) |
| `POLARLAC-128` | dec | 252.7 k | 121 µs | 8.29e+03 | 121 µs | 39145 (5 × 7829) |
| `POLARLAC-256` | keygen | 285.9 k | 137 µs | 7.32e+03 | 137 µs | 33295 (5 × 6659) |
| `POLARLAC-256` | enc | 398.5 k | 190 µs | 5.25e+03 | 190 µs | 25965 (5 × 5193) |
| `POLARLAC-256` | dec | 496.0 k | 237 µs | 4.22e+03 | 237 µs | 20670 (5 × 4134) |
| `POLARLAC-512` | keygen | 980.5 k | 468 µs | 2.13e+03 | 469 µs | 10490 (5 × 2098) |
| `POLARLAC-512` | enc | 1.32 M | 632 µs | 1.58e+03 | 632 µs | 7955 (5 × 1591) |
| `POLARLAC-512` | dec | 1.60 M | 763 µs | 1.31e+03 | 763 µs | 6540 (5 × 1308) |
| `POLARLAC-512-Star` | keygen | 1.07 M | 511 µs | 1.96e+03 | 511 µs | 9555 (5 × 1911) |
| `POLARLAC-512-Star` | enc | 1.42 M | 678 µs | 1.48e+03 | 677 µs | 7035 (5 × 1407) |
| `POLARLAC-512-Star` | dec | 1.70 M | 813 µs | 1.23e+03 | 813 µs | 6265 (5 × 1253) |
| `POLARLAC-Light` | keygen | 149.0 k | 71.2 µs | 1.4e+04 | 71.2 µs | 59460 (5 × 11892) |
| `POLARLAC-Light` | enc | 195.5 k | 93.4 µs | 1.07e+04 | 93.4 µs | 49790 (5 × 9958) |
| `POLARLAC-Light` | dec | 237.9 k | 114 µs | 8.8e+03 | 114 µs | 41290 (5 × 8258) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `POLARLAC-128` | keygen | 61009 | 1740 KiB | 1840 KiB |
| `POLARLAC-128` | enc | 61009 | 1752 KiB | 1820 KiB |
| `POLARLAC-128` | dec | 61009 | 1744 KiB | 1808 KiB |
| `POLARLAC-256` | keygen | 69561 | 1748 KiB | 1828 KiB |
| `POLARLAC-256` | enc | 69561 | 1764 KiB | 1860 KiB |
| `POLARLAC-256` | dec | 69561 | 1768 KiB | 1832 KiB |
| `POLARLAC-512` | keygen | 83353 | 1760 KiB | 1896 KiB |
| `POLARLAC-512` | enc | 83353 | 1796 KiB | 1864 KiB |
| `POLARLAC-512` | dec | 83353 | 1776 KiB | 1904 KiB |
| `POLARLAC-512-Star` | keygen | 88513 | 1776 KiB | 1884 KiB |
| `POLARLAC-512-Star` | enc | 88513 | 1792 KiB | 1912 KiB |
| `POLARLAC-512-Star` | dec | 88513 | 1804 KiB | 1920 KiB |
| `POLARLAC-Light` | keygen | 61265 | 1736 KiB | 1816 KiB |
| `POLARLAC-Light` | enc | 61265 | 1700 KiB | 1828 KiB |
| `POLARLAC-Light` | dec | 61265 | 1712 KiB | 1836 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `POLARLAC-128` | 530 | 1570 | 640 | 16 |
| `POLARLAC-256` | 1060 | 3140 | 1280 | 32 |
| `POLARLAC-512` | 2116 | 6276 | 2560 | 64 |
| `POLARLAC-512-Star` | 2522 | 6682 | 2970 | 64 |
| `POLARLAC-Light` | 530 | 1570 | 608 | 16 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only** — 默认 BIT_USE_SHAKE=0

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `POLARLAC-128` | keygen | 64% | 6.9% | drng 2, pseudoXOF 9.05 |
| `POLARLAC-128` | enc | 68% | 2.3% | drng 1, pseudoXOF 10 |
| `POLARLAC-128` | dec | 62% | 0.0% | pseudoXOF 11 |
| `POLARLAC-256` | keygen | 61% | 3.9% | drng 2, pseudoXOF 9.06 |
| `POLARLAC-256` | enc | 65% | 1.2% | drng 1, pseudoXOF 10 |
| `POLARLAC-256` | dec | 58% | 0.0% | pseudoXOF 11 |
| `POLARLAC-512` | keygen | 72% | 1.3% | drng 2, pseudoXOF 9.1 |
| `POLARLAC-512` | enc | 73% | 0.5% | drng 1, pseudoXOF 10.1 |
| `POLARLAC-512` | dec | 67% | 0.0% | pseudoXOF 11 |
| `POLARLAC-512-Star` | keygen | 65% | 1.2% | drng 2, pseudoXOF 13.1 |
| `POLARLAC-512-Star` | enc | 68% | 0.4% | drng 1, pseudoXOF 14.1 |
| `POLARLAC-512-Star` | dec | 64% | 0.0% | pseudoXOF 15 |
| `POLARLAC-Light` | keygen | 61% | 7.4% | drng 2, pseudoXOF 9.07 |
| `POLARLAC-Light` | enc | 66% | 2.5% | drng 1, pseudoXOF 10.1 |
| `POLARLAC-Light` | dec | 60% | 0.0% | pseudoXOF 11 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `POLARLAC-128` | KAT 日志（sha256 `e3254329a397c6e4…`） | `kat/kem-30/POLARLAC-128.log` |
| `POLARLAC-128` | 解封装计时 | `records/kem-30/POLARLAC-128__dec.json` |
| `POLARLAC-128` | 封装计时 | `records/kem-30/POLARLAC-128__enc.json` |
| `POLARLAC-128` | 密钥生成计时 | `records/kem-30/POLARLAC-128__keygen.json` |
| `POLARLAC-128` | 解封装哈希剖析 | `profile/kem-30/POLARLAC-128__dec.json` |
| `POLARLAC-128` | 封装哈希剖析 | `profile/kem-30/POLARLAC-128__enc.json` |
| `POLARLAC-128` | 密钥生成哈希剖析 | `profile/kem-30/POLARLAC-128__keygen.json` |
| `POLARLAC-256` | KAT 日志（sha256 `6c3c7fdbac0989e5…`） | `kat/kem-30/POLARLAC-256.log` |
| `POLARLAC-256` | 解封装计时 | `records/kem-30/POLARLAC-256__dec.json` |
| `POLARLAC-256` | 封装计时 | `records/kem-30/POLARLAC-256__enc.json` |
| `POLARLAC-256` | 密钥生成计时 | `records/kem-30/POLARLAC-256__keygen.json` |
| `POLARLAC-256` | 解封装哈希剖析 | `profile/kem-30/POLARLAC-256__dec.json` |
| `POLARLAC-256` | 封装哈希剖析 | `profile/kem-30/POLARLAC-256__enc.json` |
| `POLARLAC-256` | 密钥生成哈希剖析 | `profile/kem-30/POLARLAC-256__keygen.json` |
| `POLARLAC-512` | KAT 日志（sha256 `5012929efabba19a…`） | `kat/kem-30/POLARLAC-512.log` |
| `POLARLAC-512` | 解封装计时 | `records/kem-30/POLARLAC-512__dec.json` |
| `POLARLAC-512` | 封装计时 | `records/kem-30/POLARLAC-512__enc.json` |
| `POLARLAC-512` | 密钥生成计时 | `records/kem-30/POLARLAC-512__keygen.json` |
| `POLARLAC-512` | 解封装哈希剖析 | `profile/kem-30/POLARLAC-512__dec.json` |
| `POLARLAC-512` | 封装哈希剖析 | `profile/kem-30/POLARLAC-512__enc.json` |
| `POLARLAC-512` | 密钥生成哈希剖析 | `profile/kem-30/POLARLAC-512__keygen.json` |
| `POLARLAC-512-Star` | KAT 日志（sha256 `e960eef8180a2e43…`） | `kat/kem-30/POLARLAC-512-Star.log` |
| `POLARLAC-512-Star` | 解封装计时 | `records/kem-30/POLARLAC-512-Star__dec.json` |
| `POLARLAC-512-Star` | 封装计时 | `records/kem-30/POLARLAC-512-Star__enc.json` |
| `POLARLAC-512-Star` | 密钥生成计时 | `records/kem-30/POLARLAC-512-Star__keygen.json` |
| `POLARLAC-512-Star` | 解封装哈希剖析 | `profile/kem-30/POLARLAC-512-Star__dec.json` |
| `POLARLAC-512-Star` | 封装哈希剖析 | `profile/kem-30/POLARLAC-512-Star__enc.json` |
| `POLARLAC-512-Star` | 密钥生成哈希剖析 | `profile/kem-30/POLARLAC-512-Star__keygen.json` |
| `POLARLAC-Light` | KAT 日志（sha256 `530bcdd4951bf043…`） | `kat/kem-30/POLARLAC-Light.log` |
| `POLARLAC-Light` | 解封装计时 | `records/kem-30/POLARLAC-Light__dec.json` |
| `POLARLAC-Light` | 封装计时 | `records/kem-30/POLARLAC-Light__enc.json` |
| `POLARLAC-Light` | 密钥生成计时 | `records/kem-30/POLARLAC-Light__keygen.json` |
| `POLARLAC-Light` | 解封装哈希剖析 | `profile/kem-30/POLARLAC-Light__dec.json` |
| `POLARLAC-Light` | 封装哈希剖析 | `profile/kem-30/POLARLAC-Light__enc.json` |
| `POLARLAC-Light` | 密钥生成哈希剖析 | `profile/kem-30/POLARLAC-Light__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
